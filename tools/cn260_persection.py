#!/usr/bin/env python3
"""国服 2.6.0 metadata 逐段选择性加密判定 + 正确重建。
假设：每段要么 XOR 0x66，要么明文(key 0x00)。判据：明文含大量 0x00；
对段分别做 ^0x66 与恒等，零字节更多的那个是正确解密。头 8 字节还原 magic/version。"""
import struct, json, os, collections

ENC = 'metadata-20261227/global-metadata.enc.dat'
d = bytearray(open(ENC, 'rb').read())
pairs = struct.unpack_from('<62i', d, 8)  # 头描述符本身是 XOR66？先判定
NAMES = ['stringLiteral','stringLiteralData','string','events','properties','methods',
 'parameterDefaultValues','fieldDefaultValues','fieldAndParameterDefaultValueData','fieldMarshaledSizes',
 'parameters','fields','genericParameters','genericParameterConstraints','genericContainers','nestedTypes',
 'interfaces','vtableMethods','interfaceOffsets','typeDefinitions','images','assemblies','fieldRefs',
 'referencedAssemblies','attributeData','attributeDataRange','unresolvedVirtualCall',
 'unresolvedVirtualCallParameterTypes','unresolvedVirtualCallParameterRanges','windowsRuntimeTypeNames','windowsRuntimeStrings']

def zeros(b): return b.count(0)
def key66_count(b): return b.count(0x66)

# 头描述符：enc 头 8 字节之后是 31 对 (off,size)。判定头是否 XOR66
hdr = bytes(d[8:8+248])
h_id = hdr; h_x = bytes(c ^ 0x66 for c in hdr)
# 合法描述符：off 递增、size 合理。用 XOR66 试解
def desc_valid(b):
    ps = struct.unpack_from('<62i', b, 0)
    off_ok = all(ps[i*2] >= 256 for i in range(31) if ps[i*2+1] > 0)
    return off_ok
hdr_key = 0x66 if desc_valid(h_x) else 0x00
# 重建头
if hdr_key == 0x66:
    for i in range(8, 256): d[i] ^= 0x66
d[0:8] = bytes([0xAF,0x1B,0xB1,0xFA,0x1B,0,0,0])
pairs = struct.unpack_from('<62i', d, 8)
secs = [(pairs[i*2], pairs[i*2+1]) for i in range(31)]

R = {'header_key': hex(hdr_key), 'sections': {}}
keymap = {}
for i, (off, sz) in enumerate(secs):
    if sz == 0: keymap[i] = 0; continue
    seg = bytes(d[off:off+sz])
    seg_x = bytes(c ^ 0x66 for c in seg)
    # 正确解密应含更多 0x00（明文特征）
    z_id, z_x = zeros(seg), zeros(seg_x)
    key = 0x66 if z_x > z_id else 0x00
    keymap[i] = key
    R['sections'][NAMES[i]] = {'off': hex(off), 'size': sz, 'zeros_identity': z_id,
                               'zeros_xor66': z_x, 'key': hex(key),
                               'frac66_after_xor': round(key66_count(seg_x)/sz, 3)}
# 应用逐段密钥
for i, (off, sz) in enumerate(secs):
    if keymap[i] == 0x66:
        for j in range(off, off+sz): d[j] ^= 0x66
open('outlayout/global-metadata.dec2.dat', 'wb').write(d)

# 验证：typeDef/method/field 计数与 Σ 不变量
TS, MS, FS = 88, 32, 12
toff, tsz = secs[19]; moff, msz = secs[5]; foff, fsz = secs[11]
tn, mn, fn = tsz//TS, msz//MS, fsz//FS
sum_m = sum(struct.unpack_from('<H', d, toff+i*TS+0x40)[0] for i in range(tn))
sum_f = sum(struct.unpack_from('<H', d, toff+i*TS+0x44)[0] for i in range(tn))
R['verify'] = {'types': tn, 'methods': mn, 'fields': fn,
               'sum_method_count': sum_m, 'sum_field_count': sum_f,
               'method_match': sum_m == mn, 'field_match': sum_f == fn}
# type 行样本（重建后）
R['type_row_samples'] = [{'i': i, 'name': struct.unpack_from('<I', d, toff+i*TS)[0],
                          'ns': struct.unpack_from('<I', d, toff+i*TS+4)[0],
                          'mc': struct.unpack_from('<H', d, toff+i*TS+0x40)[0],
                          'fc': struct.unpack_from('<H', d, toff+i*TS+0x44)[0]} for i in range(6)]
# method token 单调
bad = 0; prev = -1
for i in range(mn):
    t = struct.unpack_from('<I', d, moff+i*MS+0x14)[0]
    if t < prev: bad += 1
    prev = t
R['verify']['method_token0x14_breaks'] = bad
# 垃圾行过滤验证：name 指针须落在 string 段内
strsz = secs[2][1]
valid = garb = sm = sf = 0
mc_bad = []
for i in range(tn):
    b = toff + i*TS
    nm = struct.unpack_from('<I', d, b)[0]
    mc = struct.unpack_from('<H', d, b+0x40)[0]
    fc = struct.unpack_from('<H', d, b+0x44)[0]
    if nm < strsz:
        valid += 1; sm += mc; sf += fc
    else:
        garb += 1
        if len(mc_bad) < 10: mc_bad.append(i)
R['valid_type_rows'] = valid; R['garbage_type_rows'] = garb
R['sum_mc_valid'] = sm; R['sum_fc_valid'] = sf
R['valid_match_methods'] = (sm == mn); R['valid_match_fields'] = (sf == fn)
R['garbage_row_sample'] = mc_bad
json.dump(R, open('outlayout/persection.json', 'w'), ensure_ascii=False, indent=1)
L = ['# 国服 2.6.0 metadata 逐段解密（自动生成）', '',
     f"- 头密钥 {R['header_key']}",
     f"- 验证: types={tn} methods={mn} fields={fn}",
     f"- Σmethod_count={sum_m} (匹配={sum_m==mn})  Σfield_count={sum_f} (匹配={sum_f==fn})",
     f"- method token@0x14 断裂={bad}",
     f"- 有效type行={valid} 垃圾行={garb}  Σmc(有效)={sm} 匹配methods={sm==mn}  Σfc(有效)={sf} 匹配fields={sf==fn}",
     f"- 垃圾行样本 {mc_bad}",
     f"- type 行样本: {json.dumps(R['type_row_samples'], ensure_ascii=False)}", '',
     '## 逐段密钥', '| 段 | key | zeros_id | zeros_xor66 |', '|---|---|---|---|']
for n, v in R['sections'].items():
    L.append(f"| {n} | {v['key']} | {v['zeros_identity']} | {v['zeros_xor66']} |")
open('outlayout/PERSECTION.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L[:14]))
