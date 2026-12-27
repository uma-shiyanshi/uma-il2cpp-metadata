# 国服 2.0.5 核心数据类字段字典（C# 还原版）

来源：libil2cpp.dec.so + global-metadata.fixed2.dat → 定制 Il2CppDumper → csdecomp。
字段偏移为 DummyDLL 还原的真实偏移（hook 读取直接用）；RVA 为方法在 so 内的真实地址（IDA 定位用）。
适用：cn-ura 插件 getter 开发 / 采集管道 / AI 决策数据面。
日期：2026-12-27

**语义纪律**：本字典"含义"栏的依据=国服字段名直译+游戏通用常识（UI 层面）。凡涉及**公式/机制/服务器行为**（失败率算法、体力验算、加成计算）——**均未验证**，一律不得引用日服引擎结论替代，必须以国服 so 反汇编（RVA+script.json）或国服实机抓包实证后才可升级为结论。日服仅可作为"线索假设的来源"。

---

## 一、SingleModeHomeInfo —— 训练主页快照（回合开始时服务器下发）

`namespace Gallop` / msgpack 序列化 DTO（SingleModeHomeInfoFormatter）

| 偏移 | 字段 | 类型 | 含义 | 用途 |
|---|---|---|---|---|
| 0x10 | command_info_array | SingleModeCommandInfo[] | 本回合全部可选指令条目（每个=训练/休息/外出/比赛按钮） | **决策核心输入**：逐条读 failure_rate/参与卡后喂 AI |
| 0x18 | race_entry_restriction | int | 出赛限制状态（某些回合禁止比赛等） | 过滤 AI 可选动作 |
| 0x20 | disable_command_id_array | int[] | 被禁用的指令 id 列表 | 同上，双保险过滤 |
| 0x28 | available_continue_num | int | 可用续关次数 | 续关决策 |
| 0x2C | available_free_continue_num | int | 可用免费续关次数 | 同上 |
| 0x30 | free_continue_num | int | 免费续关剩余 | 同上 |
| 0x38 | free_continue_time | long | 免费续关恢复时间戳（Unix 秒） | 计时恢复 |
| 0x40 | continue_unlock_flag | bool | 续关功能解锁标记 | UI/逻辑门 |
| 0x44 | shortened_race_state | int | 短缩比赛状态 | 特殊剧情线 |
| 0x48 | special_home_id | int | 特殊主页 id | 特殊回合识别 |

## 二、SingleModeCommandInfo —— 指令条目（决策的最小单元）

`namespace Gallop` / msgpack DTO

| 偏移 | 字段 | 类型 | 含义 | 用途 |
|---|---|---|---|---|
| 0x10 | command_type | int | 指令大类（训练/休息/外出/比赛/…，枚举 SingleModeDefine.CommandType） | AI 动作分类 |
| 0x14 | command_id | int | 指令 id（速/耐/力/根/智、休 1/2 等具体指令） | 精确动作 |
| 0x18 | is_enable | int | 本回合该指令是否可用 | 过滤 |
| 0x20 | training_partner_array | int[] | **本指令可选的训练伙伴（支援卡/友人）id 列表** | 选卡决策（影响加成与失败率） |
| 0x28 | tips_event_partner_array | int[] | 会触发彩蛋事件的伙伴 id | 事件预判 |
| 0x30 | params_inc_dec_info_array | SingleModeParamsIncDecInfo[] | 选该指令后五维数值的预计增减 | **期望值计算直接输入** |
| **0x38** | **failure_rate** | **int** | **本指令训练失败率** | 字段名/位置来自国服 so 还原本体；国服失败率公式（是否与日服引擎相同）**未验证**——须国服 so 反汇编实证（RVA 走 script.json）或实机抓包验证后才能下结论 |

## 三、SingleModeTraining —— 训练指令 master（静态数据表）

`namespace Gallop` / readonly 字段（从 master 表加载）

| 字段 | 类型 | 含义 |
|---|---|---|
| Id | int | 训练条目 id（主键） |
| CommandId | int | 对应指令 id |
| BaseCommandId | int | 基础指令 id（Lv2/Lv3 训练共享 base） |
| CommandLevel | int | 训练等级（剧本设施等级提升后 Lv 上调） |
| CommandType | int | 指令大类 |
| CutinFileId | int | cutin 动画文件 |
| MaxCharaNum | int | 本训练最大参与人数 |
| FailureRate | int | **基础失败率（master 侧；实际失败率=公式换算后的 CommandInfo.failure_rate）** |
| MenuBgId / MenuBgSubId | int | 训练界面背景 |
| MotionSet | int | 动作集 |
| SaboriType | int | 偷懒类型（好调/不调训练员相关 ±2 好/坏事件的表现型） |
| DressType / DressId | int | 训练服类型/服装 |
| GroupId | int | 分组 |
| Name | string | 显示名（getter RVA 0x53AF7A4） |

## 四、SingleModeTrainingEffect / TrainingPlate —— 训练效果与数值档位 master

**TrainingEffect**（每条指令的效果表）：
| 字段 | 含义 |
|---|---|
| Id / CommandId | 主键/所属指令 |
| SubId | 子项 id（同指令多效果区分） |
| ResultState | 触发结果状态（成功/失败/大成功分支） |
| TargetType | 效果目标五维（速度/耐力/力量/根性/智力枚举） |
| EffectValue | 效果值（加/减量） |
| ScenarioId | 剧本 id（跨剧本差异效果） |

**TrainingPlate**（数值档位表）：
| 字段 | 含义 |
|---|---|
| Id / ScenarioId | 主键/剧本 |
| ValueMin / ValueMax | 档位数值区间（训练量浮动范围） |

## 五、SingleModeTurn —— 回合 master

| 字段 | 含义 |
|---|---|
| Id / TurnSetId | 主键/回合组 |
| Turn / Year / Month / Half / Period | 回合序号/年/月/前后半/上下旬（育成时间轴定位） |
| UniqueCommand | 本回合专属指令（剧情/比赛回合） |
| （其余字段为事件/剧本控制项） | |

## 六、TurnInfo —— 运行时回合状态（内存态，非 msgpack）

`namespace Gallop`。**注意：敏感数值用 ObscuredInt/ObscuredBool（类型名在国服还原 C# 里实名存在；CodeStage 防内存修改库，存储=key^value），解密细节以国服 so 反汇编（RVA 见 umamusume.cs 对应 getter）为准。**

| 字段 | 类型 | 含义 | 用途 |
|---|---|---|---|
| ParamIncDecInfoDic | Dictionary<ParameterType, ParamsIncDecInfo> | 本回合五维增减字典 | 数值追踪 |
| BonusParamIncDecInfoDic | 同上 | 加成增减（事件/buff） | 同上 |
| ArcGlobalExp | ObscuredInt | Arc（全球）经验 | 剧本线 |
| LivePerformanceIncDecInfoDic | Dictionary<Performance, int> | Live 表现增减 | Live 剧本线 |
| VenusSpiritEffectInfoList | List<SingleModeVenusSphereInfo> | Venus 精灵效果 | Venus 剧本线 |
| VenusId | ObscuredInt | Venus id | 同上 |
| CommandType / CommandId / BaseCommandId | 枚举属性 | 当前回合选中的指令 | 回放对账 |

## 七、SingleModeParamsIncDecInfo —— 数值增减条目

| 字段 | 类型 | 含义 |
|---|---|---|
| target_type | int | 目标五维枚举 |
| value | int | 增减值（负=减少） |

## 八、SingleModeExecCommandRequest —— 指令执行上传协议（采集侧核心）

`namespace Gallop` / `RequestBase<SingleModeExecCommandResponse>`（网络请求 DTO，序列化上传）

| 偏移 | 字段 | 类型 | 含义 | 用途 |
|---|---|---|---|---|
| 0x9C | command_type | int | 选择的指令大类 | **执行侧与决策侧对账** |
| 0xA0 | command_id | int | 选择的指令 id | 同上 |
| 0xA4 | command_group_id | int | 指令组 | 同上 |
| 0xA8 | select_id | int | 选择项（选卡/选项） | 同上 |
| 0xAC | current_turn | int | 当前回合 | 对齐 |
| 0xB0 | **current_vital** | int | **当前体力**（客户端上报值） | 字段语义（服务器是否用它验算失败率、验算公式是什么）**未验证**——以国服实机抓包/so 反汇编为准 |

同族：SingleModeArcExecCommandRequest（Arc 剧本变体，字段同构）。

## 九、TrainingHorse —— 训练参与者（运行时）

PositionId（ObscuredInt 编排位）/ IsTips（ObscuredBool 彩蛋标记）/ IsGuest（guest 角色）。

---

## 附：工具链与产物对账

| 产物 | 大小 | 用途 |
|---|---|---|
| umamusume.cs | 52MB / 25910 类 | 全结构 C#（本字典的源） |
| dump.cs | 60.8MB | 全景文本（6694 命名空间） |
| DummyDll/ 74 件 | 58MB | dnSpy 直接打开 |
| script.json | 108MB | IDA/Ghidra 方法名/字段地址映射 |
| il2cpp.h | 71.7MB | C 结构头（Ghidra with struct 用） |
| stringliteral.json | 2.2MB | 字符串字面量地址表 |

**数据修复记录**：global-metadata 的 stringLiteral 表第 480 条起被 Cygames 抹成垃圾（2048 条乱 length，最大 42 亿）——已清零修复（cn_metadata_fixed2.dat），修复后全链无异常跑通。
**未修复残留**：MR.types 表（130929 条）运行时重建（静态不存在）——C# 侧泛型签名少量降级；genericMethodTable 前段 31744 条垃圾已由工具跳过；尾部 910 类型（csdecomp 卡死区）用修复版 metadata 重跑中。
