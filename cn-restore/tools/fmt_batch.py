#!/usr/bin/env python3
"""msgpack Formatter 族批量协议解密器"""
import json, re
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_ARM

d = open('/tmp/cn_il2cpp.dec.so', 'rb').read()
md = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
j = json.load(open('/tmp/cn_dumpout/script.json'))

def toi(a):
    try: return int(a) if isinstance(a, int) else int(str(a), 16)
    except: return None

fmts = {}
for m in j.get('ScriptMethod', []):
    n = m['Name']
    a = toi(m.get('Address'))
    if a is None: continue
    if n.endswith('$$Deserialize') and '$$' in n:
        fmts[a] = n

sym = {}
for m in j.get('ScriptMethod', []):
    a = toi(m.get('Address'))
    if a is not None: sym[a] = m['Name']

src = open('/tmp/cn_cs2/umamusume.cs').read()
cls_fields = {}
for m in re.finditer(r'(?m)^public (?:sealed |abstract )?class (\w+)\b[^\n]*\n\{\n((?:\t\[Token[^\n]*\n|\t\[FieldOffset[^\n]*\n|\t\[field: [^\n]*\n|\tpublic [^\n]*\n)*)', src):
    cname, body = m.group(1), m.group(2)
    fields = re.findall(r'\tpublic ([\w\[\]<>., ]+?) (\w+);', body)
    if fields and cname not in cls_fields:
        cls_fields[cname] = [f[1] for f in fields]

def dto_name(fmtname):
    n = fmtname.split('$$')[0]
    t = n.split('.Formatters.')[1] if '.Formatters.' in n else n.split('.')[-1]
    return t[:-9] if t.endswith('Formatter') else t

READ_MAP = {
    'MessagePack.MessagePackBinary$$ReadInt32': 'int32',
    'MessagePack.MessagePackBinary$$ReadString': 'string',
    'MessagePack.MessagePackBinary$$ReadSingle': 'float32',
    'MessagePack.MessagePackBinary$$ReadBoolean': 'bool',
    'MessagePack.MessagePackBinary$$ReadInt64': 'int64',
    'MessagePack.MessagePackBinary$$ReadDouble': 'float64',
    'MessagePack.MessagePackBinary$$ReadByte': 'byte',
    'MessagePack.MessagePackBinary$$ReadSByte': 'sbyte',
    'MessagePack.MessagePackBinary$$ReadInt16': 'int16',
    'MessagePack.MessagePackBinary$$ReadUInt16': 'uint16',
    'MessagePack.MessagePackBinary$$ReadUInt32': 'uint32',
    'MessagePack.MessagePackBinary$$ReadUInt64': 'uint64',
    'MessagePack.MessagePackBinary$$ReadChar': 'char',
}

def analyze(va):
    try:
        ins = list(md.disasm(d[va:va+4*400], va))
    except:
        return None
    is_map = False
    is_arr = False
    nkey = 0
    reads = []
    for ii in ins:
        if ii.mnemonic == 'bl' and ii.op_str.startswith('#'):
            try: t = int(ii.op_str[1:], 0)
            except: continue
            s = sym.get(t, '')
            if '$$ReadMapHeader' in s: is_map = True
            elif '$$ReadArrayHeader' in s: is_arr = True
            elif s in READ_MAP: reads.append(READ_MAP[s])
            elif 'GetFormatterWithVerify' in s: reads.append('nested')
    for ii in ins:
        if ii.mnemonic == 'cmp' and ii.op_str.startswith('w8, #'):
            try: nkey = int(ii.op_str.split('#')[1]) + 1
            except: pass
            break
    return (is_map, is_arr, nkey, reads)

out = []
seen = set()
for va, name in sorted(fmts.items()):
    dto = dto_name(name)
    if dto in seen or not dto: continue
    seen.add(dto)
    r = analyze(va)
    if not r: continue
    is_map, is_arr, nkey, reads = r
    fields = cls_fields.get(dto, [])
    out.append({'dto': dto, 'rva': va, 'map': is_map, 'array': is_arr,
                'keys': nkey, 'fields': fields, 'reads': reads,
                'fmt': name.split('$$')[0]})

with open('/home/z/my-project/cn-csharp/cn-protocol-table.md', 'w') as f:
    f.write('# 国服 2.0.5 msgpack 协议字段序全表（Formatter 族批量解密）\n\n')
    f.write('来源：libil2cpp.dec.so 反汇编（Deserialize 函数逐个分析）+C# 字段声明序对齐。\n')
    f.write(f'分析 Formatter：{len(out)} 个。日期：2026-12-27。\n')
    f.write('说明：Map 模式下 key=字段序号（0-based，对应 C# 字段声明序）；字段名来自国服 C# 还原本体。\n\n---\n\n')
    full = 0
    for o in out:
        f.write(f"## {o['dto']}\n\n")
        f.write(f"`{o['fmt']}$Deserialize @0x{o['rva']:x}` | 模式：{'Map' if o['map'] else ('Array' if o['array'] else '?')} | key 数：{o['keys']}\n\n")
        if o['fields']:
            full += 1
            f.write('| key | 字段名 |\n|---|---|\n')
            for i, fn in enumerate(o['fields']):
                f.write(f"| {i} | {fn} |\n")
            f.write('\n')
        if o['reads']:
            uniq = []
            for x in o['reads']:
                if x not in uniq: uniq.append(x)
            f.write(f"读类型：{', '.join(uniq[:12])}\n\n")
print(f"完成 {len(out)} 个 Formatter（{full} 个带字段全表）→ cn-protocol-table.md")
