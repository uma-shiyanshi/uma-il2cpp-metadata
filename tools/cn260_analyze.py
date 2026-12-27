#!/usr/bin/env python3
"""国服 2.6.0 加密对照分析：从 v0.16.0 APK 提取 libil2cpp.so + global-metadata.dat，
对照 2.0.5 方案（so 代码页 XOR 0x97 区间 [page+0x2050,page+0x5F50)；metadata 主体 XOR 0x66，
首块 16KB 高强度）判定 2.6.0 的加密形态。只读分析 + 提取，不改原包。"""
import os, re, json, struct, zipfile, collections, math, hashlib

APK = 'dl/syyjsn_2.6.0.apk'
OUT = 'out260'; os.makedirs(OUT, exist_ok=True)
R = {}

def hx(b, n=64):
    b = b[:n]
    return '\n'.join('%04x  %s  %s' % (i, ' '.join('%02x' % c for c in b[i:i+16]),
                     ''.join(chr(c) if 32 <= c < 127 else '.' for c in b[i:i+16])) for i in range(0, len(b), 16))

def entropy(b):
    if not b: return 0.0
    c = collections.Counter(b); n = len(b)
    return -sum(v/n*math.log2(v/n) for v in c.values())

def ent_map(data, step=65536, limit=None):
    out = []
    rng = range(0, min(len(data), limit) if limit else len(data), step)
    for o in rng:
        out.append((o, round(entropy(data[o:o+step]), 3)))
    return out

# ---------- 提取 ----------
z = zipfile.ZipFile(APK)
names = z.namelist()
so_name = next((n for n in names if n.endswith('lib/arm64-v8a/libil2cpp.so')), None)
md_name = next((n for n in names if n.endswith('global-metadata.dat')), None)
R['apk_entries'] = len(names)
R['so_path'] = so_name; R['md_path'] = md_name
so = z.read(so_name) if so_name else b''
md = z.read(md_name) if md_name else b''
open(f'{OUT}/libil2cpp.so', 'wb').write(so)
open(f'{OUT}/global-metadata.dat', 'wb').write(md)
R['so_size'] = len(so); R['md_size'] = len(md)
R['so_sha256'] = hashlib.sha256(so).hexdigest()
R['md_sha256'] = hashlib.sha256(md).hexdigest()

# ---------- metadata 分析 ----------
M = {}
M['head_hex'] = hx(md, 64)
M['head_entropy'] = round(entropy(md[:4096]), 3)
# 已知明文：magic AF 1B B1 FA + version(27/29/31) + 00 00 00 + 首段 off=0x100
magic = bytes([0xAF, 0x1B, 0xB1, 0xFA])
# 单字节 XOR 爆破
single = []
for k in range(256):
    if bytes(c ^ k for c in md[:4]) == magic:
        ver = md[4] ^ k
        single.append({'key': hex(k), 'version': ver, 'tail_zeros': all((md[i] ^ k) == 0 for i in range(5, 8))})
M['single_byte_xor_hits'] = single
M['xor97_head'] = hx(bytes(c ^ 0x97 for c in md[:32]), 32)
M['xor66_head'] = hx(bytes(c ^ 0x66 for c in md[:32]), 32)
# 已知明文 keystream（试三个版本）
ks_variants = {}
for ver in (27, 29, 31):
    plain = magic + bytes([ver, 0, 0, 0]) + struct.pack('<I', 0x100)
    ks = bytes(md[i] ^ plain[i] for i in range(len(plain)))
    ks_variants[ver] = ks.hex()
M['keystream_from_known_plaintext'] = ks_variants
# 周期检测（自相关）：在头部 4KB 与中段 64KB 采样
def period_scan(data, maxp=4096, sample=8192):
    seg = data[:sample]
    best = []
    for p in range(1, min(maxp, sample//2)):
        match = sum(1 for i in range(sample-p) if seg[i] == seg[i+p])
        ratio = match/(sample-p)
        if ratio > 0.5:
            best.append((p, round(ratio, 3)))
    best.sort(key=lambda x: -x[1])
    return best[:8]
M['period_head'] = period_scan(md, 1024, 4096)
M['period_mid'] = period_scan(md[len(md)//2:], 1024, 8192)
M['ent_map'] = ent_map(md, 65536)
# 分区分类：高熵(>7.5)=加密 / 低熵=明文
hi = [o for o, e in M['ent_map'] if e > 7.5]
M['high_entropy_blocks'] = len(hi); M['total_blocks'] = len(M['ent_map'])
M['high_entropy_ranges_sample'] = hi[:20]
# 若单字节命中，验证全文件一致性（抽样段是否解出可读字符串）
if single:
    k = int(single[0]['key'], 16)
    dec = bytes(c ^ k for c in md)
    M['decoded_magic'] = dec[:4].hex()
    strs = re.findall(rb'[ -~]{6,}', dec[:200000])
    M['decoded_strings_sample'] = [s.decode() for s in strs[:15]]
R['metadata'] = M

# ---------- so 分析 ----------
S = {}
S['head_hex'] = hx(so, 64)
# ELF64 段表
def elf_sections(d):
    if d[:4] != b'\x7fELF': return []
    e_shoff = struct.unpack_from('<Q', d, 0x28)[0]
    e_shentsize = struct.unpack_from('<H', d, 0x3A)[0]
    e_shnum = struct.unpack_from('<H', d, 0x3C)[0]
    e_shstrndx = struct.unpack_from('<H', d, 0x3E)[0]
    shs = []
    for i in range(e_shnum):
        o = e_shoff + i*e_shentsize
        name, typ, flags, addr, off, size = struct.unpack_from('<IIQQQQ', d, o)
        shs.append(dict(name_off=name, type=typ, flags=flags, addr=addr, off=off, size=size))
    strtab = shs[e_shstrndx]
    sd = d[strtab['off']:strtab['off']+strtab['size']]
    for s in shs:
        e = sd.find(b'\0', s['name_off'])
        s['name'] = sd[s['name_off']:e].decode('utf-8', 'replace')
    return shs
secs = elf_sections(so)
S['sections'] = [{'name': s['name'], 'addr': hex(s['addr']), 'off': hex(s['off']), 'size': s['size'], 'flags': s['flags']} for s in secs]
il2 = next((s for s in secs if s['name'] == 'il2cpp'), None)
if not il2:
    il2 = max((s for s in secs if s['flags'] & 4 and s['size'] > 1000000), key=lambda s: s['size'], default=None)
S['il2cpp_section'] = {'name': il2['name'], 'off': hex(il2['off']), 'addr': hex(il2['addr']), 'size': il2['size']} if il2 else None

# ARM64 合法性评分：常见 opcode 高字节频率
COMMON = (0xA9, 0xA8, 0xD1, 0xD5, 0xF9, 0xB9, 0x91, 0xAA, 0xD6, 0x94, 0x14, 0x54, 0x35, 0x36, 0x37, 0x71, 0x72, 0xF8, 0x38, 0x39, 0xD2, 0xD3, 0x9B, 0x9A, 0x8B, 0xCB, 0xEB, 0x6B, 0x1A, 0x5A, 0x9E, 0x1E, 0x4E, 0x6E, 0x0E, 0x2E, 0x6D, 0x2D, 0xA9, 0x6D)
def arm_score(b):
    if len(b) < 4: return 0
    n = len(b)//4
    hit = sum(1 for i in range(n) if b[i*4+3] in COMMON)
    return round(hit/n, 3)

if il2:
    base = il2['off']; size = il2['size']
    # 2.0.5 页区间探测：page 对齐 0x10000，区间 [0x2050,0x5F50)
    probes = []
    for pg in range(0, min(size, 0x400000), 0x10000):
        ro = base + pg + 0x2050
        if ro + 0x100 > len(so): break
        raw = so[ro:ro+0x100]
        x97 = bytes(c ^ 0x97 for c in raw)
        # 单字节爆破取最优
        best = max(((k, arm_score(bytes(c ^ k for c in raw))) for k in range(256)), key=lambda t: t[1])
        probes.append({'page': hex(pg), 'raw_score': arm_score(raw), 'xor97_score': arm_score(x97),
                       'best_key': hex(best[0]), 'best_score': best[1]})
    S['page_probes_2050'] = probes[:40]
    # 全段熵图（4KB）找加密区
    S['il2_ent_map_4k'] = ent_map(so[base:base+size], 4096, 0x400000)
    # 整段单字节爆破评分（采样首 64KB）
    sample = so[base:base+0x10000]
    S['whole_section_best_keys'] = sorted(((hex(k), arm_score(bytes(c ^ k for c in sample))) for k in range(256)), key=lambda t: -t[1])[:8]
R['so'] = S

json.dump(R, open(f'{OUT}/analysis.json', 'w'), ensure_ascii=False, indent=1)

# ---------- 报告 ----------
L = ['# 国服 2.6.0 加密对照分析（自动生成）', '',
     '基线 2.0.5：so 代码页 XOR 0x97 区间 [page+0x2050,page+0x5F50)（1215 段）；metadata 主体 XOR 0x66，首块 16KB 高强度 RJ256。', '',
     '## 提取', f"- APK 件数 {R['apk_entries']}", f"- so: {R['so_path']} {R['so_size']}B sha256 {R['so_sha256'][:16]}…",
     f"- metadata: {R['md_path']} {R['md_size']}B sha256 {R['md_sha256'][:16]}…", '',
     '## metadata', f"- 头 64B:\n```\n{M['head_hex']}\n```",
     f"- 头 4KB 熵 {M['head_entropy']}", f"- 单字节 XOR 命中 magic: {M['single_byte_xor_hits']}",
     f"- XOR97 头:\n```\n{M['xor97_head']}\n```", f"- XOR66 头:\n```\n{M['xor66_head']}\n```",
     f"- 已知明文 keystream: {M['keystream_from_known_plaintext']}",
     f"- 周期检测 head: {M['period_head']}", f"- 周期检测 mid: {M['period_mid']}",
     f"- 高熵块 {M['high_entropy_blocks']}/{M['total_blocks']}（>7.5）", f"- 高熵区样本: {M['high_entropy_ranges_sample']}"]
if 'decoded_strings_sample' in M:
    L += [f"- 单字节解出字符串样本: {M['decoded_strings_sample']}"]
L += ['', '## so', f"- 段表: {S['sections']}", f"- il2cpp 段: {S['il2cpp_section']}"]
if 'page_probes_2050' in S:
    L += ['- 2.0.5 页区间 [page+0x2050) 探测（raw/xor97/best 评分，越高越像 ARM64）:']
    for p in S['page_probes_2050'][:20]:
        L.append(f"  - page {p['page']}: raw={p['raw_score']} xor97={p['xor97_score']} best={p['best_key']}:{p['best_score']}")
    L += [f"- 整段最优单字节 key: {S['whole_section_best_keys']}"]
open(f'{OUT}/REPORT.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L[:60]))
