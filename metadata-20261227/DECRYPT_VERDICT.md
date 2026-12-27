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
- 解密区间数 1190（2.0.5 为 1215）
- 首区间 [('0x14740e0', '0x1476130', '0x147a030'), ('0x14840e0', '0x1486130', '0x148a030'), ('0x14940e0', '0x1496130', '0x149a030'), ('0x14a40e0', '0x14a6130', '0x14aa030'), ('0x14b40e0', '0x14b6130', '0x14ba030')]  末区间 [('0x60c3098', '0x60c50e8', '0x60c8fe8'), ('0x60d3098', '0x60d50e8', '0x60d8fe8'), ('0x60e3098', '0x60e50e8', '0x60e8fe8')]
- ARM64 评分 解密前均值 0.211 → 解密后 0.722
- 反汇编样本 @0x1486130: ['0x1486130  ldr x0, [x8]', '0x1486134  b #0x4b80a30', '0x1486138  ldr x8, [x0, #8]', '0x148613c  mov x1, xzr', '0x1486140  ldr x0, [x8]', '0x1486144  b #0x4b80a30', '0x1486148  ldr x8, [x0, #8]', '0x148614c  mov x1, xzr', '0x1486150  ldr x0, [x8]', '0x1486154  b #0x4b80a30', '0x1486158  ldr x8, [x0, #8]', '0x148615c  mov x1, xzr']
