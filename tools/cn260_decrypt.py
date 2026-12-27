#!/usr/bin/env python3
"""国服 2.6.0 解密 + 验证。
metadata: 全文件 XOR 0x66，前 8 字节强制还原 magic AF1BB1FA + version 27；用 parse_metadata.py 自检。
so: 自动探测 0x10000 页的 [0x2050,0x5F50) 区间，XOR 0xD4 解密（2.0.5 为 0x97）；ARM64 评分验证。"""
import os, struct, subprocess, collections, json

OUT = 'out260'; os.makedirs(OUT, exist_ok=True)
V = {}

def arm_score(b):
    COMMON = (0xA9,0xA8,0xD1,0xD5,0xF9,0xB9,0x91,0xAA,0xD6,0x94,0x14,0x54,0x35,0x36,0x37,0x71,0x72,0xF8,0x38,0x39,0xD2,0xD3,0x9B,0x9A,0x8B,0xCB,0xEB,0x6B,0x1A,0x5A,0x9E,0x1E,0x4E,0x6E,0x0E,0x2E,0x6D,0x2D)
    n = len(b)//4
    if n == 0: return 0
    return round(sum(1 for i in range(n) if b[i*4+3] in COMMON)/n, 3)

# ---------- metadata ----------
md = open(f'{OUT}/global-metadata.dat', 'rb').read()
dec = bytearray(c ^ 0x66 for c in md)
dec[0:8] = bytes([0xAF, 0x1B, 0xB1, 0xFA, 0x1B, 0x00, 0x00, 0x00])
open(f'{OUT}/global-metadata.dec.dat', 'wb').write(dec)
V['md_size'] = len(dec)
V['md_head'] = bytes(dec[:16]).hex()
# 段描述符数（header 256B = 8 + 31*8）
descs = [struct.unpack_from('<II', dec, 8 + i*8) for i in range(31)]
V['md_first_descs'] = [(hex(o), s) for o, s in descs[:5]]
V['md_last_end'] = hex(descs[-1][0] + descs[-1][1])
r = subprocess.run(['python3', 'tools/parse_metadata.py', f'{OUT}/global-metadata.dec.dat', '--check'],
                   capture_output=True, text=True)
V['parse_check_stdout'] = r.stdout[-2000:]
V['parse_check_stderr'] = r.stderr[-800:]
V['parse_check_rc'] = r.returncode

# ---------- so ----------
so = bytearray(open(f'{OUT}/libil2cpp.so', 'rb').read())
def sections(d):
    e_shoff = struct.unpack_from('<Q', d, 0x28)[0]
    e_shentsize = struct.unpack_from('<H', d, 0x3A)[0]
    e_shnum = struct.unpack_from('<H', d, 0x3C)[0]
    e_shstrndx = struct.unpack_from('<H', d, 0x3E)[0]
    shs = []
    for i in range(e_shnum):
        o = e_shoff + i*e_shentsize
        name, typ, flags, addr, off, size = struct.unpack_from('<IIQQQQ', d, o)
        shs.append(dict(name_off=name, flags=flags, addr=addr, off=off, size=size))
    sd = d[shs[e_shstrndx]['off']:shs[e_shstrndx]['off']+shs[e_shstrndx]['size']]
    for s in shs:
        e = sd.find(b'\0', s['name_off']); s['name'] = sd[s['name_off']:e].decode('utf-8','replace')
    return shs
secs = sections(so)
code = [s for s in secs if s['flags'] & 4 and s['size'] > 100000]
lo = min(s['off'] for s in code); hi = max(s['off']+s['size'] for s in code)
V['code_range'] = [hex(lo), hex(hi)]
V['code_sections'] = [(s['name'], hex(s['off']), s['size']) for s in code]

KEY = 0xD4
# 2.6.0 区间相对段基址对齐（也兼容绝对页对齐）；两种都扫，去重合并后一次性解密
cand = {}
def probe(ro):
    if ro < 0 or ro + 0x200 > len(so): return
    raw = bytes(so[ro:ro+0x200])
    x = bytes(c ^ KEY for c in raw)
    sr, sx = arm_score(raw), arm_score(x)
    if sx > 0.5 and sx > sr + 0.1:
        cand[(ro, ro + (0x5F50-0x2050))] = (sr, sx)
for sec in code:
    base = sec['off']; size = sec['size']
    # 段基址相对对齐
    for k in range(0, size//0x10000 + 1):
        probe(base + k*0x10000 + 0x2050)
    # 绝对页对齐
    p = base & ~0xFFFF
    while p < base + size:
        if base <= p + 0x2050 < base + size:
            probe(p + 0x2050)
        p += 0x10000
# 合并重叠区间
regions = sorted(cand.keys())
merged = []
for a, b in regions:
    if merged and a <= merged[-1][1]:
        merged[-1] = (merged[-1][0], max(merged[-1][1], b))
    else:
        merged.append((a, b))
segs = []; before = []; after = []
for a, b in merged:
    sr, sx = cand.get((a, a+(0x5F50-0x2050)), (None, None))
    for i in range(a, min(b, len(so))):
        so[i] ^= KEY
    segs.append((a - 0x2050, a, b))
    if sr is not None: before.append(sr); after.append(sx)
V['decrypted_segments'] = len(segs)
V['seg_first'] = [(hex(a), hex(b), hex(c)) for a, b, c in segs[:5]]
V['seg_last'] = [(hex(a), hex(b), hex(c)) for a, b, c in segs[-3:]]
V['arm_score_before_avg'] = round(sum(before)/len(before), 3) if before else None
V['arm_score_after_avg'] = round(sum(after)/len(after), 3) if after else None
open(f'{OUT}/libil2cpp.dec.so', 'wb').write(so)
# 写页区间清单（对照 2.0.5 code_xor97_pages.txt）
with open(f'{OUT}/code_xorD4_pages.txt', 'w') as f:
    f.write('# start\tend\t(2.6.0 il2cpp 段按 XOR 0xD4 加密的代码区间)\n')
    for a, b, c in segs:
        f.write(f'{hex(b)}\t{hex(c)}\n')
# 抽样反汇编验证（capstone 若可用）
try:
    from capstone import Cs, CS_ARCH_ARM64, CS_MODE_ARM
    md_obj = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
    sample_off = segs[1][1] if len(segs) > 1 else segs[0][1]
    code_bytes = bytes(so[sample_off:sample_off+64])
    insns = list(md_obj.disasm(code_bytes, sample_off))
    V['disasm_sample_off'] = hex(sample_off)
    V['disasm_sample'] = [f'{hex(i.address)}  {i.mnemonic} {i.op_str}' for i in insns[:12]]
except Exception as e:
    V['disasm'] = f'capstone 不可用: {e}'

json.dump(V, open(f'{OUT}/decrypt_verify.json', 'w'), ensure_ascii=False, indent=1)
L = ['# 国服 2.6.0 解密验证（自动生成）', '',
     '## 结论', '- metadata：全文件 XOR 0x66 + 前 8 字节还原 magic/version（v27）。',
     '- so：代码页区间 [page+0x2050,page+0x5F50) XOR 0xD4（2.0.5 为 0x97，方案同、密钥换）。', '',
     '## metadata 验证', f"- 大小 {V['md_size']}  头 {V['md_head']}",
     f"- 首段描述符 {V['md_first_descs']}  末段尾 {V['md_last_end']}",
     f"- parse_metadata.py --check rc={V['parse_check_rc']}", '```', V['parse_check_stdout'], '```',
     V['parse_check_stderr'], '',
     '## so 验证', f"- 代码段范围 {V['code_range']}  段 {V['code_sections']}",
     f"- 解密区间数 {V['decrypted_segments']}（2.0.5 为 1215）",
     f"- 首区间 {V['seg_first']}  末区间 {V['seg_last']}",
     f"- ARM64 评分 解密前均值 {V['arm_score_before_avg']} → 解密后 {V['arm_score_after_avg']}",
     f"- 反汇编样本 @{V.get('disasm_sample_off')}: {V.get('disasm_sample', V.get('disasm'))}"]
open(f'{OUT}/DECRYPT_VERDICT.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
