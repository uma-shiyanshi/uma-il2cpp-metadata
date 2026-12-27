# 国服 2.6.0 加密对照分析（自动生成）

基线 2.0.5：so 代码页 XOR 0x97 区间 [page+0x2050,page+0x5F50)（1215 段）；metadata 主体 XOR 0x66，首块 16KB 高强度 RJ256。

## 提取
- APK 件数 6989
- so: lib/arm64-v8a/libil2cpp.so 136418056B sha256 3813edecf08bb43d…
- metadata: assets/bin/Data/Managed/Metadata/global-metadata.dat 34046408B sha256 e1510ef3c63a3e75…

## metadata
- 头 64B:
```
0000  94 43 72 12 18 4b 9e ec 66 67 66 66 5e 1a 65 66  .Cr..K..fgff^.ef
0010  5e 1b 65 66 52 70 76 66 0a f5 75 66 8a 60 fe 66  ^.efRpvf..uf.`.f
0020  3e fc cd 66 6e 75 66 66 06 cb cd 66 ae fa 6f 66  >..fnuff...f..of
0030  4e 2c d3 66 c6 84 0b 66 ae 4a 45 67 3e 4c 64 66  N,.f...f.JEg>Ldf
```
- 头 4KB 熵 3.724
- 单字节 XOR 命中 magic: []
- XOR97 头:
```
0000  03 d4 e5 85 8f dc 09 7b f1 f0 f1 f1 c9 8d f2 f1  .......{........
0010  c9 8c f2 f1 c5 e7 e1 f1 9d 62 e2 f1 1d f7 69 f1  .........b....i.
```
- XOR66 头:
```
0000  f2 25 14 74 7e 2d f8 8a 00 01 00 00 38 7c 03 00  .%.t~-......8|..
0010  38 7d 03 00 34 16 10 00 6c 93 13 00 ec 06 98 00  8}..4...l.......
```
- 已知明文 keystream: {27: '3b58c3e8034b9eec66666666', 29: '3b58c3e8054b9eec66666666', 31: '3b58c3e8074b9eec66666666'}
- 周期检测 head: [(8, 0.725), (16, 0.71), (24, 0.698), (32, 0.686), (40, 0.675), (48, 0.667), (56, 0.66), (64, 0.653)]
- 周期检测 mid: [(64, 0.794), (32, 0.79), (128, 0.777), (192, 0.764), (288, 0.764), (96, 0.762), (256, 0.762), (160, 0.759)]
- 高熵块 0/520（>7.5）
- 高熵区样本: []

## so
- 段表: [{'name': '', 'addr': '0x0', 'off': '0x0', 'size': 0, 'flags': 0}, {'name': '.note.gnu.build-id', 'addr': '0x2c0e0', 'off': '0x2c0e0', 'size': 36, 'flags': 2}, {'name': '.hash', 'addr': '0x8478640', 'off': '0x8214640', 'size': 18116, 'flags': 2}, {'name': '.dynsym', 'addr': '0x1a4d0', 'off': '0x1a4d0', 'size': 59688, 'flags': 2}, {'name': '.dynstr', 'addr': '0x2e8', 'off': '0x2e8', 'size': 106983, 'flags': 2}, {'name': '.gnu.version', 'addr': '0x2cc9c', 'off': '0x2cc9c', 'size': 4948, 'flags': 2}, {'name': '.gnu.version_r', 'addr': '0x2dff0', 'off': '0x2dff0', 'size': 96, 'flags': 2}, {'name': '.rela.dyn', 'addr': '0x2e050', 'off': '0x2e050', 'size': 21172320, 'flags': 2}, {'name': '.rela.plt', 'addr': '0x28df8', 'off': '0x28df8', 'size': 13032, 'flags': 66}, {'name': '.plt', 'addr': '0x1461f60', 'off': '0x1461f60', 'size': 8576, 'flags': 6}, {'name': '.text', 'addr': '0x14640e0', 'off': '0x14640e0', 'size': 5173176, 'flags': 6}, {'name': 'il2cpp', 'addr': '0x1953098', 'off': '0x1953098', 'size': 75086628, 'flags': 6}, {'name': '.rodata', 'addr': '0x60eebc0', 'off': '0x60eebc0', 'size': 7416653, 'flags': 2}, {'name': '.eh_frame_hdr', 'addr': '0x6801710', 'off': '0x6801710', 'size': 3327868, 'flags': 2}, {'name': '.eh_frame', 'addr': '0x6b2de90', 'off': '0x6b2de90', 'size': 13138752, 'flags': 2}, {'name': '.gcc_except_table', 'addr': '0x77b59d0', 'off': '0x77b59d0', 'size': 805624, 'flags': 2}, {'name': '.note.android.ident', 'addr': '0x787a4c8', 'off': '0x787a4c8', 'size': 152, 'flags': 2}, {'name': '.fini_array', 'addr': '0x788b048', 'off': '0x787b048', 'size': 16, 'flags': 3}, {'name': '.data.rel.ro', 'addr': '0x788b060', 'off': '0x787b060', 'size': 3396776, 'flags': 3}, {'name': '.dynamic', 'addr': '0x8478470', 'off': '0x8214470', 'size': 464, 'flags': 3}, {'name': '.got', 'addr': '0x7bc86e8', 'off': '0x7bb86e8', 'size': 1258992, 'flags': 3}, {'name': '.got.plt', 'addr': '0x7cfbcd8', 'off': '0x7cebcd8', 'size': 4296, 'flags': 3}, {'name': '.data', 'addr': '0x7cfcda0', 'off': '0x7cecda0', 'size': 5337264, 'flags': 3}, {'name': '.shstrtab', 'addr': '0x0', 'off': '0x8203e50', 'size': 278, 'flags': 0}]
- il2cpp 段: {'name': 'il2cpp', 'off': '0x1953098', 'addr': '0x1953098', 'size': 75086628}
- 2.0.5 页区间 [page+0x2050) 探测（raw/xor97/best 评分，越高越像 ARM64）:
  - page 0x0: raw=0.203 xor97=0.016 best=0xa3:0.281
  - page 0x10000: raw=0.172 xor97=0.203 best=0xd4:0.781
  - page 0x20000: raw=0.141 xor97=0.172 best=0xd4:0.703
  - page 0x30000: raw=0.125 xor97=0.156 best=0xd4:0.797
  - page 0x40000: raw=0.125 xor97=0.172 best=0xd4:0.672
  - page 0x50000: raw=0.156 xor97=0.156 best=0xd4:0.688
  - page 0x60000: raw=0.25 xor97=0.141 best=0xd4:0.656
  - page 0x70000: raw=0.203 xor97=0.156 best=0xd4:0.688
  - page 0x80000: raw=0.141 xor97=0.172 best=0xd4:0.734
  - page 0x90000: raw=0.172 xor97=0.172 best=0xd4:0.719
  - page 0xa0000: raw=0.281 xor97=0.25 best=0xd4:0.797
  - page 0xb0000: raw=0.188 xor97=0.156 best=0xd4:0.719
  - page 0xc0000: raw=0.172 xor97=0.188 best=0xd4:0.797
  - page 0xd0000: raw=0.125 xor97=0.141 best=0xd4:0.734
  - page 0xe0000: raw=0.109 xor97=0.188 best=0xd4:0.781
  - page 0xf0000: raw=0.203 xor97=0.141 best=0xd4:0.719
  - page 0x100000: raw=0.156 xor97=0.172 best=0xd4:0.703
  - page 0x110000: raw=0.172 xor97=0.125 best=0xd4:0.672
  - page 0x120000: raw=0.188 xor97=0.156 best=0xd4:0.719
  - page 0x130000: raw=0.172 xor97=0.156 best=0xd4:0.703
- 整段最优单字节 key: [('0x0', 0.575), ('0x7f', 0.354), ('0x9f', 0.338), ('0xc1', 0.329), ('0x7c', 0.326), ('0x41', 0.323), ('0x3', 0.315), ('0xe3', 0.284)]
