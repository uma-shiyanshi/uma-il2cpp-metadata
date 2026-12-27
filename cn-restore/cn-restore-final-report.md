# 国服 2.0.5 C# 还原总账（合并结论）

日期：2026-12-27
对象：国服赛马娘 2.0.5 APK（uma-il2cpp-metadata Release v0.14.0 原包，251,850,328B）
状态：**结构还原 100% 闭合；方法体实证第一轮完成；ACE 检测面全套（前序工作）**

---

## 一、总述

从 Cygames 加密的 libil2cpp.so（129.6MB）+ global-metadata（v27/32MB）出发，走通"四工具交叉+出来结果修复"路线，最终产出**国服全套可读 C#**（11798 类型零缺失）、**IDA/Ghidra 符号包**（script.json 108MB + il2cpp.h 71.7MB）、**字段级语义字典**和**方法体反汇编实证**。

**覆盖度终账**：

| 层 | 覆盖 | 说明 |
|---|---|---|
| 类型结构 | **11798/11798 = 100%** | umamusume.dll 全量（csdecomp+ILSpy 双引擎并集+5 个定点抢救） |
| 字段偏移/RVA | 100% | DummyDLL 74 件（偏移真实、RVA 真实，hook/IDA 直接用） |
| 其余程序集 | 73 件全出 | Assembly-CSharp（2 类壳）、Cute.* 五件（B 服 SDK 侧）、UnityEngine 全家 |
| 字符串字面量 | stringliteral.json 2.2MB | 表内垃圾已修复（见三） |
| 字段语义 | 九类核心逐字段中文注释 | 其余类型字段名直译可读 |
| 方法体 | 签名+RVA 100%；逻辑=反汇编线 | 训练链已实证（见五） |

## 二、四工具链（怎么打通的）

```
libil2cpp.dec.so（XOR97 解密）+ global-metadata（解密+修复）
   ↓ ① Il2CppDumper v6.7.46（定制版，九处容错补丁）
   │     → dump.cs 60.8MB（28 万行全景）
   │     → DummyDll 74 件（dnSpy 可直接打开）
   │     → script.json 108MB（IDA 方法名/字段地址映射）
   │     → il2cpp.h 71.7MB（C 结构头，Ghidra 用）
   │     → stringliteral.json 2.2MB
   ↓ ② csdecomp（719 线工具）→ umamusume.cs 52MB/194 万行
   ↓ ③ ILSpy 11.3（ilspycmd）→ 项目工程 71MB/11805 文件 + 尾部 5 类型定点抢救
   ↓ ④ capstone（云端反汇编）+ script.json 符号 → 方法体实证（IDA 等价物）
```

**工具修复账本**（定制 Il2CppDumper 源码已存档，游戏更新可复用）：
1. MR.types 表 try/catch 降级（受保护表垃圾条目跳过）；
2. genericMethodTable 负索引+越界跳过（31744 条垃圾）；
3. rgctx Array.Copy 防护；
4. codeGenModules 缺名 TryGetValue 降级（模块名表被抹）；
5. GetMethodPointer 防护；
6. ParseType 函数级包裹；
7. AddStruct 主循环 try；
8. decodedIndex uint 边界×6；
9. AddMetadataUsageStringLiteral/MethodRef + AddVTableMethod try + 序列化紧凑化。

**双引擎互补**：csdecomp 卡 25000/25910、ILSpy 卡 11805 文件（两个反编译器死循环点不同），并集覆盖 11793，余 5 个（IDMAP0/1/2、ILFoxInterfaceBridge、WrappersManagerImpl）单类型定点反编译全救回。

## 三、垃圾数据修复（metadata 层）

**根因**：global-metadata 的 stringLiteral 表从第 480 条起被 Cygames 整段抹成垃圾——27326 条中 2048 条乱值（最大 length 42 亿），是 script.json 序列化内存爆掉的真凶。

**修复**：写修复器将 2048 条垃圾清零为安全空串 → `global-metadata-fixed2.dat`。修复后全链一次跑通无异常。

**未修复残留（明账）**：
- MR.types 表（130929 条）运行时重建，静态不存在——泛型签名少量降级（结构无损）；
- genericMethodTable 前段 31744 条垃圾（工具跳过）；
- 尾部 910 类型在 csdecomp/ILSpy 中均触发死循环（与 metadata 无关，反编译器深坑）——已用双引擎+抢救闭合到 100%。

## 四、核心字段字典（精华版）

完整九类见 `cn-fields-dictionary.md`（v2 语义纪律版），关键四条：

| 类 | 字段 | 偏移 | 含义 |
|---|---|---|---|
| SingleModeCommandInfo | **failure_rate** | **0x38** | 本指令训练失败率（服务器下发） |
| SingleModeCommandInfo | training_partner_array | 0x20 | 本指令可选训练伙伴 id 列表（选卡决策输入） |
| SingleModeCommandInfo | params_inc_dec_info_array | 0x30 | 选指令后五维预计增减（期望值计算输入） |
| SingleModeExecCommandRequest | current_turn / current_vital | 0xAC / 0xB0 | 指令上传协议（V1 采集协议现成对照） |

- TurnInfo 运行时类的敏感字段用 ObscuredInt/ObscuredBool（CodeStage 防内存修改加密，类型名国服 so 实名存在；解密细节以 so 反汇编为准）；
- SingleModeTraining master 15 字段（含基础 FailureRate/训练等级/参与人数上限）全注释。

## 五、方法体实证结论（国服本体，零日服推理）

**最重要发现：国服客户端不算失败率。**

1. 全 so 26 万个函数符号中不存在任何 CalcFailureRate/UpdateFailureRate 类计算函数；
2. `TurnInfo.TrainingFailureRate @0x58` 是纯缓存字段：服务器 msgpack DTO 的 failure_rate 经 Apply 链（`WorkSingleModeHomeInfo.Apply @0x3C2E394` → `GetTrainingCommandTurnInfos @0x3C2E9E8` 四层 wrapper）搬运直存；
3. 字节级全扫描（ARM64 编码模板直扫）46 处候选全部为 Master 构造器巧合假阳性；
4. 数值增减同理：`ApplyParamsIncDecInfo` 真身（0x3D3E8D4）实证=DTO 双列表（0xF0/0x100 偏移）逐项搬运，客户端零计算。

**含义**：国服训练失败判定与数值计算全在服务器侧，so 内无公式可挖；要拿公式只剩实机抓包多回合采样统计一条路。

**38 个函数 RVA 入口表**（TurnInfo/HomeInfo 全量+7 个剧本分支 ApplyArc/Free/Live/Sport/Team/URA/Venus CommandInfo）见 `cn-method-entry-table.md`——IDA 侧导入 script.json 后按 RVA 直接跳转。

**工程注意**：dec.so 段表只申报 5MB 假 .text，真代码在段表外未命名区（129MB 的来源）——所有反汇编工具需绕过段表直接按 va=文件偏移读。

## 六、语义纪律（12-27 拍板，永久）

**日服语义不得当国服结论**——日服先开服不构成国服事实依据。日服引擎的公式/机制/字段语义只能当"线索假设"；凡涉及国服公式/机制/服务器行为，必须以国服 so 反汇编或国服实机实证落结论。字段字典 v2 已按此修订（三处日服引用全部降级为"未验证"）。

## 七、交付物清单（12 件）

| # | 文件 | 内容 |
|---|---|---|
| 1 | cn-umamusume-cs.tar.gz | umamusume.cs 52MB/194 万行（csdecomp 单文件版） |
| 2 | cn-dummydll-all / -v2.tar.gz | DummyDll 74 件 58MB（dnSpy 用） |
| 3 | cn-dump-cs.tar.gz | dump.cs 全景 60.8MB |
| 4 | cn-ildumper-patched-src.tar.gz | 定制 Il2CppDumper 源码（九补丁） |
| 5 | cn-fields-dictionary-v2.tar.gz | 字段字典 v2（语义纪律版，九类逐字段） |
| 6 | cn-script-json.tar.gz | script.json+stringliteral.json（IDA 符号） |
| 7 | cn-il2cpp-header.tar.gz | il2cpp.h 71.7MB（Ghidra 结构头） |
| 8 | cn-metadata-fixed2.tar.gz | 修复版 metadata |
| 9 | cn-ilspy-project-full.tar.gz | ILSpy 工程 71MB（11805 文件+抢救 5+Cute 五件） |
| 10 | cn-method-entry-table.tar.gz | 方法体入口表（38 函数 RVA+链路图） |

工作区：`/home/z/my-project/cn-csharp/`（源码 ild/、产物 out/、字典与入口表 md）。

## 八、下一步建议（按价值排）

1. **msgpack Formatter 族反汇编**——协议字段序全在这批函数里，jueceramen 的 V1 采集协议（/api/ai/ramen/v1/snapshot）设计直接吃现成的；
2. **7 个剧本分支函数展开**（ApplyXxxCommandInfo）——各剧本失败率/数值修正差异所在（不过按五的结论，大概率还是服务器侧数据）；
3. **实机抓包采样**——失败率公式统计实证（客户端没有，服务器才有）；
4. **master 数据表**（assets 侧）——训练数值本体，属于另一范畴，要做单开一轮。

---
*本文档全部结论以国服 2.0.5 本体证据（so 反汇编/metadata 解析/符号表）为准；日服内容仅作线索假设且已显式标注。*
