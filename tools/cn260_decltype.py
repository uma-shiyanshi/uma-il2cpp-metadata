#!/usr/bin/env python3
"""国服 2.6.0：联合搜索 method.declType 偏移 × type.method_count 偏移。
对每个候选 declType 偏移建直方图 H，再找 type 行哪个 u16 偏移与 H 在干净行上匹配最多。
正确组合应接近 100% 匹配。"""
import struct, json, collections, os

d = open('metadata-20261227/global-metadata.dec2.dat', 'rb').read()
pairs = struct.unpack_from('<62i', d, 8)
secs = [(pairs[i*2], pairs[i*2+1]) for i in range(31)]
TS, MS, FS = 88, 32, 12
toff, tsz = secs[19]; moff, msz = secs[5]; foff, fsz = secs[11]
tn, mn, fn = tsz//TS, msz//MS, fsz//FS
strsz = secs[2][1]
clean = [t for t in range(tn) if struct.unpack_from('<I', d, toff+t*TS)[0] < strsz]
R = {'types': tn, 'methods': mn, 'fields': fn, 'clean': len(clean)}

# 预算 type 行各 u16 偏移在干净行上的值
type_vals = {}
for o in range(0, TS-1, 2):
    type_vals[o] = [struct.unpack_from('<H', d, toff+t*TS+o)[0] for t in clean]

results = []
for om in range(0, MS-3, 4):
    H = collections.Counter()
    for i in range(mn):
        v = struct.unpack_from('<I', d, moff+i*MS+om)[0]
        if v < tn: H[v] += 1
    best = []
    for o in range(0, TS-1, 2):
        m = sum(1 for k, t in enumerate(clean) if type_vals[o][k] == H.get(t, 0))
        best.append((o, m))
    best.sort(key=lambda x: -x[1])
    results.append({'declType_off': hex(om), 'sum_H': sum(H.values()),
                    'best_mc': [{'off': hex(o), 'match': m, 'pct': round(m/len(clean), 3)} for o, m in best[:3]]})
results.sort(key=lambda r: -r['best_mc'][0]['match'])
R['ranking'] = results
top = results[0]
R['best_declType'] = top['declType_off']; R['best_mc'] = top['best_mc'][0]['off']
R['best_match_pct'] = top['best_mc'][0]['pct']

# 用最佳组合验证 Σ：干净行 mc + 垃圾类型真值
om = int(top['declType_off'], 16); ot = int(top['best_mc'][0]['off'], 16)
H = collections.Counter()
for i in range(mn):
    v = struct.unpack_from('<I', d, moff+i*MS+om)[0]
    if v < tn: H[v] += 1
garb = [t for t in range(tn) if t not in set(clean)]
sm_clean = sum(type_vals[ot][k] for k in range(len(clean)))
sm_garb = sum(H.get(t, 0) for t in garb)
R['sum_mc_clean'] = sm_clean; R['sum_mc_garb_true'] = sm_garb
R['sum_total'] = sm_clean + sm_garb; R['match_methods'] = (sm_clean + sm_garb) == mn
R['orphan'] = mn - sum(H.values())
# 干净行样本
R['samples'] = [{'t': t, 'mc_read': struct.unpack_from('<H', d, toff+t*TS+ot)[0], 'mc_true': H.get(t, 0)} for t in clean[:10]]
os.makedirs('outlayout', exist_ok=True)
json.dump(R, open('outlayout/decltype.json', 'w'), ensure_ascii=False, indent=1)
L = ['# 国服 2.6.0 declType×mc 联合搜索', '',
     f"- 最佳 declType 偏移={R['best_declType']}  mc 偏移={R['best_mc']}  匹配率={R['best_match_pct']}",
     f"- Σmc(干净)={sm_clean} + 垃圾真值={sm_garb} = {R['sum_total']}  匹配methods({mn})={R['match_methods']}  孤儿={R['orphan']}",
     f"- 样本: {json.dumps(R['samples'], ensure_ascii=False)}", '',
     '## 排行（前 5 declType 偏移）']
for r in results[:5]:
    L.append(f"- declType@{r['declType_off']} ΣH={r['sum_H']} → mc候选 {r['best_mc']}")
open('outlayout/DECLTYPE.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
