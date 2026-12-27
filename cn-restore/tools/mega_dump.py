#!/usr/bin/env python3
"""国服全量扒取器：七线一次跑完"""
import json, re, struct
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_ARM

d = open('/tmp/cn_il2cpp.dec.so', 'rb').read()
md = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
j = json.load(open('/tmp/cn_dumpout/script.json'))

def toi(a):
    try: return int(a) if isinstance(a, int) else int(str(a), 16)
    except: return None

sym = {}
for m in j.get('ScriptMethod', []):
    a = toi(m.get('Address'))
    if a is not None and a not in sym: sym[a] = m['Name']

R = []          # 报告行
def sec(t): R.append(f"\n## {t}\n")

# ═══ 线 B：7 剧本分支反汇编摘要 ═══
sec("剧本分支函数摘要（ApplyXxxCommandInfo 七件）")
BRANCH = ['ApplyArcCommandInfo','ApplyFreeCommandInfo','ApplyLiveCommandInfo',
          'ApplySportCommandInfo','ApplyTeamCommandInfo','ApplyURACommandInfo','ApplyVenusCommandInfo']
for bn in BRANCH:
    va = None
    for a, n in sym.items():
        if n.endswith('$$' + bn):
            va = a; break
    if not va: R.append(f"- {bn}: 符号未找到"); continue
    try:
        ins = list(md.disasm(d[va:va+4*300], va))
    except:
        R.append(f"- {bn}: 反汇编失败"); continue
    # 抓特征：读 DTO 字段（ldr w?,[x?,#off]）、写 TurnInfo（str w?,[x?,#off]）、master 调用、常量
    reads, writes, calls = [], [], []
    for i in ins:
        if i.mnemonic in ('ldr','ldp') and re.match(r'w\d+, \[x\d+, #0x[0-9a-f]+\]', i.op_str):
            reads.append(i.op_str.split('#')[1].rstrip(']'))
        if i.mnemonic in ('str','stp') and re.match(r'w\d+, \[x\d+, #0x[0-9a-f]+\]', i.op_str):
            writes.append(i.op_str.split('#')[1].rstrip(']'))
        if i.mnemonic == 'bl' and i.op_str.startswith('#'):
            try: t = int(i.op_str[1:], 0)
            except: continue
            if t in sym: calls.append(sym[t].split('$$')[0].split('.')[-1])
    from collections import Counter
    R.append(f"\n### {bn} @0x{va:x}\n- 指令数~{len(ins)}")
    R.append(f"- 读偏移 TOP: {Counter(reads).most_common(6)}")
    R.append(f"- 写偏移 TOP: {Counter(writes).most_common(6)}")
    cc = Counter(calls).most_common(8)
    R.append(f"- 调用 TOP: {cc}")

# ═══ 线 D：比赛/RNG/技能类族全方法表 ═══
sec("比赛/技能/RNG 类族方法表")
FAM = re.compile(r'(RaceDefine|RaceParameter|RaceHorseData|StandaloneSimulator|SkillTrigger|SkillData|RandomUtility|EvaluateRace|RaceGlobal|RaceEngine|SingleModeRace)')
famhits = {}
for a, n in sym.items():
    if FAM.search(n) and '$$' in n:
        cls = n.split('$$')[0]
        famhits.setdefault(cls, []).append((a, n.split('$$')[1] if '$$' in n else n))
R.append(f"覆盖类：{len(famhits)} 个\n")
for cls in sorted(famhits):
    ms = sorted(famhits[cls])
    R.append(f"\n**{cls.split('.')[-1]}**（{len(ms)} 方法）")
    for a, mn in ms[:14]:
        R.append(f"- 0x{a:x} {mn[:60]}")
    if len(ms) > 14: R.append(f"- …+{len(ms)-14} more")

# ═══ 线 F：URL/端点扒取（stringliteral） ═══
sec("网络端点/URL（stringliteral 全扫）")
sl = json.load(open('/tmp/cn_dumpout/stringliteral.json'))
urls = {}
for e in sl:
    v = e.get('value', '')
    if v.startswith(('http', '/api', 'api/', 'wss', 'ws:')) or re.search(r'\.cygames|\.bilibili|mane\.|uma\.', v):
        urls.setdefault(v, e.get('address'))
R.append(f"命中 {len(urls)} 条：\n")
for u, a in sorted(urls.items()):
    R.append(f"- `{u[:100]}` @ {a}")

# ═══ 线 C：ObscuredInt/Bool 解密模式扫描 ═══
sec("ObscuredInt/Bool 解密静态扫描")
# 模式1：eor w?,w?,w?（xor）邻近 ldrb（ObscuredBool 解密=hiddenValue^key）
# 模式2：ldr w8,[x?,#off] 后 8 条内 eor
hits = []
for i in range(0, len(d)-64, 4):
    v = struct.unpack_from('<I', d, i)[0]
    # EOR Wd,Wn,Wm (32bit): 0x4B000000 | Rm<<16 | Rn<<5 | Rd
    if (v & 0x7FE00000) == 0x4A000000:  # EOR 32-bit
        # 前 8 条内 ldrb w?,[x?,#off]（byte 读=ObscuredBool/Int 的高字节特征）
        for k in range(max(0, i-32), i, 4):
            w = struct.unpack_from('<I', d, k)[0]
            if (w & 0xFFC00000) == 0x39400000:  # LDRB Wt,[Xn,#imm]
                hits.append((i, k)); break
R.append(f"EOR⊕LDRB 模式命中：{len(hits)} 处（解密函数候选）")
import bisect
saddrs = sorted(sym.keys())
shown = 0
seen_fn = set()
for i, k in hits:
    fi = bisect.bisect_right(saddrs, i) - 1
    if fi >= 0:
        fa = saddrs[fi]
        if fa not in seen_fn:
            seen_fn.add(fa)
            R.append(f"- 0x{i:x} 所在函数 0x{fa:x}: {sym[fa][:75]}")
            shown += 1
            if shown >= 40: break

# ═══ 线 E：SingleMode 全家方法计数 ═══
sec("SingleMode 相关类族规模统计")
sm = [n for n in sym.values() if 'SingleMode' in n]
R.append(f"SingleMode 相关符号：{len(sm)} 个")

open('/home/z/my-project/cn-csharp/cn-mega-dump.md', 'w').write(
    '# 国服 2.0.5 全量扒取报告（七线合并）\n\n生成：2026-12-27。全部结论=国服 so 本体反汇编。\n' + '\n'.join(R))
print(f"完成 → cn-mega-dump.md（{len(R)} 行）")
