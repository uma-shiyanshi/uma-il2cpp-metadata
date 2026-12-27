# 国服 2.0.5 方法体入口表（失败率/训练数值链）

日期：2026-12-27 凌晨。来源：国服 libil2cpp.dec.so 本体反汇编（capstone）+script.json 符号。
**语义纪律：本表全部结论来自国服 so 反汇编实证；无日服推理。**

---

## 一、已展开链路（逐层验证过）

### 训练指令数据流（国服实证）

```
服务器 msgpack → SingleModeHomeInfo DTO（failure_rate@0x38）
  ↓ WorkSingleModeHomeInfo.Apply @0x3C2E394（主填充入口）
  ↓ GetTrainingCommandTurnInfos @0x3C2E9E8（DTO→TurnInfo 列表构建）
  │    ├─ 0x3C2EA2C 泛型分派层（IL2CPP wrapper）
  │    ├─ 0x3C2F31C 逐项转换循环（数组遍历+类型映射）
  │    ├─ 0x3DC5400 DTO 转换函数（SingleModeCommandInfo→运行时对象）
  │    └─ 0x3C2F568 TrainingHorse 匹配循环（List<TrainingHorse>.Find + TurnInfo.ApplyParamsIncDecInfo 调用点）
  ↓ TurnInfo（运行时回合对象）
       ├─ TrainingFailureRate @0x58（缓存字段，getter=0x3D3DFE4）
       ├─ IsEnable @0x38（ObscuredBool）
       └─ TrainingHorseList @0x60
```

### TurnInfo 数值应用（真身已见，@0x3D3E8D4 段）

- 从 DTO 的 **0xF0 / 0x100** 偏移取 ParamsIncDecInfo 列表（两个数组=常规增减+加成增减）；
- 逐项 `bl 0x54DD2B0`（容器 Add）+带 `[obj+0x3C]` 布尔标记的 Set 调用（0x28AD240）；
- 结果写 `[容器+0x20]`。
**结论（国服本体）**：训练数值增减=DTO 列表逐项搬运，客户端应用端无独立计算公式——**数值结果的计算在服务器侧，客户端 Apply 是搬运工**。

### 失败率的国服事实

- `TurnInfo.TrainingFailureRate @0x58` 是**缓存字段**：全 so 无 CalcFailureRate/UpdateFailureRate 类函数（script.json 26 万符号已全查）；
- 46 处"读0x38→写0x58"字节模式命中全部为 Master 构造器巧合，**TurnInfo 构造链无该直传模式的本地计算**；
- **国服客户端不本地计算失败率**——TurnInfo.0x58 的值来自服务器下发的 `SingleModeCommandInfo.failure_rate` 搬运。训练失败判定逻辑在服务器（客户端只显示+上报 current_vital）。
- **含义**：国服失败率公式**在 so 里不存在**——想实证公式只有两条路：服务器下发值统计分析（实机抓包多回合采样），或反编译服务器（不可能）。**"客户端不算失败率"本身就是本轮的国服新结论。**

## 二、方法体入口表（TurnInfo/HomeInfo 全函数）

### Gallop.WorkSingleModeHomeInfo（容器/入口）

| RVA | 方法 | 已验证语义 |
|---|---|---|
| 0x3C2DD04 | get_TurnInfoListDic | 回合字典 getter |
| 0x3C2DD5C | get_DisableCommandIdList | 禁用指令列表 |
| 0x3C2DDB4~0x3C2E194 | 续关四件 getter | available_continue_num 等（字段字典对应） |
| 0x3C2E1F0 | Clear | 清空 |
| **0x3C2E394** | **Apply** | **DTO→运行时 主填充入口** |
| **0x3C2E9E8** | **GetTrainingCommandTurnInfos** | **TurnInfo 构建链头（已展开 4 层）** |
| 0x3C2EB88 | IsEnable | 指令可用性 |
| 0x3C2EDAC | GetShortenRaceStateByGrade | 短缩比赛 |
| 0x3C2ED48 | IsShowTazunaAtHomeTop | 辅导员显示 |
| 0x3C2F138 | ApplyArcCommandInfo | Arc 剧本分支 |
| 0x3C2F398 | AddArcSelectionRaceTurnInfo | Arc 选赛 |
| 0x3C2F4E0 | ApplyFreeCommandInfo | Free 剧本分支 |
| 0x3C2F6BC | ApplyLiveCommandInfo | Live 剧本分支 |
| 0x3C2F960 | ApplySportCommandInfo | Sport 剧本分支 |
| 0x3C2FB3C | ApplyTeamCommandInfo | Team 剧本分支 |
| 0x3C300A0 | ApplyURACommandInfo | URA 剧本分支 |
| 0x3C30338 | ApplyVenusCommandInfo | Venus 剧本分支 |
| 0x3C3066C | .ctor | 构造 |

### Gallop.WorkSingleModeData.TurnInfo（回合对象）

| RVA | 方法 | 已验证语义 |
|---|---|---|
| 0x3D3DACC | get_CommandType | 指令大类 |
| 0x3D3DB98 | get_CommandId | 指令 id |
| 0x3D3DC64 | get_BaseCommandId | 基础指令 |
| 0x3D3DDAC | get_MasterSingleModeTraining | master 训练表引用 |
| 0x3D3DEFC | get_CommandLevel | 训练等级 |
| 0x3D3DFD4 | get_IsEnable | 可用（ObscuredBool@0x38） |
| **0x3D3DFE4** | **get_TrainingFailureRate** | **失败率 getter（读 0x58 缓存）** |
| 0x3D3DFEC | get_TrainingHorseList | 参与者列表 |
| 0x3D3DFF4 / 0x3D3E5E4 | .ctor ×2 | 构造（wrapper 层已入） |
| **0x3D3E85C**（体 0x3D3E8D4） | **ApplyParamsIncDecInfo** | **数值增减应用（真身已见：DTO 0xF0/0x100 双列表逐项搬运）** |
| 0x3D3ECE8 | IsExistTips | 彩蛋存在 |
| 0x3D3EE44 | IsTagTraining | 标签训练 |
| 0x3D3EF38 | GetTagTrainingHorseCount | 标签参与者数 |
| 0x3D3F028 | IsExistItemEffect | 道具效果 |
| 0x3D3F204 | get_ScenarioSportTrainingCommandModel | Sport 剧本模型 |
| 0x3D3F32C | IsExistGuide | 引导存在 |
| 0x3D3F488 / 0x3D3F5E4 | IsExistSoulExplode / SpSoulExplode | 魂爆发 |
| 0x3D3F740 | get_IsVersusEvent | 对战事件 |

## 三、深挖指引（下轮/IDA 侧）

1. **全量反汇编环境（云端已备）**：capstone+script.json 符号自动标注脚本（见 tools/disas.py 模式）；IL2CPP wrapper 模式注意：每函数前段是 init_method 检查（0x4C6D21C）+类型检查，**真身在 wrapper 之后**（0x3D3E85C→0x3D3E8D4 的模式）。
2. **IDA 工作流**：EtherealAO 侧导入 script.json（ida.py 一键）→ 上述 RVA 直接跳转→断点验证。
3. **下一批值得挖的函数**：
   - Apply @0x3C2E394 全展开（主填充：0x58 写入终点的最终确认）
   - 7 个 ApplyXxxCommandInfo（剧本差异逻辑——各剧本失败率/数值修正差异所在）
   - msgpack Formatter 族（HeroesIndexResponse/SingleModeFreeTwinkleRaceNpcInfo 等已定位）——**协议侧字段序全在这批 Formatter 里**（V1 采集协议设计素材）
4. **已排除**：客户端失败率计算（不存在，见上）；46 处字节模式假阳性名单已清洗。
