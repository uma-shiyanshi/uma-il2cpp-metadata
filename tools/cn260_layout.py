#!/usr/bin/env python3
"""推导国服 2.6.0 metadata 紧凑表行布局。
不变量：Σmethod_count=methods行数、Σfield_count=fields行数；method token 单调。
几何已确认正确（XOR66+头还原），此处只推行宽与行内字段偏移。"""
import struct, json, os

DAT = 'metadata-20261227/global-metadata.dec.dat'
d = open(DAT, 'rb').read()
pairs = struct.unpack_from('<62i', d, 8)
secs = [(pairs[i*2], pairs[i*2+1]) for i in range(31)]
NAMES = ['stringLiteral','stringLiteralData','string','events','properties','methods',
 'parameterDefaultValues','fieldDefaultValues','fieldAndParameterDefaultValueData','fieldMarshaledSizes',
 'parameters','fields','genericParameters','genericParameterConstraints','genericContainers','nestedTypes',
 'interfaces','vtableMethods','interfaceOffsets','typeDefinitions','images','assemblies','fieldRefs',
 'referencedAssemblies','attributeData','attributeDataRange','unresolvedVirtualCall',
 'unresolvedVirtualCallParameterTypes','unresolvedVirtualCallParameterRanges','windowsRuntimeTypeNames','windowsRuntimeStrings']
R = {'sections': {NAMES[i]: {'off': hex(secs[i][0]), 'size': secs[i][1]} for i in range(31)}}
moff, msz = secs[5]; foff, fsz = secs[11]; toff, tsz = secs[19]

# 1) 行宽整除性
div = {}
for name, off, sz, strides in [('typeDefinitions',toff,tsz,[88,84,92,96,80,76,72,68,64,104,108,112,116,120]),
                                ('methods',moff,msz,[32,28,36,40,24,44,48,20,16,52,56]),
                                ('fields',foff,fsz,[12,8,16,4,20,24,28])]:
    div[name] = {'size': sz, 'divisible': {s: {'ok': sz%s==0, 'count': sz//s} for s in strides if sz%s==0}}
R['stride_divisibility'] = div

TS, MS, FS = 88, 32, 12
tn, mn, fn = tsz//TS, msz//MS, fsz//FS
R['assume_88_32_12'] = {'types': tn, 'methods': mn, 'fields': fn,
                        'all_divisible': tsz%TS==0 and msz%MS==0 and fsz%FS==0}

# 2) typeDef 行内 u16 偏移求和（每偏移预算一次）
sum_by_off = {}
for o in range(0, TS-1, 2):
    s = 0
    for i in range(tn):
        s += struct.unpack_from('<H', d, toff + i*TS + o)[0]
    sum_by_off[o] = s
mc_cand = [o for o, s in sum_by_off.items() if s == mn]
fc_cand = [o for o, s in sum_by_off.items() if s == fn]
R['method_count_offset_candidates'] = [hex(o) for o in mc_cand]
R['field_count_offset_candidates'] = [hex(o) for o in fc_cand]
R['count_offset_pairs'] = [[hex(a), hex(b)] for a in mc_cand for b in fc_cand if a != b]
R['sum_by_offset'] = {hex(o): s for o, s in sum_by_off.items()}

# 3) method token 单调性（u32 偏移）
tok = {}
for o in range(0, MS-3, 4):
    bad = 0; prev = -1
    for i in range(mn):
        t = struct.unpack_from('<I', d, moff + i*MS + o)[0]
        if t < prev: bad += 1
        prev = t
    tok[o] = bad
R['method_token_breaks_by_offset'] = {hex(o): b for o, b in tok.items()}
R['method_token_best'] = [hex(o) for o, b in tok.items() if b == 0] or [hex(min(tok, key=tok.get))]

# 4) 若标准行宽不整除，尝试其它行宽组合
if not R['assume_88_32_12']['all_divisible']:
    combos = []
    for ts in div['typeDefinitions']['divisible']:
        for ms in div['methods']['divisible']:
            for fs in div['fields']['divisible']:
                t2, m2, f2 = tsz//ts, msz//ms, fsz//fs
                # 快速 Σ 校验（用 type 行 u16 全偏移）
                sb = {}
                for o in range(0, ts-1, 2):
                    sb[o] = sum(struct.unpack_from('<H', d, toff+i*ts+o)[0] for i in range(t2))
                mc = [o for o,s in sb.items() if s==m2]; fc=[o for o,s in sb.items() if s==f2]
                if mc and fc:
                    combos.append({'type_stride':ts,'method_stride':ms,'field_stride':fs,
                                   'types':t2,'methods':m2,'fields':f2,
                                   'mc':[hex(x) for x in mc],'fc':[hex(x) for x in fc]})
    R['alt_stride_combos'] = combos

# 5) u32 偏移求和（method_count/field_count 可能改为 u32）
sum32 = {}
for o in range(0, TS-3, 4):
    sum32[o] = sum(struct.unpack_from('<I', d, toff+i*TS+o)[0] for i in range(tn))
R['u32_sum_by_offset'] = {hex(o): v for o, v in sum32.items()}
R['mc_u32_candidates'] = [hex(o) for o, v in sum32.items() if v == mn]
R['fc_u32_candidates'] = [hex(o) for o, v in sum32.items() if v == fn]
# u32 低16/高16 分别求和
lo16 = {o: sum(struct.unpack_from('<I', d, toff+i*TS+o)[0] & 0xFFFF for i in range(tn)) for o in range(0, TS-3, 4)}
hi16 = {o: sum(struct.unpack_from('<I', d, toff+i*TS+o)[0] >> 16 for i in range(tn)) for o in range(0, TS-3, 4)}
R['mc_lo16'] = [hex(o) for o,v in lo16.items() if v==mn]; R['mc_hi16'] = [hex(o) for o,v in hi16.items() if v==mn]
R['fc_lo16'] = [hex(o) for o,v in lo16.items() if v==fn]; R['fc_hi16'] = [hex(o) for o,v in hi16.items() if v==fn]
# 6) 转储前 4 个 type 行（88B）
rows_hex = []
for i in range(4):
    b = toff + i*TS
    row = d[b:b+TS]
    nm = struct.unpack_from('<I', d, b)[0]; ns = struct.unpack_from('<I', d, b+4)[0]
    rows_hex.append({'i': i, 'name_off': hex(nm), 'ns_off': hex(ns), 'hex': row.hex()})
R['type_row_samples'] = rows_hex
# 7) method token@0x10 断裂位置样本
brk = []; prev = -1
for i in range(mn):
    t = struct.unpack_from('<I', d, moff+i*MS+0x10)[0]
    if t < prev: brk.append(i)
    prev = t
R['token0x10_break_count'] = len(brk); R['token0x10_break_sample'] = brk[:20]
# 8) 前 4 个 method 行
mrows = []
for i in range(4):
    b = moff+i*MS; mrows.append({'i': i, 'hex': d[b:b+MS].hex()})
R['method_row_samples'] = mrows

os.makedirs('outlayout', exist_ok=True)
json.dump(R, open('outlayout/layout.json','w'), ensure_ascii=False, indent=1)
L = ['# 国服 2.6.0 metadata 表布局推导（自动生成）', '',
     f"- 假设行宽 88/32/12：types={tn} methods={mn} fields={fn} 全整除={R['assume_88_32_12']['all_divisible']}",
     f"- method_count 偏移候选: {R['method_count_offset_candidates']}",
     f"- field_count 偏移候选: {R['field_count_offset_candidates']}",
     f"- 偏移对: {R['count_offset_pairs']}",
     f"- method token 零断裂偏移: {R['method_token_best']}",
     f"- method token 各偏移断裂数: {R['method_token_breaks_by_offset']}"]
L += [f"- u32 mc候选 {R['mc_u32_candidates']} fc候选 {R['fc_u32_candidates']}",
      f"- lo16 mc {R['mc_lo16']} fc {R['fc_lo16']} | hi16 mc {R['mc_hi16']} fc {R['fc_hi16']}",
      f"- token@0x10 断裂 {R['token0x10_break_count']} 样本 {R['token0x10_break_sample']}",
      f"- type行样本 {json.dumps(R['type_row_samples'],ensure_ascii=False)}",
      f"- method行样本 {json.dumps(R['method_row_samples'],ensure_ascii=False)}"]
if 'alt_stride_combos' in R:
    L += ['- 备选行宽组合: ' + json.dumps(R['alt_stride_combos'], ensure_ascii=False)]
open('outlayout/LAYOUT.md','w').write('\n'.join(L)+'\n')
print('\n'.join(L))
