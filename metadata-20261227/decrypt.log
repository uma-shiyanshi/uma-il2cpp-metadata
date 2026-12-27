# 国服 2.6.0 解密验证（自动生成）

## 结论
- metadata：全文件 XOR 0x66 + 前 8 字节还原 magic/version（v27）。
- so：代码页区间 [page+0x2050,page+0x5F50) XOR 0xD4（2.0.5 为 0x97，方案同、密钥换）。

## metadata 验证
- 大小 34046408  头 af1bb1fa1b00000000010000387c0300
- 首段描述符 [('0x100', 228408), ('0x37d38', 1054260), ('0x13936c', 9963244), ('0xab9a58', 4872), ('0xabad60', 629960)]  末段尾 0x20781c8
- parse_metadata.py --check rc=1
```
file      : out260/global-metadata.dec.dat
size      : 34046408
sanity    : 0xFAB11BAF ok, version=27
sections  : 31, gaps=0, last_end=0x20781C8 (file=0x20781C8)
last sec ends at EOF: True
types     : 33716
methods   : 225045 (sum method_count=664230757, MISMATCH)
fields    : 267419 (sum field_count=664195327, MISMATCH)
method token monotonic: breaks=2820

```


## so 验证
- 代码段范围 ['0x14640e0', '0x60eebbc']  段 [('.text', '0x14640e0', 5173176), ('il2cpp', '0x1953098', 75086628)]
- 解密区间数 1（2.0.5 为 1215）
- 首区间 [('0x1950000', '0x1952050', '0x1955f50')]  末区间 [('0x1950000', '0x1952050', '0x1955f50')]
- ARM64 评分 解密前均值 0.297 → 解密后 0.812
- 反汇编样本 @0x1952050: ['0x1952050  b #0x195205c', '0x1952054  cmp x1, #0x19', '0x1952058  b.ls #0x1952338', '0x195205c  mov x4, #0', '0x1952060  mov x5, #0', '0x1952064  b #0x195206c', '0x1952068  mov x4, x1', '0x195206c  ldrh w14, [x0, #0x18]', '0x1952070  mov x9, #0', '0x1952074  mov x10, #0', '0x1952078  mov x12, #0', '0x195207c  mov x11, #0']
