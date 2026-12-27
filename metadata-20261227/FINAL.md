# 国服 2.6.0 解密链 · 终局结论（2026-12-27）

## 一、加密方案（已破）
- **so 代码段**：XOR **0xD4**（2.0.5 为 0x97），区间相对段基址对齐 `段基址+k×0x10000+0x2050 … +0x5F50`，共 **1190 段**。ARM64 评分 0.211→0.722，反汇编验证通过。
- **metadata**：**按段选择性加密**——部分段明文（stringLiteral/string/events/properties/typeDefinitions 等），部分段 XOR 0x66（stringLiteralData/methods 等）。头 8 字节还原 magic FAB11BAF + version 27。全文件一刀切 XOR66 是错的。

## 二、表布局（已确认 = 与 2.0.5 相同）
| 表 | 行宽 | 关键字段 |
|---|---|---|
| typeDefinition | 88 B | name@0x00, ns@0x04, **method_count(u16)@0x40**, field_count(u16)@0x44, token@0x54 |
| methodDefinition | 32 B | name@0x00, **declType@0x04**, token@0x14, paramCount=dword@0x1C>>16 |
| fieldDefinition | 12 B | name@0x00, typeIndex@0x04, token@0x08 |

**确认证据**：以 declType@0x04 建每类型真实方法数直方图 H，在 16999 个"真正拥有方法的类型"上，type 行 method_count@0x40 与 H 匹配 **16851/16999 = 99.1%**。

## 三、Σ 不齐的唯一原因：周期性垃圾块
- 8379 个 type 行被 Cygames 抹成垃圾，呈 **45 段周期性分布**（每段约 186 行、间隔约 745 行：524-710、1269-1454、2014-2199…）。
- 与 2.0.5 的 stringLiteral/genericMethodTable 垃圾同款，用既有"跳过/清零修复"逻辑处理即可，**不是布局问题**。
- 孤儿方法 56085（declType 指向被抹类型），属垃圾块连带损失，与 2.0.5 一致。

## 四、纠正本轮两处误判
1. "2.6.0 表布局重排"——错。正确逐段解密后布局与 2.0.5 相同。
2. 联合搜索榜首 declType@0x14（token）99.8% 匹配——零值简并假象，已用 owners 匹配排除。

## 五、成品（metadata-20261227/）
- libil2cpp.dec.so.gz（解密 so）、code_xorD4_pages.txt（1190 区间）
- global-metadata.dec2.dat（逐段正确解密）、global-metadata.enc.dat（原件）
- PERSECTION.md（逐段密钥表）、MC.md（owners 匹配）、DECLTYPE.md、LAYOUT.md、DECRYPT_VERDICT.md

## 六、下一步（机械收尾）
用定制 Il2CppDumper（九补丁）跑 dec2.dat + dec.so → 2.6.0 全套 C# / DummyDll / script.json，再 diff 2.0.5 看新增 6.8MB 代码的新类/新方法。垃圾块按既有跳过逻辑处理。
