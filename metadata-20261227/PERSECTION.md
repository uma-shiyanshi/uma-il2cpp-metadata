# 国服 2.6.0 metadata 逐段解密（自动生成）

- 头密钥 0x66
- 验证: types=33716 methods=225045 fields=267419
- Σmethod_count=219786513 (匹配=False)  Σfield_count=219841435 (匹配=False)
- method token@0x14 断裂=22442
- 有效type行=25337 垃圾行=8379  Σmc(有效)=1011241 匹配methods=False  Σfc(有效)=1152134 匹配fields=False
- 垃圾行样本 [524, 525, 526, 527, 528, 529, 530, 531, 532, 533]
- type 行样本: [{"i": 0, "name": 42, "ns": 9, "mc": 0, "fc": 0}, {"i": 1, "name": 51, "ns": 9, "mc": 2, "fc": 0}, {"i": 2, "name": 79, "ns": 9, "mc": 2, "fc": 0}, {"i": 3, "name": 110, "ns": 118, "mc": 7, "fc": 0}, {"i": 4, "name": 303, "ns": 118, "mc": 7, "fc": 1}, {"i": 5, "name": 414, "ns": 118, "mc": 1, "fc": 1}]

## 逐段密钥
| 段 | key | zeros_id | zeros_xor66 |
|---|---|---|---|
| stringLiteral | 0x0 | 79669 | 27089 |
| stringLiteralData | 0x66 | 3400 | 8267 |
| string | 0x0 | 263422 | 128043 |
| events | 0x0 | 2261 | 4 |
| properties | 0x0 | 243744 | 85192 |
| methods | 0x0 | 1801926 | 604819 |
| parameterDefaultValues | 0x0 | 35520 | 14326 |
| fieldDefaultValues | 0x0 | 445479 | 146437 |
| fieldAndParameterDefaultValueData | 0x0 | 249274 | 93018 |
| fieldMarshaledSizes | 0x0 | 56337 | 18374 |
| parameters | 0x0 | 652018 | 221474 |
| fields | 0x0 | 694342 | 232782 |
| genericParameters | 0x0 | 18304 | 8 |
| genericParameterConstraints | 0x0 | 1396 | 0 |
| genericContainers | 0x66 | 3924 | 10406 |
| nestedTypes | 0x0 | 25384 | 8259 |
| interfaces | 0x0 | 23685 | 1877 |
| vtableMethods | 0x0 | 154866 | 52098 |
| interfaceOffsets | 0x0 | 89906 | 30686 |
| typeDefinitions | 0x0 | 822097 | 273570 |
| images | 0x0 | 1542 | 1 |
| assemblies | 0x0 | 3532 | 2 |
| fieldRefs | 0x0 | 4655 | 4 |
| referencedAssemblies | 0x0 | 1312 | 0 |
| attributeData | 0x0 | 335056 | 112174 |
| attributeDataRange | 0x0 | 138260 | 49151 |
| unresolvedVirtualCall | 0x0 | 10315 | 2656 |
| unresolvedVirtualCallParameterTypes | 0x66 | 5 | 12297 |
| windowsRuntimeStrings | 0x66 | 6 | 2061 |
