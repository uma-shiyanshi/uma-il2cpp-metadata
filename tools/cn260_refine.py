#!/usr/bin/env python3
"""国服 2.6.0 metadata 精修：用 method.declType 直方图作真值，定位 type 行 method_count 偏移；
界定垃圾块；再定 field_count 偏移。目标 Σmc=methods、Σfc=fields。"""
import struct, json, collections, os

d = open('metadata-20261227/global-metadata.dec2.dat', 'rb').read()
pairs = struct.unpack_from('<62i', d, 8)
secs = [(pairs[i*2], pairs[i*2+1]) for i in range(31)]
TS, MS, FS = 88, 32, 12
toff, tsz = secs[19]; moff, msz = secs[5]; foff, fsz = secs[11]
tn, mn, fn = tsz//TS, msz//MS, fsz//FS
strsz = secs[2][1]
R = {'types': tn, 'methods': mn, 'fields': fn, 'string_size': strsz}

# 1) 真值：每类型真实方法数（method.declType@+4）
true_mc = collections.Counter(); orphan = 0
for i in range(mn):
    dt = struct.unpack_from('<I', d, moff+i*MS+4)[0]
    if dt < tn: true_mc[dt] += 1
    else: orphan += 1
R['orphan_methods'] = orphan
R['sum_true_mc'] = sum(true_mc.values())

# 2) 垃圾块界定（name 指针越界）
valid_name = [struct.unpack_from('<I', d, toff+t*TS)[0] < strsz for t in range(tn)]
garb = [t for t in range(tn) if not valid_name[t]]
R['garbage_count'] = len(garb)
# 连续垃圾段
runs = []
if garb:
    s = p = garb[0]
    for t in garb[1:]:
        if t == p+1: p = t
        else: runs.append((s, p)); s = p = t
    runs.append((s, p))
R['garbage_runs'] = runs[:20]
R['garbage_runs_count'] = len(runs)
clean = [t for t in range(tn) if valid_name[t]]

# 3) 搜索 method_count 偏移（u16，匹配 true_mc）
mc_match = []
for o in range(0, TS-1, 2):
    m = sum(1 for t in clean if struct.unpack_from('<H', d, toff+t*TS+o)[0] == true_mc.get(t, 0))
    mc_match.append((o, m))
mc_match.sort(key=lambda x: -x[1])
R['mc_offset_ranking'] = [{'off': hex(o), 'match': m, 'of': len(clean)} for o, m in mc_match[:8]]
mc_off = mc_match[0][0]
R['mc_offset_best'] = hex(mc_off); R['mc_best_match'] = mc_match[0][1]

# 4) field_count 偏移：用 Σfc=fields 在干净行上搜（扣除垃圾行贡献）
# 先估垃圾行应贡献的 fc：总 fields - 干净行真实 fc。用候选偏移试
fc_cand = []
for o in range(0, TS-1, 2):
    if o == mc_off: continue
    s_clean = sum(struct.unpack_from('<H', d, toff+t*TS+o)[0] for t in clean)
    fc_cand.append((o, s_clean))
# 真实干净行 fc 总和应 = fn - (垃圾类型拥有的字段数)。垃圾类型字段未知，
# 但 mc 已定：垃圾类型的 mc 可由 true_mc 给出，fc 类似。取使 s_clean 最接近且<=fn 的候选
fc_cand.sort(key=lambda x: abs(x[1]-fn))
R['fc_offset_candidates'] = [{'off': hex(o), 'sum_clean': s} for o, s in fc_cand[:8]]

# 5) 用 best mc 偏移重算 Σ（仅干净行）+ 垃圾类型真值补全
sm_clean = sum(struct.unpack_from('<H', d, toff+t*TS+mc_off)[0] for t in clean)
sm_garb_true = sum(true_mc.get(t, 0) for t in garb)
R['sum_mc_clean_at_best'] = sm_clean
R['sum_mc_garb_true'] = sm_garb_true
R['sum_mc_clean_plus_garbtrue'] = sm_clean + sm_garb_true
R['match_methods'] = (sm_clean + sm_garb_true) == mn

# 6) 干净行样本（best mc 偏移）
R['clean_row_samples'] = [{'t': t, 'name': struct.unpack_from('<I', d, toff+t*TS)[0],
                           'mc_read': struct.unpack_from('<H', d, toff+t*TS+mc_off)[0],
                           'mc_true': true_mc.get(t, 0)} for t in clean[:8]]
os.makedirs('outlayout', exist_ok=True)
json.dump(R, open('outlayout/refine.json', 'w'), ensure_ascii=False, indent=1)
L = ['# 国服 2.6.0 metadata 精修（declType 交叉验证）', '',
     f"- types={tn} methods={mn} fields={fn}  孤儿方法={orphan}  Σtrue_mc={R['sum_true_mc']}",
     f"- 垃圾行={len(garb)}  连续段数={len(runs)}  段样本={runs[:10]}",
     f"- method_count 最佳偏移={hex(mc_off)} 匹配 {mc_match[0][1]}/{len(clean)}",
     f"- mc 偏移排行: {R['mc_offset_ranking']}",
     f"- Σmc(干净行@best)={sm_clean} + 垃圾类型真值={sm_garb_true} = {sm_clean+sm_garb_true}  匹配methods={R['match_methods']}",
     f"- fc 候选: {R['fc_offset_candidates']}",
     f"- 干净行样本: {json.dumps(R['clean_row_samples'], ensure_ascii=False)}"]
open('outlayout/REFINE.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
