# 国服 2.0.5 全量扒取报告（七线合并）

生成：2026-12-27。全部结论=国服 so 本体反汇编。

## 剧本分支函数摘要（ApplyXxxCommandInfo 七件）


### ApplyArcCommandInfo @0x3c2f138
- 指令数~300
- 读偏移 TOP: [('0x18', 5), ('0x10', 1), ('0x20', 1), ('0xe0', 1)]
- 写偏移 TOP: [('0x78', 1)]
- 调用 TOP: [('WrappersManagerImpl', 6), ('TurnInfo', 3), ('ILFoxDynamicMethodWrapper', 2), ('List<List<AnObjectControlInfo>>', 2), ('<>c__DisplayClass36_0', 1), ('Dictionary<AnShaderVariantTypes, Dictionary<Shader, Shader>>', 1), ('CharaGradeType[]>', 1), ('List<AnBase>', 1)]

### ApplyFreeCommandInfo @0x3c2f4e0
- 指令数~300
- 读偏移 TOP: [('0x18', 8), ('0x10', 2)]
- 写偏移 TOP: []
- 调用 TOP: [('WrappersManagerImpl', 4), ('ILFoxDynamicMethodWrapper', 2), ('Dictionary<AnShaderVariantTypes, Dictionary<Shader, Shader>>', 2), ('CharaGradeType[]>', 2), ('List<AnBase>', 2), ('TurnInfo', 2), ('Dictionary<FilterMenu, int>', 2), ('<>c__DisplayClass38_0', 1)]

### ApplyLiveCommandInfo @0x3c2f6bc
- 指令数~300
- 读偏移 TOP: [('0x18', 8), ('0x10', 2)]
- 写偏移 TOP: []
- 调用 TOP: [('WrappersManagerImpl', 4), ('ILFoxDynamicMethodWrapper', 2), ('Dictionary<AnShaderVariantTypes, Dictionary<Shader, Shader>>', 2), ('CharaGradeType[]>', 2), ('List<AnBase>', 2), ('Dictionary<FilterMenu, int>', 2), ('TurnInfo', 2), ('<>c__DisplayClass39_0', 1)]

### ApplySportCommandInfo @0x3c2f960
- 指令数~300
- 读偏移 TOP: [('0x18', 7), ('0x10', 2), ('0xe0', 1)]
- 写偏移 TOP: [('0x10', 1)]
- 调用 TOP: [('WrappersManagerImpl', 4), ('CharaGradeType[]>', 3), ('List<AnBase>', 3), ('ILFoxDynamicMethodWrapper', 2), ('Dictionary<AnShaderVariantTypes, Dictionary<Shader, Shader>>', 2), ('<>c__DisplayClass40_0', 1), ('TurnInfo', 1), ('<>c__DisplayClass41_0', 1)]

### ApplyTeamCommandInfo @0x3c2fb3c
- 指令数~300
- 读偏移 TOP: [('0x18', 8), ('0xe0', 2), ('0x10', 1)]
- 写偏移 TOP: [('0x10', 3), ('0x48', 1), ('0x54', 1)]
- 调用 TOP: [('CharaGradeType[]>', 4), ('List<AnBase>', 4), ('WrappersManagerImpl', 2), ('ILFoxDynamicMethodWrapper', 1), ('<>c__DisplayClass41_0', 1), ('Dictionary<AnShaderVariantTypes, Dictionary<Shader, Shader>>', 1), ('<>c__DisplayClass41_1', 1), ('<>c__DisplayClass41_2', 1)]

### ApplyURACommandInfo @0x3c300a0
- 指令数~300
- 读偏移 TOP: [('0x18', 5), ('0x10', 2), ('0xe0', 1)]
- 写偏移 TOP: [('0x6c', 1)]
- 调用 TOP: [('WrappersManagerImpl', 4), ('ILFoxDynamicMethodWrapper', 2), ('Dictionary<AnShaderVariantTypes, Dictionary<Shader, Shader>>', 2), ('CharaGradeType[]>', 2), ('List<AnBase>', 2), ('<>c__DisplayClass42_0', 1), ('Func<ItemExchangeMultiResourceListItemSetupParam, bool>', 1), ('<>c__DisplayClass43_0', 1)]

### ApplyVenusCommandInfo @0x3c30338
- 指令数~300
- 读偏移 TOP: [('0x18', 4), ('0xe0', 3), ('0x10', 1), ('0x14', 1)]
- 写偏移 TOP: [('0xa0', 1), ('0x30', 1), ('0x44', 1), ('0x58', 1)]
- 调用 TOP: [('WrappersManagerImpl', 2), ('Dictionary<AnShaderVariantTypes, Dictionary<Shader, Shader>>', 2), ('ILFoxDynamicMethodWrapper', 1), ('<>c__DisplayClass43_0', 1), ('CharaGradeType[]>', 1), ('List<AnBase>', 1), ('TurnInfo', 1), ('Func<ItemExchangeMultiResourceListItemSetupParam, bool>', 1)]

## 比赛/技能/RNG 类族方法表

覆盖类：733 个


**AudioManager**（1 方法）
- 0x45cef58 PlaySystemVoiceSingleModeRaceEntry

**CollectionExtensions**（1 方法）
- 0x189c574 DestroyAndClear<DialogSingleModeRaceListItem>

**VariableRaceParameter**（5 方法）
- 0x347d2f0 get_Weather
- 0x347d2f8 set_Weather
- 0x347d300 get_GroundCondition
- 0x347d308 set_GroundCondition
- 0x347d310 .ctor

**DialogGetChallengeMatchPt**（1 方法）
- 0x41022c0 GetBonusSkillData

**DialogIdleSingleModeRaceReservePresetAutoReapplyConfirm**（12 方法）
- 0x3e31664 GetFormType
- 0x3e316c4 GetParentType
- 0x3e31724 Open
- 0x3e31860 Setup
- 0x3e31ad4 CreateDialogData
- 0x3e31c98 OpenCurrentPresetInfo
- 0x3e31da4 OnDecide
- 0x3e31e70 OnCancel
- 0x3e31f3c .ctor
- 0x3e31f44 <CreateDialogData>b__8_0
- 0x3e31f48 <CreateDialogData>b__8_1
- 0x3e31f4c <>FoxBaseProxy_CreateDialogData

**<>c__DisplayClass7_0**（2 方法）
- 0x35a924c .ctor
- 0x35a9254 <Setup>b__0

**DialogIdleSingleModeRaceReservePresetControl**（16 方法）
- 0x3e31f54 OpenPresetList
- 0x3e320e0 SetupPresetList
- 0x3e32308 OpenPresetCopy
- 0x3e324b8 SetupPresetCopy
- 0x3e32728 SetupCommon
- 0x3e329e8 UpdateDefaultPresetText
- 0x3e32ae0 UpdateDefaultDeckIndex
- 0x3e32cc4 UpdateList
- 0x3e32d40 OnClickSaveButton
- 0x3e33010 OnClickLoadButton
- 0x3e332c0 OnClickCopyButton
- 0x3e335cc OnClickSetDefaultToggle
- 0x3e33694 OpenPresetInfoDialog
- 0x3e3387c OnSaveFinish
- …+2 more

**<>c**（10 方法）
- 0x35a927c .cctor
- 0x35a92dc .ctor
- 0x35a92e4 <SetupPresetList>b__8_2
- 0x35a92e8 <SetupPresetCopy>b__9_2
- 0x35a92ec <SetupPresetCopy>b__9_5
- 0x35a92f0 <SetupCommon>b__10_1
- 0x35a93bc <OnClickSaveButton>b__13_0
- 0x35a93c0 <OnClickLoadButton>b__14_0
- 0x35a93c4 <OnClickCopyButton>b__15_0
- 0x35a93c8 <OpenPresetInfoDialog>b__17_0

**<>c__DisplayClass10_0**（3 方法）
- 0x35a93cc .ctor
- 0x35a93d4 <SetupCommon>b__0
- 0x35a94a4 <SetupCommon>b__2

**<>c__DisplayClass10_1**（2 方法）
- 0x35a949c .ctor
- 0x35a94c0 <SetupCommon>g__CompleteUpdateDefaultDeck|3

**<>c__DisplayClass13_0**（5 方法）
- 0x35a9548 .ctor
- 0x35a9550 <OnClickSaveButton>b__1
- 0x35a9558 <OnClickSaveButton>g__ExecSave|3
- 0x35a975c <OnClickSaveButton>b__2
- 0x35a9780 <OnClickSaveButton>b__4

**<>c__DisplayClass14_0**（3 方法）
- 0x35a99a0 .ctor
- 0x35a99a8 <OnClickLoadButton>b__1
- 0x35a99cc <OnClickLoadButton>g__ExecLoad|2

**<>c__DisplayClass15_0**（4 方法）
- 0x35a9a6c .ctor
- 0x35a9a74 <OnClickCopyButton>b__1
- 0x35a9a7c <OnClickCopyButton>g__ExecCopy|3
- 0x35a9bf8 <OnClickCopyButton>b__2

**<>c__DisplayClass8_0**（3 方法）
- 0x35a9c1c .ctor
- 0x35a9c24 <SetupPresetList>b__0
- 0x35a9d30 <SetupPresetList>b__1

**<>c__DisplayClass8_1**（5 方法）
- 0x35a9fcc .ctor
- 0x35a9fd4 <SetupPresetList>b__3
- 0x35aa004 <SetupPresetList>b__4
- 0x35aa0ac <SetupPresetList>b__5
- 0x35aa0dc <SetupPresetList>b__6

**<>c__DisplayClass9_0**（3 方法）
- 0x35aa110 .ctor
- 0x35aa118 <SetupPresetCopy>b__0
- 0x35aa230 <SetupPresetCopy>b__1

**<>c__DisplayClass9_1**（3 方法）
- 0x35aa42c .ctor
- 0x35aa434 <SetupPresetCopy>b__3
- 0x35aa468 <SetupPresetCopy>b__4

**DialogIdleSingleModeRaceReservePresetInfoControl**（11 方法）
- 0x3e31d1c OpenAtSimple
- 0x3e337f4 OpenAtSetting
- 0x3e339e0 Open
- 0x3e33b90 OpenAtWithRouteRace
- 0x3e33c18 Setup
- 0x3e341ec UpdateList
- 0x3e345a4 EditPresetTitle
- 0x3e34698 BuildRouteRaceData
- 0x3e34930 OnDestroy
- 0x3e34998 .ctor
- 0x3e34a28 <EditPresetTitle>b__12_0

**<>c**（8 方法）
- 0x35aa590 .cctor
- 0x35aa5f0 .ctor
- 0x35aa5f8 <Setup>b__11_0
- 0x35aa67c <Setup>b__11_6
- 0x35aa680 <UpdateList>b__13_3
- 0x35aa688 <UpdateList>b__13_4
- 0x35aa6a0 <BuildRouteRaceData>b__14_0
- 0x35aa6cc <BuildRouteRaceData>b__14_1

**<>c__DisplayClass11_0**（6 方法）
- 0x35aa744 .ctor
- 0x35aa74c <Setup>b__1
- 0x35aa7c8 <Setup>b__2
- 0x35aa928 <Setup>b__3
- 0x35aa9a0 <Setup>b__4
- 0x35aa9bc <Setup>b__5

**<>c__DisplayClass13_0**（4 方法）
- 0x35aa9d8 .ctor
- 0x35aa9e0 <UpdateList>b__0
- 0x35aaa28 <UpdateList>g__GetProgram|2
- 0x35aac74 <UpdateList>b__1

**<>c__DisplayClass13_1**（2 方法）
- 0x35aacf8 .ctor
- 0x35aad00 <UpdateList>b__5

**DialogIdleSingleModeRaceReserveReservedRaceListControl**（7 方法）
- 0x3e34b6c get_DialogTitle
- 0x3e34bd0 get_DialogCanterButtonText
- 0x3e34c34 OpenAtPreset
- 0x3e34cd4 Create
- 0x3e34e18 Setup
- 0x3e350d0 UpdateList
- 0x3e35150 .ctor

**<>c__DisplayClass9_0**（5 方法）
- 0x35aad54 .ctor
- 0x35aad5c <Setup>b__0
- 0x35aada0 <Setup>b__1
- 0x35aaf38 <Setup>b__3
- 0x35aafa0 <Setup>b__2

**DialogIdleSingleModeRaceReserveSetControl**（12 方法）
- 0x3e351b4 Open
- 0x3e3538c Setup
- 0x3e362e8 SwitchToggle
- 0x3e36364 UpdateTurn
- 0x3e364a4 UpdateReserveButton
- 0x3e36548 ExecuteReserve
- 0x3e366ac RefreshUIAll
- 0x3e36714 ExecuteCancel
- 0x3e36854 ExecuteReserveReplace
- 0x3e36a40 UpdateTurnButton
- 0x3e36c50 UpdateTitle
- 0x3e37290 .ctor

**<>c__DisplayClass4_0**（13 方法）
- 0x35aafc8 .ctor
- 0x35aafd0 <Setup>b__0
- 0x35ab024 <Setup>g__TurnSwitchProcess|9
- 0x35ab040 <Setup>b__1
- 0x35ab084 <Setup>b__2
- 0x35ab0c8 <Setup>b__3
- 0x35ab10c <Setup>b__4
- 0x35ab150 <Setup>b__5
- 0x35ab468 <Setup>b__12
- 0x35ab490 <Setup>b__11
- 0x35ab4b8 <Setup>b__6
- 0x35ab4e0 <Setup>b__7
- 0x35ab59c <Setup>b__8

**<>c__DisplayClass4_1**（2 方法）
- 0x35ab460 .ctor
- 0x35ab720 <Setup>b__10

**DialogIdleSingleModeRaceReserveSetListControl**（6 方法）
- 0x3e35d84 Setup
- 0x3e37298 get_OnItemClicked
- 0x3e372a0 set_OnItemClicked
- 0x3e37334 GetNotificationMessage
- 0x3e37428 ShowRaceDetail
- 0x3e374e8 .ctor

**<>c__DisplayClass6_0**（2 方法）
- 0x35ab7e8 .ctor
- 0x35ab7f0 <Setup>b__1

**<>c__DisplayClass6_1**（2 方法）
- 0x35ab898 .ctor
- 0x35ab8a0 <Setup>b__0

**DialogIdleSingleModeRaceReserveSetListItemViewModel**（31 方法）
- 0x3e372a8 .ctor
- 0x3e37560 get_DegreeType
- 0x3e37568 get_DisplayTurn
- 0x3e37570 get_Program
- 0x3e37578 get_GetProperGradeByGroundType
- 0x3e375e4 get_IdleContext
- 0x3e376a4 get_GetProperGradeByDistanceType
- 0x3e37710 get_IsUnnecessaryGlowFrame
- 0x3e37718 get_ProgramEntryState
- 0x3e37720 set_ProgramEntryState
- 0x3e37728 get_IsTrainingContentsInvalid
- 0x3e37788 GetScenarioArcDeBuffActive
- 0x3e377e8 get_IsHidePieceBadge
- 0x3e37848 IsShowMissionBadge
- …+17 more

**<>c__DisplayClass51_0**（2 方法）
- 0x35ab9ac .ctor
- 0x35ab9b4 <GetRouteRaceProgram>b__0

**DialogIdleSingleModeRaceReserveSetModel**（39 方法）
- 0x3e35914 .ctor
- 0x3e35980 SetParam
- 0x3e35c64 get_CurrentTurn
- 0x3e35d04 GetRaceProgramList
- 0x3e361bc get_Title
- 0x3e36220 get_CancelButtonText
- 0x3e36284 get_LoadButtonText
- 0x3e369dc get_CurrentToggleIndex
- 0x3e36cf0 EnabledReserveButton
- 0x3e36de8 get_InvalidSaveText
- 0x3e36e4c GetYearMonthText
- 0x3e36ef0 ValidPrevProgram
- 0x3e36f84 get_LeftButtonDisableText
- 0x3e36fe8 ValidNextProgram
- …+25 more

**<>c__DisplayClass64_0**（2 方法）
- 0x35ab9d8 .ctor
- 0x35ab9e0 <FindReservedTurnInternal>b__0

**RouteRaceProgramInfo**（7 方法）
- 0x35aa674 .ctor
- 0x35aba14 get_RaceProgram
- 0x35aba1c set_RaceProgram
- 0x35aba24 get_TargetTurn
- 0x35aba2c set_TargetTurn
- 0x35aba34 get_DegreeType
- 0x35aba3c set_DegreeType

**DialogIdleSingleModeRaceResult**（14 方法）
- 0x3e392ac GetFormType
- 0x3e3930c GetParentType
- 0x3e3936c RegisterDownload
- 0x3e3959c Open
- 0x3e396a0 GetDialogData
- 0x3e39734 Setup
- 0x3e39854 InitMasterData
- 0x3e39a48 SetupRaceTitle
- 0x3e39c04 SetupRaceInfo
- 0x3e39d44 SetupLoseTips
- 0x3e39e90 SetupResultRank
- 0x3e39f14 SetupRewardItem
- 0x3e3a04c IsNeedShowRaceGrade
- 0x3e3a160 .ctor

**DialogIdleSingleModeRaceSelect**（13 方法）
- 0x4b45124 get_DialogTitle
- 0x4b45188 get_DialogCanterButtonText
- 0x4b451ec get_SelectedProgramId
- 0x4b452b8 Open
- 0x4b45350 Create
- 0x4b4548c Setup
- 0x4b45a4c UpdateList
- 0x4b45acc GetRouteProgram
- 0x4b45d08 GetMasterTargetRouteRaceData
- 0x4b45eec AllReserveReset
- 0x4b46058 UpdateAll
- 0x4b460c8 ShowConsecutiveAlertDialogIfNeed
- 0x4b46158 .ctor

**<>c**（4 方法）
- 0x35aba44 .cctor
- 0x35abaa4 .ctor
- 0x35abaac <Setup>b__14_0
- 0x35abb10 <Setup>b__14_6

**<>c__DisplayClass14_0**（9 方法）
- 0x35abb8c .ctor
- 0x35abb94 <Setup>b__1
- 0x35abbd8 <Setup>b__2
- 0x35abeac <Setup>g__OnClose|7
- 0x35abf20 <Setup>b__3
- 0x35abfc4 <Setup>b__4
- 0x35ac0c4 <Setup>b__8
- 0x35ac10c <Setup>b__5
- 0x35ac1ac <Setup>b__9

**<>c__DisplayClass14_1**（2 方法）
- 0x35ac274 .ctor
- 0x35ac27c <Setup>b__10

**<>c__DisplayClass15_0**（2 方法）
- 0x35ac360 .ctor
- 0x35ac368 <GetRouteProgram>b__0

**<>c__DisplayClass16_0**（3 方法）
- 0x35ac3c4 .ctor
- 0x35ac3cc <GetMasterTargetRouteRaceData>b__0
- 0x35ac428 <GetMasterTargetRouteRaceData>b__1

**<>c__DisplayClass17_0**（2 方法）
- 0x35ac454 .ctor
- 0x35ac45c <AllReserveReset>b__0

**SingleModeAutoPlaySkillSelectorModel_BUMA**（2 方法）
- 0x362a598 get_FilteredSkillDataList
- 0x362aa38 ConvertToSkillDataArray

**<>c**（4 方法）
- 0x34021d0 <ConvertToSkillDataArray>b__13_0
- 0x3402254 <ConvertToSkillDataArray>b__13_1
- 0x34022a8 <ConvertToSkillDataArray>b__13_2
- 0x34023dc <ConvertToSkillDataArray>b__13_3

**DialogSingleModeRaceAnalyzeResult**（13 方法）
- 0x3c10750 GetFormType
- 0x3c107b0 GetParentType
- 0x3c10810 SetUp
- 0x3c108a0 SetUpCharaInfo
- 0x3c10b64 SetUpRaceInfo
- 0x3c10e34 SetUpBaseStatusResult
- 0x3c10f44 SetUpTazuna
- 0x3c1109c GetAnalyzeResultSprite
- 0x3c1122c GetTazunaMessage
- 0x3c11440 Open
- 0x3c11680 LotterySingleModeAnalyzeMessage
- 0x3c11b18 IsMatchConditionSet
- 0x3c11de0 .ctor

**<>c**（6 方法）
- 0x362c3d0 .cctor
- 0x362c430 .ctor
- 0x362c438 <IsMatchConditionSet>b__23_2
- 0x362c4cc <LotterySingleModeAnalyzeMessage>b__25_0
- 0x362c4e4 <LotterySingleModeAnalyzeMessage>b__25_1
- 0x362c504 <LotterySingleModeAnalyzeMessage>b__25_2

**<>c__DisplayClass22_0**（2 方法）
- 0x362c51c .ctor
- 0x362c524 <GetTazunaMessage>b__0

**<>c__DisplayClass23_0**（4 方法）
- 0x362c5b4 .ctor
- 0x362c5bc <IsMatchConditionSet>b__1
- 0x362c60c <IsMatchConditionSet>g__GetArcEffectedDeBuffList|0
- 0x362c83c <IsMatchConditionSet>b__3

**SetUpDesc**（1 方法）
- 0x362c8ac .ctor

**DialogSingleModeRaceConfirm**（22 方法）
- 0x3c11de8 GetFormType
- 0x3c11e48 GetParentType
- 0x3c11ea8 Setup
- 0x3c11fa0 SetupRaceInformation
- 0x3c12810 SetupRaceCondition
- 0x3c129d4 SetupRaceReward
- 0x3c12bdc SetupTab
- 0x3c12e90 IsCurrentTurn
- 0x3c12fac GetScenarioId
- 0x3c1316c IsNeedCondition
- 0x3c132ec IsNeedAnalyze
- 0x3c1334c SetupScenarioArcDeBuffList
- 0x3c13660 SetupScenarioArcAnalyze
- 0x3c13800 OnChangeToggleGroup
- …+8 more

**<>c**（5 方法）
- 0x362c938 .cctor
- 0x362c998 .ctor
- 0x362c9a0 <SetupScenarioArcDeBuffList>b__38_0
- 0x362ca34 <OpenImpl>b__44_0
- 0x362ca54 <OpenImpl>b__44_2

**<>c__DisplayClass44_0**（2 方法）
- 0x362ca74 .ctor
- 0x362ca7c <OpenImpl>b__1

**DialogSingleModeRaceConfirmCondition**（2 方法）
- 0x3c13250 Setup
- 0x3c14438 .ctor

**DialogSingleModeRaceEntry**（12 方法）
- 0x3c14440 GetFormType
- 0x3c144a0 GetParentType
- 0x3c14500 Setup
- 0x3c145ec SetupRaceInformation
- 0x3c14c58 SetupRivalInfo
- 0x3c14de8 RegisterDownload
- 0x3c15018 OpenEntry
- 0x3c15098 OpenImpl
- 0x3c153bc get_AutoPlayProxy
- 0x3c153c4 set_AutoPlayProxy
- 0x3c153cc OnDestroy
- 0x3c1545c .ctor

**<>c**（3 方法）
- 0x362caec .cctor
- 0x362cb4c .ctor
- 0x362cb54 <OpenImpl>b__19_1

**<>c__DisplayClass19_0**（2 方法）
- 0x362cbe8 .ctor
- 0x362cbf0 <OpenImpl>b__0

**DialogSingleModeRaceEntryWarning**（8 方法）
- 0x3c15464 GetFormType
- 0x3c154c4 GetParentType
- 0x3c15524 Setup
- 0x3c15784 Open
- 0x3c15a48 get_AutoPlayProxy
- 0x3c15a50 set_AutoPlayProxy
- 0x3c15a58 OnDestroy
- 0x3c15ae8 .ctor

**<>c__DisplayClass5_0**（3 方法）
- 0x362cc50 .ctor
- 0x362cc58 <Open>b__0
- 0x362cc6c <Open>b__1

**DialogSingleModeRaceHistory**（5 方法）
- 0x3c15af0 GetFormType
- 0x3c15b50 GetParentType
- 0x3c15bb0 Open
- 0x3c15dcc Setup
- 0x3c15fc0 .ctor

**DialogSingleModeRaceListItem**（62 方法）
- 0x3c15fc8 get_Program
- 0x3c15fd0 set_Program
- 0x3c15fd8 get_ProgramEntryState
- 0x3c16038 get_BaseFrame
- 0x3c16098 get_IsRecommend
- 0x3c1610c get_IsRouteRace
- 0x3c16114 set_IsRouteRace
- 0x3c16120 get_IsReservedProgram
- 0x3c16128 set_IsReservedProgram
- 0x3c16134 get_IsTrainingContentsInvalid
- 0x3c161ac get_OnLongTapped
- 0x3c161b4 set_OnLongTapped
- 0x3c161bc get_EntryButton
- 0x3c1621c Setup
- …+48 more

**<>c__DisplayClass117_0**（2 方法）
- 0x362cc80 .ctor
- 0x362cc88 <HasDisableConfirmEntryState>b__0

**<>c__DisplayClass82_0**（3 方法）
- 0x362cc98 .ctor
- 0x362cca0 <SetupRaceInfo>b__0
- 0x362ccc4 <SetupRaceInfo>b__1

**<>c__DisplayClass97_0**（3 方法）
- 0x362ccec .ctor
- 0x362ccf4 <PlayRivalAndRecommendFadeAnimation>b__0
- 0x362cd14 <PlayRivalAndRecommendFadeAnimation>b__1

**Param**（1 方法）
- 0x362cd34 .ctor

**DialogSingleModeRaceListItemProperIcon**（3 方法）
- 0x4ecc200 Setup
- 0x4ecc400 <Setup>g__SetStartSprite|5_0
- 0x4ecc478 .ctor

**DialogSingleModeRaceListItemViewModel**（30 方法）
- 0x4ecc480 get_DegreeType
- 0x4ecc488 get_DisplayTurn
- 0x4ecc490 get_Program
- 0x4ecc498 get_IsUnnecessaryGlowFrame
- 0x4ecc4a0 get_ProgramEntryState
- 0x4ecc4a8 set_ProgramEntryState
- 0x4ecc4b0 get_GetProperGradeByGroundType
- 0x4ecc4b8 get_GetProperGradeByDistanceType
- 0x4ecc4c0 .ctor
- 0x4ecc564 SetProgramEntryState
- 0x4ecc61c CalcInvalidRouteRace
- 0x4ecc788 CalcInvalidFanCount
- 0x4ecc810 CalcBeforeTerm
- 0x4ecc900 IsReserved
- …+16 more

**<>c__DisplayClass50_0**（2 方法）
- 0x362cd3c .ctor
- 0x362cd44 <HasDisableConfirmEntryState>b__0

**DialogSingleModeRaceReserveCancelConfirm**（5 方法）
- 0x4ecd7f8 GetFormType
- 0x4ecd858 GetParentType
- 0x4ecd8b8 Open
- 0x4ecda70 Setup
- 0x4ecdd28 .ctor

**<>c__DisplayClass5_0**（3 方法）
- 0x362cd54 .ctor
- 0x362cd5c <Setup>b__0
- 0x362cd9c <Setup>b__1

**<>c__DisplayClass5_1**（3 方法）
- 0x362cf48 .ctor
- 0x362cf50 <Setup>b__2
- 0x362cfd8 <Setup>b__3

**DialogSingleModeRaceReserveCancelSelectConfirmControl**（3 方法）
- 0x4ecdd30 Open
- 0x4ecdee0 Setup
- 0x4ece5f8 .ctor

**<>c__DisplayClass4_0**（8 方法）
- 0x362d020 .ctor
- 0x362d028 <Setup>b__0
- 0x362d09c <Setup>b__1
- 0x362d1c8 <Setup>b__3
- 0x362d250 <Setup>b__4
- 0x362d308 <Setup>b__5
- 0x362d31c <Setup>b__2
- 0x362d3c4 <Setup>b__6

**DialogSingleModeRaceReserveCancelSelectConfirmModel**（4 方法）
- 0x4ece280 get_Title
- 0x4ece2e4 get_LeftButtonText
- 0x4ece348 get_RightButtonText
- 0x4ece65c .ctor

**DialogSingleModeRaceReserveCancelSelectConfirmView**（13 方法）
- 0x4ece3ac Setup
- 0x4ece558 UpdateReservedNum
- 0x4ece664 get_OnLeftButtonClicked
- 0x4ece66c set_OnLeftButtonClicked
- 0x4ece674 get_OnRightButtonClicked
- 0x4ece67c set_OnRightButtonClicked
- 0x4ece684 GetFormType
- 0x4ece6e4 GetParentType
- 0x4ece744 SetRightButtonInteractable
- 0x4ece7b8 Close
- 0x4ece8c4 .ctor
- 0x4ece8cc <Setup>b__12_0
- 0x4ece8e0 <Setup>b__12_1

**<>c__DisplayClass14_0**（2 方法）
- 0x362d3d8 .ctor
- 0x362d3e0 <Close>b__0

**DialogSingleModeRaceReserveCancelSelectControl**（4 方法）
- 0x4ece8f4 Open
- 0x4ecea8c Setup
- 0x4ecf24c UpdateRightButton
- 0x4ecf448 .ctor

**<>c**（3 方法）
- 0x362d3f4 .cctor
- 0x362d454 .ctor
- 0x362d45c <Setup>b__4_5

**<>c__DisplayClass4_0**（6 方法）
- 0x362d460 .ctor
- 0x362d468 <Setup>b__0
- 0x362d56c <Setup>b__1
- 0x362d5f8 <Setup>b__2
- 0x362d790 <Setup>b__4
- 0x362d7d4 <Setup>b__3

**DialogSingleModeRaceReserveCancelSelectModel**（17 方法）
- 0x4ecee4c SetParam
- 0x4eceed4 get_Title
- 0x4ecef38 get_LeftButtonText
- 0x4ecef9c get_RightButtonText
- 0x4ecf2e4 IsEmpty
- 0x4ecf370 get_NoticeText
- 0x4ecf4a8 .ctor
- 0x4ecf520 get_DeckIndex
- 0x4ecf528 set_DeckIndex
- 0x4ecf530 get_BadgeIndexes
- 0x4ecf538 AddBadgeIndex
- 0x4ecf5e4 RemoveBadgeIndex
- 0x4ecf68c ExistsIndex
- 0x4ecf734 IndexOf
- …+3 more

**DialogSingleModeRaceReserveCancelSelectView**（13 方法）
- 0x4ecf000 Setup
- 0x4ecf1ac UpdateReservedNum
- 0x4ecf3d4 SetRightButtonInteractable
- 0x4ecfcf4 get_OnCancelClicked
- 0x4ecfcfc set_OnCancelClicked
- 0x4ecfd04 get_OnCancelAllClicked
- 0x4ecfd0c set_OnCancelAllClicked
- 0x4ecfd14 GetFormType
- 0x4ecfd74 GetParentType
- 0x4ecfdd4 Close
- 0x4ecfe40 .ctor
- 0x4ecfe48 <Setup>b__12_0
- 0x4ecfe5c <Setup>b__12_1

**DialogSingleModeRaceReserveCommon**（7 方法）
- 0x4ecfe70 ShowReserveSelectCancelDialog
- 0x4ecff94 ShowCommonDialog
- 0x4ed0144 ShowReserveCancelDialog
- 0x4ed0268 ShowReserveErrorForNotFound
- 0x4ed03c4 ShowReserveErrorForTargetRace
- 0x4ed0520 ShowReserveErrorForPrevTurn
- 0x4ed067c .ctor

**<>c__DisplayClass0_0**（2 方法）
- 0x362d7fc .ctor
- 0x362d804 <ShowReserveSelectCancelDialog>b__0

**<>c__DisplayClass1_0**（2 方法）
- 0x362d818 .ctor
- 0x362d820 <ShowReserveCancelDialog>b__0

**<>c__DisplayClass2_0**（2 方法）
- 0x362d834 .ctor
- 0x362d83c <ShowReserveErrorForNotFound>b__0

**<>c__DisplayClass3_0**（2 方法）
- 0x362d850 .ctor
- 0x362d858 <ShowReserveErrorForTargetRace>b__0

**<>c__DisplayClass4_0**（2 方法）
- 0x362d86c .ctor
- 0x362d874 <ShowReserveErrorForPrevTurn>b__0

**<>c__DisplayClass5_0**（2 方法）
- 0x362d888 .ctor
- 0x362d890 <ShowCommonDialog>b__0

**DialogSingleModeRaceReserveLoadComplete**（11 方法）
- 0x4ed0684 GetFormType
- 0x4ed06e4 GetParentType
- 0x4ed0744 Open
- 0x4ed09b0 Setup
- 0x4ed0aa8 CreateDialogData
- 0x4ed0bb8 GetDialogTitle
- 0x4ed0c28 CreateErrorReasonItem
- 0x4ed0d54 GetReasonTitle
- 0x4ed0dc8 .ctor
- 0x4ed0dd0 <CreateDialogData>b__9_0
- 0x4ed0de4 <>FoxBaseProxy_CreateDialogData

**<>c__DisplayClass8_0**（2 方法）
- 0x362d8a4 .ctor
- 0x362d8ac <Open>b__0

**DialogSingleModeRaceReservePresetAutoReapplyConfirm**（12 方法）
- 0x4ed0dec GetFormType
- 0x4ed0e4c GetParentType
- 0x4ed0eac Open
- 0x4ed0fe8 Setup
- 0x4ed125c CreateDialogData
- 0x4ed141c OpenCurrentPresetInfo
- 0x4ed1528 OnDecide
- 0x4ed1604 OnCancel
- 0x4ed16e0 .ctor
- 0x4ed16e8 <CreateDialogData>b__8_0
- 0x4ed16ec <CreateDialogData>b__8_1
- 0x4ed16f0 <>FoxBaseProxy_CreateDialogData

**<>c__DisplayClass7_0**（2 方法）
- 0x362d8c0 .ctor
- 0x362d8c8 <Setup>b__0

**DialogSingleModeRaceReservePresetControl**（16 方法）
- 0x4ed16f8 OpenPresetList
- 0x4ed1860 SetupPresetList
- 0x4ed1a58 OpenPresertCopy
- 0x4ed1be0 SetupPresetCopy
- 0x4ed1e34 SetupCommon
- 0x4ed2518 UpdateDefaultPresetText
- 0x4ed26c0 OnClickSaveButton
- 0x4ed2ac4 OnClickLoadButton
- 0x4ed2d98 OnClickCopyButton
- 0x4ed30c4 OnClickSetDefaultToggle
- 0x4ed31f0 OpenPresetInfoDialog
- 0x4ed3454 OnSaveFinish
- 0x4ed34b4 UpdateList
- 0x4ed3914 OnDestroy
- …+2 more

**<>c**（9 方法）
- 0x362d8f0 .cctor
- 0x362d950 .ctor
- 0x362d958 <SetupPresetList>b__8_2
- 0x362d95c <SetupPresetCopy>b__9_2
- 0x362d960 <SetupPresetCopy>b__9_5
- 0x362d964 <SetupCommon>b__10_1
- 0x362da30 <OnClickSaveButton>b__11_0
- 0x362da34 <OnClickLoadButton>b__12_0
- 0x362da38 <OnClickCopyButton>b__13_0

**<>c__DisplayClass10_0**（3 方法）
- 0x362da3c .ctor
- 0x362da44 <SetupCommon>b__0
- 0x362db60 <SetupCommon>b__2

**<>c__DisplayClass10_1**（2 方法）
- 0x362db58 .ctor
- 0x362db7c <SetupCommon>b__3

**<>c__DisplayClass11_0**（5 方法）
- 0x362dbf8 .ctor
- 0x362dc00 <OnClickSaveButton>b__1
- 0x362dc08 <OnClickSaveButton>g__ExecSave|3
- 0x362dd84 <OnClickSaveButton>b__2
- 0x362dda8 <OnClickSaveButton>b__4

**<>c__DisplayClass12_0**（4 方法）
- 0x362ddc4 .ctor
- 0x362ddcc <OnClickLoadButton>b__1
- 0x362ddd4 <OnClickLoadButton>g__ExecLoad|3
- 0x362df74 <OnClickLoadButton>b__2

**<>c__DisplayClass12_1**（2 方法）
- 0x362df98 .ctor
- 0x362dfa0 <OnClickLoadButton>b__4

**<>c__DisplayClass13_0**（5 方法）
- 0x362e018 .ctor
- 0x362e020 <OnClickCopyButton>b__1
- 0x362e028 <OnClickCopyButton>g__ExecCopy|3
- 0x362e1a4 <OnClickCopyButton>b__2
- 0x362e1c8 <OnClickCopyButton>b__4

**<>c__DisplayClass8_0**（3 方法）
- 0x362e1e4 .ctor
- 0x362e1ec <SetupPresetList>b__0
- 0x362e2f8 <SetupPresetList>b__1

**<>c__DisplayClass8_1**（5 方法）
- 0x362e594 .ctor
- 0x362e59c <SetupPresetList>b__3
- 0x362e5cc <SetupPresetList>b__4
- 0x362e674 <SetupPresetList>b__5
- 0x362e6a4 <SetupPresetList>b__6

**<>c__DisplayClass9_0**（3 方法）
- 0x362e6d8 .ctor
- 0x362e6e0 <SetupPresetCopy>b__0
- 0x362e7f8 <SetupPresetCopy>b__1

**<>c__DisplayClass9_1**（3 方法）
- 0x362e9f4 .ctor
- 0x362e9fc <SetupPresetCopy>b__3
- 0x362ea30 <SetupPresetCopy>b__4

**DialogSingleModeRaceReservePresetDeckNameEdit**（5 方法）
- 0x4ed3ae8 GetFormType
- 0x4ed3b48 GetParentType
- 0x4ed3ba8 Open
- 0x4ed3d1c Setup
- 0x4ed4134 .ctor

**<>c**（3 方法）
- 0x362eb58 .cctor
- 0x362ebb8 .ctor
- 0x362ebc0 <Setup>b__7_0

**<>c__DisplayClass7_0**（4 方法）
- 0x362ebe0 .ctor
- 0x362ebe8 <Setup>b__1
- 0x362edd8 <Setup>b__2
- 0x362ee68 <Setup>b__3

**<>c__DisplayClass7_1**（2 方法）
- 0x362edd0 .ctor
- 0x362ef2c <Setup>b__4

**DialogSingleModeRaceReservePresetInfoControl**（10 方法）
- 0x4ed14a0 OpenAtSimple
- 0x4ed32dc OpenAtSetting
- 0x4ed413c OpenAtInfo
- 0x4ed41c4 Open
- 0x4ed4370 Setup
- 0x4ed4d88 UpdateList
- 0x4ed5064 EditPresetTitle
- 0x4ed53d8 OnDestroy
- 0x4ed5440 .ctor
- 0x4ed54d8 <EditPresetTitle>b__10_0

**<>c**（4 方法）
- 0x362efa0 .cctor
- 0x362f000 .ctor
- 0x362f008 <Setup>b__9_5
- 0x362f00c <Setup>b__9_6

**<>c__DisplayClass11_0**（4 方法）
- 0x362f010 .ctor
- 0x362f018 <UpdateList>b__0
- 0x362f09c <UpdateList>g__Predicate|1
- 0x362f0f8 <UpdateList>g__GetProgram|2

**<>c__DisplayClass11_1**（2 方法）
- 0x362f220 .ctor
- 0x362f228 <UpdateList>b__3

**<>c__DisplayClass9_0**（6 方法）
- 0x362f27c .ctor
- 0x362f284 <Setup>b__0
- 0x362f304 <Setup>b__1
- 0x362f41c <Setup>b__2
- 0x362f5c0 <Setup>b__3
- 0x362f5dc <Setup>b__4

**DialogSingleModeRaceReservePresetInfoModel**（27 方法）
- 0x4ed47d4 Setup
- 0x4ed5154 UpdateDeck
- 0x4ed54d0 .ctor
- 0x4ed5504 get_Type
- 0x4ed550c set_Type
- 0x4ed5514 get_LeftButtonText
- 0x4ed551c set_LeftButtonText
- 0x4ed5524 get_RightButtonText
- 0x4ed552c set_RightButtonText
- 0x4ed5534 get_TitleText
- 0x4ed553c set_TitleText
- 0x4ed5544 get_IsUpdated
- 0x4ed554c set_IsUpdated
- 0x4ed5558 get_TitleCache
- …+13 more

**DialogSingleModeRaceReservePresetInfoView**（31 方法）
- 0x4ed4974 Setup
- 0x4ed51c8 SetEmptyTextActive
- 0x4ed5248 SetReservedNum
- 0x4ed52e8 SetDeckName
- 0x4ed5794 get_OnClosed
- 0x4ed579c set_OnClosed
- 0x4ed57a4 get_OnCopyClicked
- 0x4ed57ac set_OnCopyClicked
- 0x4ed57b4 get_OnSelectCancelClicked
- 0x4ed57bc set_OnSelectCancelClicked
- 0x4ed57c4 get_OnPresetEditClicked
- 0x4ed57cc set_OnPresetEditClicked
- 0x4ed57d4 get_OnEditClicked
- 0x4ed57dc set_OnEditClicked
- …+17 more

**DialogSingleModeRaceReservePresetModel**（23 方法）
- 0x4ed2164 get_PresetListHeader
- 0x4ed25d0 get_PresetCopyHeader
- 0x4ed2634 Setup
- 0x4ed359c SetupDeckData
- 0x4ed3a0c .ctor
- 0x4ed59fc get_CurrentDeckEntity
- 0x4ed5a04 set_CurrentDeckEntity
- 0x4ed5a0c get_CurrentDeckExceptPrevEntity
- 0x4ed5a14 set_CurrentDeckExceptPrevEntity
- 0x4ed5a1c get_PresetDeckEntityList
- 0x4ed5a24 set_PresetDeckEntityList
- 0x4ed5a2c get_CurrentDeckItemParam
- 0x4ed5a34 set_CurrentDeckItemParam
- 0x4ed5a3c get_PresetDeckItemParamList
- …+9 more

**<>c**（7 方法）
- 0x362f5f8 .cctor
- 0x362f658 .ctor
- 0x362f660 <SetupDeckItemParam>b__34_2
- 0x362f66c <SetupDeckItemParam>b__34_0
- 0x362f6f0 <SetupDeckItemParam>b__34_1
- 0x362f988 <SetupDeckItemParam>b__34_3
- 0x362f994 <BuildSaveRequestData>b__36_0

**<>c__DisplayClass33_0**（2 方法）
- 0x362f9c4 .ctor
- 0x362f9cc <SetupDeckData>b__0

**<>c__DisplayClass38_0**（2 方法）
- 0x362fa54 .ctor
- 0x362fa5c <BuildRequestData>b__1

**<>c__DisplayClass38_1**（2 方法）
- 0x362fa70 .ctor
- 0x362fa78 <BuildRequestData>b__2

**BuildResult**（1 方法）
- 0x362fa8c .ctor

**DialogSingleModeRaceReservePresetOverwriteConfirm**（5 方法）
- 0x4ed29b0 Open
- 0x4ed6b5c GetFormType
- 0x4ed6bbc GetParentType
- 0x4ed6c1c Setup
- 0x4ed6f18 .ctor

**<>c__DisplayClass8_0**（5 方法）
- 0x362fab0 .ctor
- 0x362fab8 <Setup>b__0
- 0x362facc <Setup>b__1
- 0x362fae0 <Setup>b__2
- 0x362fb3c <Setup>b__3

**DialogSingleModeRaceReservePresetView**（15 方法）
- 0x4ed21c8 Setup
- 0x4ed2344 SetupCurrentPreset
- 0x4ed23dc SetupPresetList
- 0x4ed3188 UpdatePresetList
- 0x4ed3364 UpdateDefaultPresetText
- 0x4ed6f20 GetFormType
- 0x4ed6f80 GetParentType
- 0x4ed6fe0 SetupPartsLayout
- 0x4ed7084 SetupLoopScrollItemBase
- 0x4ed718c SetupDefaultPresetContent
- 0x4ed72a0 CloseDialog
- 0x4ed7340 SetAutoReapplyButtonVisible
- 0x4ed74a4 .ctor
- 0x4ed74ac <Setup>b__16_0
- …+1 more

**<>c__DisplayClass18_0**（2 方法）
- 0x362fb98 .ctor
- 0x362fba0 <SetupPresetList>b__0

**DialogSingleModeRaceReserveReserveSetControl**（15 方法）
- 0x4ed7530 Open
- 0x4ed75b8 Open
- 0x4ed7744 Setup
- 0x4ed869c SwitchToggle
- 0x4ed8730 UpdateTurn
- 0x4ed8a70 UpdateReserveButton
- 0x4ed909c UpdateTurnButton
- 0x4ed929c UpdateTitle
- 0x4ed93a8 ResetCursorPosition
- 0x4ed9c78 RefreshUIAll
- 0x4ed9ce0 ExectueReserve
- 0x4ed9dc8 UpdateItemViewStatus
- 0x4ed9f6c ExecuteCancel
- 0x4eda040 ExecuteReserveReplace
- …+1 more

**<>c**（3 方法）
- 0x362fc10 .cctor
- 0x362fc70 .ctor
- 0x362fc78 <Setup>b__6_7

**<>c__DisplayClass17_0**（2 方法）
- 0x362fc7c .ctor
- 0x362fc84 <UpdateItemViewStatus>b__0

**<>c__DisplayClass6_0**（12 方法）
- 0x362fcd0 .ctor
- 0x362fcd8 <Setup>b__0
- 0x362fd24 <Setup>g__TurnSwitchProcess|10
- 0x362fd60 <Setup>b__1
- 0x362fd9c <Setup>b__2
- 0x362fdd8 <Setup>b__3
- 0x362fe14 <Setup>b__4
- 0x362fe50 <Setup>b__5
- 0x362ffc4 <Setup>b__11
- 0x3630050 <Setup>b__6
- 0x3630078 <Setup>b__8
- 0x36300a0 <Setup>b__9

**<>c__DisplayClass6_1**（2 方法）
- 0x3630368 .ctor
- 0x3630370 <Setup>b__12

**<>c__DisplayClass8_0**（2 方法）
- 0x36303a0 .ctor
- 0x36303a8 <UpdateTurn>b__0

**DialogSingleModeRaceReserveReserveSetListControl**（18 方法）
- 0x4ed7f2c Setup
- 0x4ed8be8 SwitchList
- 0x4ed8f6c UpdateList
- 0x4eda144 FindIndex
- 0x4eda1b8 SetNormalizedPositionByIndex
- 0x4eda2d8 get_ActiveList
- 0x4eda2e0 set_ActiveList
- 0x4eda2e8 get_IsEditPreset
- 0x4eda350 get_OnItemClicked
- 0x4eda358 set_OnItemClicked
- 0x4eda360 get_IsTrainingContentsInvalid
- 0x4eda3c0 CreateItemViewParam
- 0x4eda58c DoListEach
- 0x4eda688 SetNormalizedPosition
- …+4 more

**<>c**（3 方法）
- 0x36303d8 .cctor
- 0x3630438 .ctor
- 0x3630440 <SwitchList>b__19_0

**DialogSingleModeRaceReserveReserveSetModel**（42 方法）
- 0x4ed7c30 SetParam
- 0x4ed8114 get_Title
- 0x4ed8178 get_CancelButtonText
- 0x4ed81dc get_LoadButtonText
- 0x4ed8b10 get_CurrentToggleIndex
- 0x4ed8da4 get_CurrentPrograms
- 0x4ed8e20 get_CurrentTurn
- 0x4ed8ec0 FindReserveProgram
- 0x4ed9404 EnabledReserveButton
- 0x4ed951c get_InvalidSaveText
- 0x4ed95fc ValidPrevProgram
- 0x4ed9690 get_LeftButtonDisableText
- 0x4ed9790 ValidNextProgram
- 0x4ed9824 get_RightButtonDisableText
- …+28 more

**DegreeData**（9 方法）
- 0x3630470 .ctor
- 0x363049c NextTurn
- 0x3630510 ValidNextTurn
- 0x3630588 PrevTurn
- 0x36305fc ValidPrevTurn
- 0x3630674 SetTurn
- 0x36306dc ResetFirstTurn
- 0x3630748 ResetLastTurn
- 0x36307b4 HasTurn

**DialogSingleModeRaceReserveReserveSetView**（40 方法）
- 0x4ed8240 Setup
- 0x4ed8b74 SwitchToggle
- 0x4ed9328 SetEmptyTextActive
- 0x4ed9474 SetEnableReserveButton
- 0x4ed9580 SetTitleText
- 0x4ed96f4 SetLeftButtonEnable
- 0x4ed9888 SetRightButtonEnable
- 0x4ed9adc SetLeftSkipButtonEnable
- 0x4ed9bdc SetRightSkipButtonEnable
- 0x4edb348 get_OnToggleChanged
- 0x4edb350 set_OnToggleChanged
- 0x4edb358 get_OnLeftButtonClicked
- 0x4edb360 set_OnLeftButtonClicked
- 0x4edb368 get_OnRightButtonClicked
- …+26 more

**DialogSingleModeRaceReserveReservedControl**（7 方法）
- 0x4edb684 Open
- 0x4edb70c Open
- 0x4edb898 Setup
- 0x4edbbdc UpdateList
- 0x4edc114 UpdateTitleContents
- 0x4edc248 OnUpdateList
- 0x4edc2c8 .ctor

**<>c__DisplayClass8_0**（9 方法）
- 0x3630840 .ctor
- 0x3630848 <UpdateList>b__7
- 0x3630864 <UpdateList>b__8
- 0x3630880 <UpdateList>b__0
- 0x363092c <UpdateList>b__9
- 0x3630950 <UpdateList>b__1
- 0x3630a00 <UpdateList>b__10
- 0x3630a1c <UpdateList>b__2
- 0x3630a9c <UpdateList>g__GetProgram|3

**<>c__DisplayClass8_1**（4 方法）
- 0x3630bcc .ctor
- 0x3630bd4 <UpdateList>b__4
- 0x3630c8c <UpdateList>b__5
- 0x3630d88 <UpdateList>b__6

**<>c__DisplayClass8_2**（2 方法）
- 0x3630bc4 .ctor
- 0x3630e5c <UpdateList>b__11

**DialogSingleModeRaceReserveReservedModel**（12 方法）
- 0x4edb9ec SetParam
- 0x4edbab0 get_Title
- 0x4edbb14 get_CancelButtonText
- 0x4edbb78 get_EditButtonText
- 0x4edc1bc GetTitle
- 0x4edc32c .ctor
- 0x4edc334 get_DeckIndex
- 0x4edc33c set_DeckIndex
- 0x4edc344 get_TitleCache
- 0x4edc34c set_TitleCache
- 0x4edc354 get_IsUpdated
- 0x4edc35c set_IsUpdated

**DialogSingleModeRaceReserveReservedRaceListControl**（12 方法）
- 0x4edc368 get_DialogTitle
- 0x4edc3cc get_DialogCanterButtonText
- 0x4edc430 Open
- 0x4edc53c Create
- 0x4edc678 Setup
- 0x4edcb40 OpenAtPreset
- 0x4edcbdc GetRestrictTurnInfoListForSingleMode
- 0x4edd32c UpdateList
- 0x4edd4a4 GetRouteProgram
- 0x4edd688 AllReserveReset
- 0x4ede02c UpdateAll
- 0x4ede1d4 .ctor

**<>c__DisplayClass10_0**（10 方法）
- 0x3630eb0 .ctor
- 0x3630eb8 <Setup>b__0
- 0x3630efc <Setup>b__1
- 0x3631070 <Setup>b__6
- 0x36310a8 <Setup>b__2
- 0x36310d0 <Setup>b__3
- 0x3631178 <Setup>b__4
- 0x3631224 <Setup>b__7
- 0x3631278 <Setup>b__5
- 0x3631318 <Setup>b__8

**<>c__DisplayClass10_1**（2 方法）
- 0x36313e0 .ctor
- 0x36313e8 <Setup>b__9

**<>c__DisplayClass12_0**（2 方法）
- 0x36314cc .ctor
- 0x36314d4 <GetRouteProgram>b__0

**<>c__DisplayClass13_0**（2 方法）
- 0x36315b0 .ctor
- 0x36315b8 <AllReserveReset>g__OnSuccess|0

**DialogSingleModeRaceReserveReservedRaceListItemView**（15 方法）
- 0x4ede2ac get_Entity
- 0x4ede2b4 set_Entity
- 0x4ede2bc get_OnClicked
- 0x4ede2c4 set_OnClicked
- 0x4ede2cc SetupAtDisable
- 0x4ede3d4 SetSelectActive
- 0x4ede454 SetupAtReserve
- 0x4ede648 SetRootObj
- 0x4ede6b0 SetGrayoutActive
- 0x4ede7d8 SetTargetActive
- 0x4ede858 SetReserveActive
- 0x4ede8d8 SetActiveObj
- 0x4ede9c8 Awake
- 0x4edea9c .ctor
- …+1 more

**DialogSingleModeRaceReserveReservedRaceListModel**（31 方法）
- 0x4edce18 Setup
- 0x4edcf54 get_CurrentToggleIndex
- 0x4edd7b4 TryAllReserveReset
- 0x4eddda4 get_CurrentEntities
- 0x4ede0b8 SetRestrictTurnList
- 0x4ede120 UpdateDegreeEntityAll
- 0x4ede234 .ctor
- 0x4edeb04 get_DispTurn
- 0x4edeb0c set_DispTurn
- 0x4edeb14 get_DispDegree
- 0x4edeb74 set_DispDegree
- 0x4edebf0 get_Context
- 0x4edebf8 set_Context
- 0x4edec00 get_DeckIndex
- …+17 more

**<>c__DisplayClass56_0**（2 方法）
- 0x3631618 .ctor
- 0x3631620 <TryAllReserveReset>b__0

**<>c__DisplayClass59_0**（2 方法）
- 0x3631634 .ctor
- 0x363163c <SetupEntityData>b__0

**DegreeData**（3 方法）
- 0x363166c get_Entities
- 0x3631674 Add
- 0x363171c .ctor

**Entity**（3 方法）
- 0x3630ff8 get_IsTransitionable
- 0x3631794 CreateAtDisable
- 0x3631840 .ctor

**RestrictTurnInfo**（4 方法）
- 0x3631848 get_Turn
- 0x3631850 get_RestrictType
- 0x3631858 .ctor
- 0x3631890 GetNotificationText

**DialogSingleModeRaceReserveReservedRaceListView**（29 方法）
- 0x4edcfbc Setup
- 0x4edd3a4 SetPresetButtonActive
- 0x4edd424 SetReserveResetButtonActive
- 0x4edde50 UpdateList
- 0x4edf5c4 get_OnToggleChanged
- 0x4edf5cc set_OnToggleChanged
- 0x4edf5d4 get_OnCenterClicked
- 0x4edf5dc set_OnCenterClicked
- 0x4edf5e4 get_OnClosed
- 0x4edf5ec set_OnClosed
- 0x4edf5f4 get_OnItemClicked
- 0x4edf5fc set_OnItemClicked
- 0x4edf604 get_OnPresetClicked
- 0x4edf60c set_OnPresetClicked
- …+15 more

**DialogSingleModeRaceReserveReservedView**（20 方法）
- 0x4187a5c get_OnLeftClicked
- 0x4187a64 set_OnLeftClicked
- 0x4187a6c get_OnRightClicked
- 0x4187a74 set_OnRightClicked
- 0x4187a7c get_OnPresetButton
- 0x4187a84 set_OnPresetButton
- 0x4187a8c get_OnSelectCancelButton
- 0x4187a94 set_OnSelectCancelButton
- 0x4187a9c GetFormType
- 0x4187afc GetParentType
- 0x4187b5c Setup
- 0x4187da8 ShowEmptyText
- 0x4187e28 UpdateReservedNum
- 0x4187ec8 SetSelectCancelButtonEnabled
- …+6 more

**DialogSingleModeRaceReserveResetConfirm**（8 方法）
- 0x4188028 GetFormType
- 0x4188088 GetParentType
- 0x41880e8 Open
- 0x4188204 Setup
- 0x4188298 CreateDialogData
- 0x41884ac .ctor
- 0x41884b4 <CreateDialogData>b__7_1
- 0x4188524 <>FoxBaseProxy_CreateDialogData

**<>c**（3 方法）
- 0x36318fc .cctor
- 0x363195c .ctor
- 0x3631964 <CreateDialogData>b__7_0

**DialogSingleModeRaceReserveTitleCache**（2 方法）
- 0x418852c .ctor
- 0x41885b8 GetTitle

**DialogSingleModeScenarioFreeUseItemEffectList**（1 方法）
- 0x3e485ac SetupRaceParameterUp

**DialogSingleModeScenarioFreeUseItemEffectListModel**（1 方法）
- 0x3e4ac38 get_MasterSingleModeFreeShopEffectRaceParameterUpList

**<>c**（2 方法）
- 0x33d372c <get_MasterSingleModeFreeShopEffectRaceParameterUpList>b__42
- 0x33d374c <get_MasterSingleModeFreeShopEffectRaceParameterUpList>b__42

**DialogUltimateRaceDetail**（1 方法）
- 0x3a3cae8 CreateBossIconsWithRaceHorseData

**<>c**（2 方法）
- 0x3634cdc <CreateBossIconsWithRaceHorseData>b__22_0
- 0x3634d54 <CreateBossIconsWithRaceHorseData>b__22_2

**<>c__DisplayClass22_0**（1 方法）
- 0x3634db8 <CreateBossIconsWithRaceHorseData>b__1

**<>c__DisplayClass22_1**（1 方法）
- 0x3634df4 <CreateBossIconsWithRaceHorseData>b__3

**ExhibitionRaceDefine**（2 方法）
- 0x4134204 get_INVITE_ROOM_MATCH_URL_FORMAT
- 0x41343c0 Get_INVITE_ROOM_MATCH_URL_FORMAT

**HorseData**（2 方法）
- 0x4bb42e0 get_SkillDataArray
- 0x4bb59f8 IsPlaySingleModeRace

**IdleSingleModeRaceHistory**（1 方法）
- 0x56a94ac .ctor

**IdleSingleModeRaceReserveConnect**（7 方法）
- 0x56a9ec4 RequestMultiRaceReserve
- 0x56a9f94 RequestMultiRaceReserveInternal
- 0x56aa348 RequestMultiRaceReserve
- 0x56aa4b0 RequestMultiRaceReserve
- 0x56aa6a8 RequestMultiRaceReserve
- 0x56aa8d0 Setup
- 0x56aa94c .ctor

**<>c__DisplayClass7_0**（3 方法）
- 0x35d10f0 .ctor
- 0x35d10f8 <RequestMultiRaceReserveInternal>b__0
- 0x35d111c <RequestMultiRaceReserveInternal>b__1

**IdleSingleModeRaceReserveListCoreControl**（8 方法）
- 0x56aa954 get_OnItemUpdate
- 0x56aa95c set_OnItemUpdate
- 0x56aa964 Setup
- 0x56aac48 GetDialogRaceListItemViewModel
- 0x56aad60 SetAllTrainingInfoContentsInvalid
- 0x56aadd4 UpdateList
- 0x56aae60 ShowRaceDetail
- 0x56aaf10 .ctor

**<>c__DisplayClass7_0**（5 方法）
- 0x35d1258 .ctor
- 0x35d1260 <Setup>b__0
- 0x35d1298 <Setup>b__1
- 0x35d12c0 <Setup>b__2
- 0x35d12e8 <Setup>b__3

**Param**（2 方法）
- 0x35d1358 set_ListItemParam
- 0x35d140c .ctor

**JikkyoTrigger**（1 方法）
- 0x4957180 InitSingleModeRaceResultList

**SingleModeRaceResultDesc**（1 方法）
- 0x35d4ebc .ctor

**MasterCampaignData**（1 方法）
- 0x4fe0ba8 GetSingleModeRaceContinueCampaignData

**MasterCardDatabase**（5 方法）
- 0x53f0818 get_masterSkillData
- 0x53f0820 set_masterSkillData
- 0x53f4084 GetSelectQuery_SkillData
- 0x53f4124 GetSelectQueryWithIndex_SkillData_GroupId
- 0x53f41c4 GetSelectAllQuery_SkillData

**MasterDataManager**（8 方法）
- 0x33c1d40 get_masterSkillData
- 0x33c1d48 set_masterSkillData
- 0x33c2880 get_masterSingleModeRaceLive
- 0x33c2888 set_masterSingleModeRaceLive
- 0x33c2a40 get_masterSingleModeRaceGroup
- 0x33c2a48 set_masterSingleModeRaceGroup
- 0x33c2ba0 get_masterSingleModeRaceRestrictTurn
- 0x33c2ba8 set_masterSingleModeRaceRestrictTurn

**MasterSingleModeDatabase**（15 方法）
- 0x3c8bcd0 get_masterSingleModeRaceLive
- 0x3c8bcd8 set_masterSingleModeRaceLive
- 0x3c8be90 get_masterSingleModeRaceGroup
- 0x3c8be98 set_masterSingleModeRaceGroup
- 0x3c8bff0 get_masterSingleModeRaceRestrictTurn
- 0x3c8bff8 set_masterSingleModeRaceRestrictTurn
- 0x3c9173c GetSelectQuery_SingleModeRaceLive
- 0x3c917dc GetSelectAllQuery_SingleModeRaceLive
- 0x3c9450c GetSelectQuery_SingleModeRaceGroup
- 0x3c945ac GetSelectQueryWithIndex_SingleModeRaceGroup_RaceGroupId
- 0x3c9464c GetSelectQueryWithIndex_SingleModeRaceGroup_RaceProgramId
- 0x3c946ec GetSelectAllQuery_SingleModeRaceGroup
- 0x3c96dbc GetSelectQuery_SingleModeRaceRestrictTurn
- 0x3c96e5c GetSelectQueryWithIndex_SingleModeRaceRestrictTurn_CharaId
- …+1 more

**MasterSingleModeRaceGroup**（14 方法）
- 0x556cfb0 .ctor
- 0x556cfdc Get
- 0x556d110 _SelectOne
- 0x556d254 GetWithRaceGroupIdOrderByIdAsc
- 0x556d2d0 _SelectWithRaceGroupIdOrderByIdAsc
- 0x556d3a8 _CreateOrmByQueryResultWithRaceGroupIdOrderByIdAsc
- 0x556d494 GetListWithRaceGroupIdOrderByIdAsc
- 0x556d4f8 _ListSelectWithRaceGroupIdOrderByIdAsc
- 0x556d658 MaybeListWithRaceGroupIdOrderByIdAsc
- 0x556d6fc GetWithRaceProgramId
- 0x556d778 _SelectWithRaceProgramId
- 0x556d850 _CreateOrmByQueryResultWithRaceProgramId
- 0x556d93c Unload
- 0x556d990 GetListAllEntries

**SingleModeRaceGroup**（1 方法）
- 0x53abdc8 .ctor

**MasterSingleModeRaceLive**（6 方法）
- 0x556dc20 get_dictionary
- 0x556dc88 _ForcePreloadAllEntries
- 0x556df3c .ctor
- 0x556dfcc Get
- 0x556e168 _SelectOne
- 0x556e2c4 Unload

**SingleModeRaceLive**（1 方法）
- 0x53abe08 .ctor

**MasterSingleModeRaceRestrictTurn**（12 方法）
- 0x556e354 .ctor
- 0x556e424 GetKey
- 0x556e49c Get
- 0x556e504 Get
- 0x556e6bc _SelectOne
- 0x556e810 GetWithCharaIdOrderByTurnAsc
- 0x556e940 _SelectWithCharaIdOrderByTurnAsc
- 0x556ea18 _CreateOrmByQueryResultWithCharaIdOrderByTurnAsc
- 0x556eb04 GetListWithCharaIdOrderByTurnAsc
- 0x556ec0c _ListSelectWithCharaIdOrderByTurnAsc
- 0x556ee1c MaybeListWithCharaIdOrderByTurnAsc
- 0x556eec0 Unload

**SingleModeRaceRestrictTurn**（1 方法）
- 0x53abe54 .ctor

**MasterSkillData**（12 方法）
- 0x50e896c get_dictionary
- 0x50e89d4 _ForcePreloadAllEntries
- 0x50e95d4 .ctor
- 0x50e96a4 Get
- 0x50e9840 _SelectOne
- 0x50ea1a4 GetWithGroupIdOrderByIdAsc
- 0x50ea2d4 _SelectWithGroupIdOrderByIdAsc
- 0x50ea3ac _CreateOrmByQueryResultWithGroupIdOrderByIdAsc
- 0x50eacc0 GetListWithGroupIdOrderByIdAsc
- 0x50eadc8 _ListSelectWithGroupIdOrderByIdAsc
- 0x50eafd8 MaybeListWithGroupIdOrderByIdAsc
- 0x50eb07c Unload

**SkillData**（14 方法）
- 0x53b0410 .ctor
- 0x53b08c4 get_Name
- 0x53b0968 get_Remarks
- 0x53b0a0c get_Condition
- 0x53b0ab0 GetEnumTagList
- 0x53b0b18 GetTagIds
- 0x53b0d4c IsNeedSkillHintTagIdsMultiProper
- 0x53b0fac IsTagProperA
- 0x53b1148 ProcessDetail1
- 0x53b12a8 ProcessDetail2
- 0x53b141c get_IsLevelUp
- 0x53b147c IsUniqueSkill
- 0x53b14e0 IsSameGroupHigherRankSkillThan
- 0x53b1578 IsSameGroupLowerRankSkillThan

**ProcessAbility**（4 方法）
- 0x3407c34 .ctor
- 0x3407c94 Invoke
- 0x3407f88 BeginInvoke
- 0x340810c EndInvoke

**MasterSkillSet**（1 方法）
- 0x50edddc GetSkillDataList

**MiniDirectorDefines**（2 方法）
- 0x4314090 ToRaceDefineWeather
- 0x43140ec ToRaceDefineTime

**IdleSingleModeRaceHistoryFormatter**（3 方法）
- 0x56a94b4 .ctor
- 0x56a96d0 Serialize
- 0x56a9a28 Deserialize

**RaceHorseDataFormatter**（3 方法）
- 0x448f038 .ctor
- 0x449081c Serialize
- 0x4491ac8 Deserialize

**RaceHorseDataRaceResultFormatter**（3 方法）
- 0x3dce268 .ctor
- 0x3dce484 Serialize
- 0x3dce67c Deserialize

**SingleModeRaceAddRewardInfoFormatter**（3 方法）
- 0x48ee278 .ctor
- 0x48ee508 Serialize
- 0x48ee744 Deserialize

**SingleModeRaceConditionFormatter**（3 方法）
- 0x48eeb20 .ctor
- 0x48eed3c Serialize
- 0x48eef34 Deserialize

**SingleModeRaceEndRequestFormatter**（3 方法）
- 0x48ef778 .ctor
- 0x48f013c Serialize
- 0x48f0e64 Deserialize

**SingleModeRaceEndResponseFormatter**（3 方法）
- 0x48f1c38 .ctor
- 0x48f1dd8 Serialize
- 0x48f20ec Deserialize

**SingleModeRaceEndResponse_CommonResponseFormatter**（3 方法）
- 0x48f2538 .ctor
- 0x48f2b98 Serialize
- 0x48f3794 Deserialize

**SingleModeRaceEntryRequestFormatter**（3 方法）
- 0x49f39b4 .ctor
- 0x49f43f4 Serialize
- 0x49f5160 Deserialize

**SingleModeRaceEntryResponseFormatter**（3 方法）
- 0x49f5f64 .ctor
- 0x49f6104 Serialize
- 0x49f6418 Deserialize

**SingleModeRaceEntryResponse_CommonResponseFormatter**（3 方法）
- 0x49f6864 .ctor
- 0x49f6b70 Serialize
- 0x49f7130 Deserialize

**SingleModeRaceOutRequestFormatter**（3 方法）
- 0x4a03848 .ctor
- 0x4a0420c Serialize
- 0x4a04f34 Deserialize

**SingleModeRaceOutResponseFormatter**（3 方法）
- 0x4a05d08 .ctor
- 0x4a05ea8 Serialize
- 0x4a061bc Deserialize

**SingleModeRaceOutResponse_CommonResponseFormatter**（3 方法）
- 0x4a06608 .ctor
- 0x4a06898 Serialize
- 0x4a06d74 Deserialize

**SingleModeRaceRandomProgramFormatter**（3 方法）
- 0x4a08df0 .ctor
- 0x4a08f90 Serialize
- 0x4a09144 Deserialize

**SingleModeRaceStartRequestFormatter**（3 方法）
- 0x3fbf540 .ctor
- 0x3fbff80 Serialize
- 0x3fc0cec Deserialize

**SingleModeRaceStartResponseFormatter**（3 方法）
- 0x3fc1af0 .ctor
- 0x3fc1c90 Serialize
- 0x3fc1fa4 Deserialize

**SingleModeRaceStartResponse_CommonResponseFormatter**（3 方法）
- 0x3fc23f0 .ctor
- 0x3fc2590 Serialize
- 0x3fc28a4 Deserialize

**SkillDataFormatter**（3 方法）
- 0x45a6ff4 .ctor
- 0x45a7194 Serialize
- 0x45a7348 Deserialize

**PartsCharacterCardHintLvUpMain**（1 方法）
- 0x4a86938 SetSkillData

**PartsDialogSingleModeRaceEntryRivalInfo**（2 方法）
- 0x3f49400 Setup
- 0x3f49654 .ctor

**PartsDialogSingleModeRaceEntryRivalInfoBase**（1 方法）
- 0x3f4965c .ctor

**PartsDialogSingleModeRaceEntryRivalInfoModel**（5 方法）
- 0x3f495e8 get_CharaId
- 0x3f49664 .ctor
- 0x3f49690 get_SingleModeRivalRaceList
- 0x3f49704 get_SingleModeRivalRace
- 0x3f4979c get_IsRivalRace

**PartsDialogSingleModeRaceEntryRivalInfoScenarioArc**（2 方法）
- 0x3f49838 Setup
- 0x3f49bd8 .ctor

**<>c**（3 方法）
- 0x34a41c4 .cctor
- 0x34a4224 .ctor
- 0x34a422c <Setup>b__3_0

**RivalIconData**（5 方法）
- 0x34a4340 get_IconRoot
- 0x34a4348 set_IconRoot
- 0x34a4350 get_CharaIconImage
- 0x34a4358 set_CharaIconImage
- 0x34a4360 .ctor

**PartsSingleModeRaceButtonEffect**（5 方法）
- 0x416797c RegisterDownload
- 0x4167a34 Create
- 0x4167b1c .ctor
- 0x4167b24 Setup
- 0x4167fa0 SetParticleActive

**PartsSingleModeRaceConfirmReward**（2 方法）
- 0x4168088 Setup
- 0x4168da4 .ctor

**<>c**（3 方法）
- 0x364f9c0 .cctor
- 0x364fa20 .ctor
- 0x364fa28 <Setup>b__9_0

**PartsSingleModeRaceConfirmRewardArc**（3 方法）
- 0x4168e44 Setup
- 0x416987c SetupReward
- 0x4169944 .ctor

**<>c**（3 方法）
- 0x364fa50 .cctor
- 0x364fab0 .ctor
- 0x364fab8 <Setup>b__11_0

**RaceRewardData**（2 方法）
- 0x364fae0 SetRecord
- 0x364ffc0 .ctor

**<>c**（3 方法）
- 0x340a2c4 .cctor
- 0x340a324 .ctor
- 0x340a32c <SetRecord>b__3_0

**PartsSingleModeRaceConfirmRewardFree**（3 方法）
- 0x41699e4 Setup
- 0x416a420 SetupReward
- 0x416a540 .ctor

**<>c**（3 方法）
- 0x364ffc8 .cctor
- 0x3650028 .ctor
- 0x3650030 <Setup>b__14_0

**RaceRewardData**（3 方法）
- 0x3650058 SetRecord
- 0x3650830 GetWinPoint
- 0x3650bbc .ctor

**<>c**（4 方法）
- 0x340a344 .cctor
- 0x340a3a4 .ctor
- 0x340a3ac <SetRecord>b__4_0
- 0x340a3c4 <GetWinPoint>b__5_2

**<>c__DisplayClass4_0**（3 方法）
- 0x340a3dc .ctor
- 0x340a3e4 <SetRecord>b__1
- 0x340a41c <SetRecord>b__2

**<>c__DisplayClass5_0**（3 方法）
- 0x340a454 .ctor
- 0x340a45c <GetWinPoint>b__0
- 0x340a494 <GetWinPoint>b__1

**PartsSingleModeRaceContinueItem**（8 方法）
- 0x416a5e0 get_Model
- 0x416a688 Setup
- 0x416a704 SetupItemIcon
- 0x416a7f8 SetupFreeContinueBaloon
- 0x416a8f8 SetupFreeContinueNum
- 0x416aa4c SetupContinueCountText
- 0x416ac88 SetupItemNum
- 0x416b19c .ctor

**PartsSingleModeRaceContinueItemModel**（9 方法）
- 0x416a680 .ctor
- 0x416abc4 get_ContinueMasterItemData
- 0x416ae38 get_AfterContinueItemNum
- 0x416aeb0 get_IsEnableFreeContinue
- 0x416af7c get_FreeContinueNum
- 0x416b048 get_IsFreeContinueCountCampaign
- 0x416b0d0 get_AvailableFreeContinueNum
- 0x416b1a4 get_FreeContinueAfterNum
- 0x416b20c get_FreeContinueCampaignData

**PartsSingleModeRaceEntryViewApprovalInfoFrame**（3 方法）
- 0x416b2e0 Create
- 0x416b43c Setup
- 0x416b53c .ctor

**PartsSingleModeRaceEntryViewTSCRankingFrame**（7 方法）
- 0x416b544 get_Model
- 0x416b5f4 Create
- 0x416b754 Setup
- 0x416b7c8 SetupWinPoint
- 0x416b8d4 SetupTSCRank
- 0x416bc00 SetActive
- 0x416bc7c .ctor

**PartsSingleModeRaceEntryViewTSCRankingFrameModel**（3 方法）
- 0x416b5ec .ctor
- 0x416b95c get_WinPoint
- 0x416ba34 get_TscRankText

**PartsSingleModeRaceEntryViewWinPointFrame**（5 方法）
- 0x416bc84 get_Model
- 0x416bd34 Create
- 0x416be94 Setup
- 0x416c01c SetActive
- 0x416c098 .ctor

**PartsSingleModeRaceEntryViewWinPointFrameModel**（2 方法）
- 0x416bd2c .ctor
- 0x416bf44 get_WinPoint

**PartsSingleModeRaceListItemFactory**（2 方法）
- 0x416c0a0 CreateRaceListItem
- 0x416c188 .ctor

**PartsSingleModeRaceListItemRewardContent**（3 方法）
- 0x416c190 Setup
- 0x416c218 GetFanCountText
- 0x416c3b0 .ctor

**PartsSingleModeRaceListItemRewardContentArc**（2 方法）
- 0x416c3b8 Setup
- 0x416c4f0 .ctor

**PartsSingleModeRaceListItemRewardContentFree**（6 方法）
- 0x416c4f8 Setup
- 0x416c584 SetFanCount
- 0x416c61c SetWinPoint
- 0x416c858 SetCoin
- 0x416c9cc SetLayout
- 0x416cb8c .ctor

**Contents**（3 方法）
- 0x3650bc4 get_RootTransform
- 0x3650c24 get_Count
- 0x3650c84 .ctor

**PartsSingleModeRaceReservePresetItemView**（12 方法）
- 0x416cb94 Setup
- 0x416cd64 SetupRaceCount
- 0x416ce6c SetupThumbnail
- 0x416d0d8 SetupButton
- 0x416d2c8 SetupDefaultToggle
- 0x416d454 ShowPushEffect
- 0x416d524 UpdateToggleButton
- 0x416d860 SetCopyButtonEnabled
- 0x416d8d4 .ctor
- 0x416d8dc <Setup>b__15_0
- 0x416d8f0 <Setup>b__15_1
- 0x416d904 <Setup>b__15_2

**<>c__DisplayClass17_0**（2 方法）
- 0x3650c8c .ctor
- 0x3650c94 <SetupDefaultToggle>b__0

**SetupParameter**（1 方法）
- 0x3650ca8 .ctor

**PartsSingleModeRaceStablesPanelButton**（21 方法）
- 0x416d918 SetButtonEffectCoreScenarioArc
- 0x416dad8 get_Model
- 0x416db98 get_FreeModel
- 0x416dc58 SetButtonEffectCoreScenarioFree
- 0x416ddd0 SetButtonEffectRival
- 0x416e16c Setup
- 0x416e460 SetupRaceButton
- 0x416ea60 SetButtonImageSize
- 0x416ec08 PlayButtonEffectOut
- 0x416ecf4 SetButtonSize
- 0x416ed68 OnPlayIn
- 0x416edd8 OnPlayOut
- 0x416ee50 OnUpdateReserveRace
- 0x416eeb8 SetButtonEffectCore
- …+7 more

**PartsSingleModeRaceStablesPanelButtonModel**（19 方法）
- 0x44bf328 get_BalloonText
- 0x44bf38c get_BalloonSmallFontSize
- 0x44bf430 get_IsReservedRaceOpen
- 0x44bf504 get_Interactable
- 0x44bf618 get_NotificationMessage
- 0x44bf6c8 get_RaceButtonBalloonType
- 0x44bf744 get_IsOnlyRaceEntry
- 0x44bf844 get_TextImageSprite
- 0x44bf928 get_ButtonSprite
- 0x44bfa0c get_RaceBalloonType
- 0x44bfa78 get_UraRaceButtonBalloonText
- 0x44bfba8 get_TscRaceButtonBalloonText
- 0x44bfd04 .ctor
- 0x44bfd0c RaceButtonBalloonText
- …+5 more

**PartsSingleModeRaceStablesPanelOptions**（12 方法）
- 0x1a6cc7c GetOptionComponent<object>
- 0x44bff18 SetupRacePieceBadge
- 0x44c0830 SetupRacePieceBadgePosition
- 0x44c09b0 SetBadgePositionAdjust
- 0x44c0aac SetupRaceMissionBadge
- 0x44c124c OnPlayIn
- 0x44c14d8 OnPlayOut
- 0x44c15a4 CrossFadeRacePieceMissionBadge
- 0x44c1774 PlayRacePieceBadgeAnimation
- 0x44c1840 OnDestroy
- 0x44c18e8 .ctor
- 0x44c18f0 <OnPlayIn>b__12_1

**<>c**（5 方法）
- 0x3650cb0 .cctor
- 0x3650d10 .ctor
- 0x3650d18 <SetupRacePieceBadge>b__8_1
- 0x3650d24 <SetupRaceMissionBadge>b__10_1
- 0x3650d30 <OnPlayIn>b__12_0

**<>c__DisplayClass10_0**（2 方法）
- 0x3650d50 .ctor
- 0x3650d58 <SetupRaceMissionBadge>b__0

**<>c__DisplayClass8_0**（2 方法）
- 0x3650d6c .ctor
- 0x3650d74 <SetupRacePieceBadge>b__0

**PartsSingleModeScenarioFreeShopUseItemConfirmRaceParameterUp**（5 方法）
- 0x3e774a0 Create
- 0x3e7761c Setup
- 0x3e77690 SetupCurrentEffectValue
- 0x3e777fc SetupPreviewEffectValue
- 0x3e77ed8 .ctor

**PartsSingleModeScenarioFreeShopUseItemConfirmRaceParameterUpModel**（6 方法）
- 0x3e77934 get_RaceParameterUpEffectName
- 0x3e779f4 get_CurrentEffectValue
- 0x3e77d68 get_EffectValue
- 0x3e77ee0 get_SingleModeFreeShopEffectList
- 0x3e77f40 .ctor
- 0x3e77f84 <get_CurrentEffectValue>b__6_1

**<>c**（5 方法）
- 0x36f32f0 .cctor
- 0x36f3350 .ctor
- 0x36f3358 <get_CurrentEffectValue>b__6_0
- 0x36f3378 <get_CurrentEffectValue>b__6_2
- 0x36f3390 <get_EffectValue>b__10_0

**PartsSingleModeScenarioFreeShopUseItemConfirmSkillHintModel**（1 方法）
- 0x3e78524 get_MasterSkillData

**RaceDefine**（1 方法）
- 0x4879910 .cctor

**GroundModifierParam**（1 方法）
- 0x3c1c610 .ctor

**RaceHorseData**（1 方法）
- 0x448f030 .ctor

**RaceHorseDataRaceResult**（1 方法）
- 0x3dce260 .ctor

**RaceInitializer**（1 方法）
- 0x3dd8aa8 SetupRaceHorseData

**LoadRaceInfo**（2 方法）
- 0x3c2a684 get_SortedRaceHorseDataArray
- 0x3c2a68c set_SortedRaceHorseDataArray

**RaceManager**（1 方法）
- 0x3b3d1f0 _InitRaceDefine

**RaceGlobalParam**（1 方法）
- 0x38f90b0 .ctor

**RaceResultList**（2 方法）
- 0x337e900 CreateSingleModeRaceLog
- 0x339181c SingleModeRaceEndRequest

**<SingleModeRaceEndRequest>d__307**（6 方法）
- 0x344b778 .ctor
- 0x344b7a4 System.IDisposable.Dispose
- 0x344b7a8 MoveNext
- 0x344b83c System.Collections.Generic.IEnumerator<System.Object>.get_Cu
- 0x344b844 System.Collections.IEnumerator.Reset
- 0x344b884 System.Collections.IEnumerator.get_Current

**RaceSceneController**（1 方法）
- 0x3bbb150 GetMasterSingleModeRaceLive

**<>c__DisplayClass14_0**（2 方法）
- 0x3451ce8 <GetMasterSingleModeRaceLive>b__0
- 0x3451d24 <GetMasterSingleModeRaceLive>b__1

**RaceSerializedHorseParam**（2 方法）
- 0x3bbf3d4 ToRaceHorseData
- 0x3bbfb44 FromRaceHorseData

**<>c**（6 方法）
- 0x34524e0 <ToRaceHorseData>b__38_0
- 0x34524fc <ToRaceHorseData>b__38_1
- 0x3452518 <ToRaceHorseData>b__38_2
- 0x3452534 <FromRaceHorseData>b__39_0
- 0x3452540 <FromRaceHorseData>b__39_1
- 0x345254c <FromRaceHorseData>b__39_2

**RaceSerializedSkillParam**（2 方法）
- 0x3bc0328 ToSkillData
- 0x3bc03d8 FromSkillData

**RaceUtil**（2 方法）
- 0x38db340 SortRaceHorseDataAsc
- 0x38ddd34 SkillId2SkillData

**<>c**（2 方法）
- 0x3456190 <SortRaceHorseDataAsc>b__3_0
- 0x3456268 <SkillId2SkillData>b__30_0

**RequestBase<SingleModeRaceOutResponse>**（1 方法）
- 0x1f53720 Send

**RequestBase<SingleModeRaceStartResponse>**（1 方法）
- 0x1f539ac .ctor

**ResourcePath**（1 方法）
- 0x3bab034 GetSingleModeRaceTitleTweenPath

**SingleModeArcAPI**（1 方法）
- 0x46eaaec IsSingleModeRaceEndRequest

**SingleModeAutoPlaySkillSelectorModelBase**（1 方法）
- 0x49bc1b8 get_FilteredSkillDataList

**SingleModeFreeAPI**（1 方法）
- 0x56cc120 IsSingleModeRaceEndRequest

**SingleModeLiveAPI**（1 方法）
- 0x57a0228 IsSingleModeRaceEndRequest

**SingleModeMainViewController**（1 方法）
- 0x37bc068 OpenDialogSingleModeRaceEntryWarning

**<>c__DisplayClass116_0**（2 方法）
- 0x3530d5c <OpenDialogSingleModeRaceEntryWarning>b__0
- 0x3530e14 <OpenDialogSingleModeRaceEntryWarning>b__1

**SingleModePaddockViewController**（1 方法）
- 0x48e9188 SingleModeRaceStartCommunication

**<>c__DisplayClass21_0**（2 方法）
- 0x353ec00 <SingleModeRaceStartCommunication>b__0
- 0x353ec0c <SingleModeRaceStartCommunication>b__1

**<SingleModeRaceStartCommunication>d__21**（6 方法）
- 0x353f8b0 .ctor
- 0x353f8dc System.IDisposable.Dispose
- 0x353f8e0 MoveNext
- 0x353fb00 System.Collections.Generic.IEnumerator<System.Object>.get_Cu
- 0x353fb08 System.Collections.IEnumerator.Reset
- 0x353fb48 System.Collections.IEnumerator.get_Current

**SingleModeRaceAddRewardInfo**（1 方法）
- 0x48ee270 .ctor

**SingleModeRaceCondition**（1 方法）
- 0x48eeb18 .ctor

**SingleModeRaceConfirmRewardBase**（2 方法）
- 0x48ef2c0 TryAddItemIcon
- 0x48ef660 .ctor

**<>c__DisplayClass3_0**（3 方法）
- 0x353fb60 .ctor
- 0x353fb68 <TryAddItemIcon>b__0
- 0x353fba4 <TryAddItemIcon>b__1

**SingleModeRaceEndRequest**（2 方法）
- 0x48ef668 CreateTask
- 0x48ef72c .ctor

**SingleModeRaceEndResponse**（1 方法）
- 0x48f1c30 .ctor

**CommonResponse**（1 方法）
- 0x353fc3c .ctor

**SingleModeRaceEndTask**（8 方法）
- 0x49f2c6c get_CacheTime
- 0x49f2ccc get_IsCompressed
- 0x49f2d2c .ctor
- 0x49f2dd4 init
- 0x49f31e8 SetHeader
- 0x49f329c Send
- 0x49f35ac Deserialize
- 0x49f3748 OnError

**SingleModeRaceEntryRequest**（2 方法）
- 0x49f3800 CreateTask
- 0x49f3968 .ctor

**SingleModeRaceEntryResponse**（1 方法）
- 0x49f5f5c .ctor

**CommonResponse**（1 方法）
- 0x353fc44 .ctor

**SingleModeRaceEntryTask**（8 方法）
- 0x49f38c0 .ctor
- 0x49f77ec get_CacheTime
- 0x49f784c get_IsCompressed
- 0x49f78ac init
- 0x49f7cc0 SetHeader
- 0x49f7d74 Send
- 0x49f8084 Deserialize
- 0x49f8220 OnError

**SingleModeRaceEntryView**（52 方法）
- 0x49f82d8 get_PlayerInfoFrame
- 0x49f8338 get_FanCountRootObj
- 0x49f8398 get_FanCountNumText
- 0x49f83f8 get_CharacterDetailButton
- 0x49f8400 set_CharacterDetailButton
- 0x49f8408 get_RaceEnvironmentConditions
- 0x49f8410 set_RaceEnvironmentConditions
- 0x49f8418 get_ReservedRaceRoot
- 0x49f8420 set_ReservedRaceRoot
- 0x49f8428 get_ReservedRaceYearMonth
- 0x49f8430 set_ReservedRaceYearMonth
- 0x49f8438 get_ReservedRaceName
- 0x49f8440 set_ReservedRaceName
- 0x49f8448 get_ReservedRaceGrade
- …+38 more

**SingleModeRaceEntryViewController**（113 方法）
- 0x49f8580 get_SingleModeRaceEntryViewModel
- 0x49f86b4 get_PartsRivalEntry
- 0x49f8714 GetBgPath
- 0x49f87bc RegisterDownload
- 0x49f8cac RegisterDownloadVerticalBgRaceGoalImage
- 0x49f9340 RegisterDownloadScenarioFree
- 0x49f9514 ResgiterDownloadScenarioArc
- 0x49f9610 RegisterDownloadForRival
- 0x49f97ac GetDynamicBgmId
- 0x49f9878 GetDynamicBgmCueInfo
- 0x49f9940 InitializeView
- 0x49f99e8 SetupPlayerInfo
- 0x49f9cd8 SetupPlayerInfoApprovalInfo
- 0x49f9e90 SetupPlayerInfoWinPoint
- …+99 more

**<>c**（10 方法）
- 0x353fc4c .cctor
- 0x353fcac .ctor
- 0x353fcb4 <SetupProgramList>b__59_3
- 0x353fcfc <SetupProgramList>b__59_4
- 0x353fd28 <SetupDefaultSelectProgramList>b__60_0
- 0x353fd48 <SetupEffectIconVenus>b__81_1
- 0x353fd74 <GetProgramList>b__93_0
- 0x353fd94 <CalcSingleModeCharaProgram>b__95_0
- 0x353fdb4 <CalcSingleModeCharaProgram>b__98_0
- 0x353fdd4 <GetMostEntryGroundType>b__104_0

**<>c__DisplayClass107_0**（2 方法）
- 0x353fdf8 .ctor
- 0x353fe00 <OnClickRaceItemEntry>b__0

**<>c__DisplayClass108_0**（2 方法）
- 0x353fe90 .ctor
- 0x353fe98 <EntryRaceAsync>b__0

**<>c__DisplayClass35_0**（2 方法）
- 0x353fea4 .ctor
- 0x353feac <InitializeView>b__0

**<>c__DisplayClass36_0**（2 方法）
- 0x353feec .ctor
- 0x353fef4 <SetupPlayerInfo>b__0

**<>c__DisplayClass43_0**（3 方法）
- 0x353ff04 .ctor
- 0x353ff0c <BeginViewDialogTutorialGuide>b__0
- 0x353ff14 <BeginViewDialogTutorialGuide>b__1

**<>c__DisplayClass44_0**（3 方法）
- 0x353ff1c .ctor
- 0x353ff24 <BeginViewDialogTutorialGuideScenarioFree>b__0
- 0x353ff2c <BeginViewDialogTutorialGuideScenarioFree>b__1

**<>c__DisplayClass59_0**（4 方法）
- 0x353ff34 .ctor
- 0x353ff3c <SetupProgramList>b__0
- 0x353ff78 <SetupProgramList>b__1
- 0x35400e8 <SetupProgramList>b__2

**<>c__DisplayClass61_0**（3 方法）
- 0x3540118 .ctor
- 0x3540120 <SetCursorRouteTargetProgram>b__0
- 0x3540144 <SetCursorRouteTargetProgram>b__1

**<>c__DisplayClass62_0**（2 方法）
- 0x3540168 .ctor
- 0x3540170 <SetCursorSelectedProgram>b__0

**<>c__DisplayClass65_0**（2 方法）
- 0x34ca514 .ctor
- 0x34ca51c <OnClickRaceListItem>b__0

**<>c__DisplayClass81_0**（2 方法）
- 0x34ca540 .ctor
- 0x34ca548 <SetupEffectIconVenus>b__0

**<>c__DisplayClass85_0**（5 方法）
- 0x34ca580 .ctor
- 0x34ca588 <ReserveRaceUsingMultiReserve>b__0
- 0x34ca65c <ReserveRaceUsingMultiReserve>g__OnSuccess|1
- 0x34ca740 <ReserveRaceUsingMultiReserve>b__2
- 0x34ca75c <ReserveRaceUsingMultiReserve>b__3

**<>c__DisplayClass88_0**（2 方法）
- 0x34ca778 .ctor
- 0x34ca780 <CancelRaceUsingMultiReserve>b__0

**<>c__DisplayClass89_0**（2 方法）
- 0x34ca78c .ctor
- 0x34ca794 <UpdateReserveInfo>b__0

**<>c__DisplayClass90_0**（2 方法）
- 0x34ca7a8 .ctor
- 0x34ca7b0 <OnClickRaceInfoButton>b__0

**<>c__DisplayClass90_1**（2 方法）
- 0x34ca8a4 .ctor
- 0x34ca8ac <OnClickRaceInfoButton>b__1

**<>c__DisplayClass95_0**（3 方法）
- 0x34ca8f4 .ctor
- 0x34ca8fc <CalcSingleModeCharaProgram>b__1
- 0x34ca920 <CalcSingleModeCharaProgram>b__2

**<>c__DisplayClass96_0**（2 方法）
- 0x34ca93c .ctor
- 0x34ca944 <IsRemoveSingleModeProgram>b__0

**<>c__DisplayClass98_0**（3 方法）
- 0x34ca958 .ctor
- 0x34ca960 <CalcSingleModeCharaProgram>b__1
- 0x34ca984 <CalcSingleModeCharaProgram>b__2

**<>c__DisplayClass99_0**（2 方法）
- 0x34ca998 .ctor
- 0x34ca9a0 <IsRemoveSingleModeProgram>b__0

**<BeginViewDialogTutorialGuide>d__43**（6 方法）
- 0x34ca9ac .ctor
- 0x34ca9d8 System.IDisposable.Dispose
- 0x34ca9dc MoveNext
- 0x34cac04 System.Collections.Generic.IEnumerator<System.Object>.get_Cu
- 0x34cac0c System.Collections.IEnumerator.Reset
- 0x34cac4c System.Collections.IEnumerator.get_Current

**<BeginViewDialogTutorialGuideScenarioFree>d__44**（6 方法）
- 0x34cac54 .ctor
- 0x34cac80 System.IDisposable.Dispose
- 0x34cac84 MoveNext
- 0x34cae98 System.Collections.Generic.IEnumerator<System.Object>.get_Cu
- 0x34caea0 System.Collections.IEnumerator.Reset
- 0x34caee0 System.Collections.IEnumerator.get_Current

**<DelayedTweenScrollBar>d__64**（6 方法）
- 0x34caee8 .ctor
- 0x34caf14 System.IDisposable.Dispose
- 0x34caf18 MoveNext
- 0x34cb020 System.Collections.Generic.IEnumerator<System.Object>.get_Cu
- 0x34cb028 System.Collections.IEnumerator.Reset
- 0x34cb068 System.Collections.IEnumerator.get_Current

**<EntryRaceAsync>d__108**（6 方法）
- 0x34cb070 .ctor
- 0x34cb09c System.IDisposable.Dispose
- 0x34cb0a0 MoveNext
- 0x34cb788 System.Collections.Generic.IEnumerator<System.Object>.get_Cu
- 0x34cb790 System.Collections.IEnumerator.Reset
- 0x34cb7d0 System.Collections.IEnumerator.get_Current

**<InitializeView>d__35**（6 方法）
- 0x34cb7d8 .ctor
- 0x34cb804 System.IDisposable.Dispose
- 0x34cb808 MoveNext
- 0x34cc168 System.Collections.Generic.IEnumerator<System.Object>.get_Cu
- 0x34cc170 System.Collections.IEnumerator.Reset
- 0x34cc1b0 System.Collections.IEnumerator.get_Current

**<PlayInView>d__41**（6 方法）
- 0x34cc1b8 .ctor
- 0x34cc1e4 System.IDisposable.Dispose
- 0x34cc1e8 MoveNext
- 0x34cc494 System.Collections.Generic.IEnumerator<System.Object>.get_Cu
- 0x34cc49c System.Collections.IEnumerator.Reset
- 0x34cc4dc System.Collections.IEnumerator.get_Current

**SingleModeRaceEntryViewControllerProxy**（7 方法）
- 0x34cc13c .ctor
- 0x34cc4e4 Dispose
- 0x34cc544 StopWaitSelectBtn
- 0x34cc620 WaitSelectBtn
- 0x34cc794 SelectRaceProgram
- 0x34cc948 GetRaceEntryButton
- 0x34cca80 OnClickRaceEntry

**<>c__DisplayClass8_0**（2 方法）
- 0x341c884 .ctor
- 0x341c88c <GetRaceEntryButton>b__0

**SingleModeRaceEntryViewModel**（17 方法）
- 0x49f8624 .ctor
- 0x49f9be8 get_IsEnableApprovalInfo
- 0x49f9db4 get_IsRouteRaceWinPoint
- 0x49f9f74 get_IsRouteRaceTsc
- 0x49fb468 GetRaceListItem
- 0x49fcb64 GetYearMonthText
- 0x49fd948 get_IsRouteRaceTargetTurn
- 0x49ffe10 GetDegreeType
- 0x49ffe90 TryGetReservedProgramId
- 0x4a02dcc IsNextRouteRaceProgram
- 0x4a02f34 TryGetNextRouteRaceTurn
- 0x4a03088 IsRequiredTargetRace
- 0x4a03110 EqualRouteRaceTurn
- 0x4a031a0 GetMasterTargetRouteRaceData
- …+3 more

**<>c__DisplayClass7_0**（3 方法）
- 0x34ccb5c .ctor
- 0x34ccb64 <GetMasterTargetRouteRaceData>b__0
- 0x34ccbc0 <GetMasterTargetRouteRaceData>b__1

**<>c__DisplayClass8_0**（2 方法）
- 0x34ccbe4 .ctor
- 0x34ccbec <GetRaceListItem>b__0

**SingleModeRaceOutRequest**（2 方法）
- 0x4a03694 CreateTask
- 0x4a037fc .ctor

**SingleModeRaceOutResponse**（1 方法）
- 0x4a05d00 .ctor

**CommonResponse**（1 方法）
- 0x34ccc10 .ctor

**SingleModeRaceOutTask**（8 方法）
- 0x4a03754 .ctor
- 0x4a07358 get_CacheTime
- 0x4a073b8 get_IsCompressed
- 0x4a07418 init
- 0x4a0782c SetHeader
- 0x4a078e0 Send
- 0x4a07bf0 Deserialize
- 0x4a07d8c OnError

**SingleModeRaceProgramCollectionFilterExtensions**（7 方法）
- 0x4a07e44 FilterByMonthAndHalf
- 0x4a07f70 FilterByPermission
- 0x4a0809c FilterByGrade
- 0x4a081c8 FilterByLotteryProgram
- 0x4a082f4 FilterByPeriod
- 0x4a08420 FilterByArea
- 0x4a08550 FilterByRaceGrades

**<>c__DisplayClass0_0**（2 方法）
- 0x34ccc18 .ctor
- 0x34ccc20 <FilterByMonthAndHalf>b__0

**<>c__DisplayClass1_0**（2 方法）
- 0x34cccbc .ctor
- 0x34cccc4 <FilterByPermission>b__0

**<>c__DisplayClass2_0**（2 方法）
- 0x34ccce4 .ctor
- 0x34cccec <FilterByGrade>b__0

**<>c__DisplayClass3_0**（2 方法）
- 0x34cccf8 .ctor
- 0x34ccd00 <FilterByLotteryProgram>b__0

**<>c__DisplayClass4_0**（2 方法）
- 0x34ccd88 .ctor
- 0x34ccd90 <FilterByPeriod>b__0

**<>c__DisplayClass5_0**（2 方法）
- 0x34cceac .ctor
- 0x34cceb4 <FilterByArea>b__0

**<>c__DisplayClass6_0**（2 方法）
- 0x34ccfd0 .ctor
- 0x34ccfd8 <FilterByRaceGrades>b__0

**SingleModeRaceProgramFilter**（8 方法）
- 0x4a0867c .ctor
- 0x4a086f4 .ctor
- 0x4a08770 Get
- 0x4a0897c FilterPermission
- 0x4a08aa0 FilterGrade
- 0x4a08bec FilterEnableYearMonth
- 0x4a08cb8 FilterEnableYearMonth
- 0x4a08de4 <Get>b__6_0

**SingleModeRaceRandomProgram**（1 方法）
- 0x4a08de8 .ctor

**BuildResult**（2 方法）
- 0x4b6b5cc .ctor
- 0x4b6b5f8 get_HasAnyError

**Context**（40 方法）
- 0x45f5970 get_EntryViewModel
- 0x45f5978 set_EntryViewModel
- 0x45f5980 get_ReserveRepository
- 0x45f5988 get_TurnRepository
- 0x45f5990 get_DefaultUraTurnRepository
- 0x45f5998 get_RequestBuilder
- 0x45f59a0 get_Connect
- 0x45f59a8 get_AutoReapply
- 0x45f59b0 get_CurrentDeckNameId
- 0x45f5a08 get_Character
- 0x45f5ad0 get_Temp
- 0x45f5ad8 set_Temp
- 0x45f5ae0 .ctor
- 0x45f5cec Setup
- …+26 more

**<>c**（8 方法）
- 0x3b18f24 .cctor
- 0x3b18f84 .ctor
- 0x3b18f8c <.ctor>b__30_0
- 0x3b18f94 <GetDeplicatePrograms>b__41_0
- 0x3b18fb4 <GetDeplicatePrograms>b__41_2
- 0x3b18fcc <GetDeplicatePrograms>b__41_3
- 0x3b19024 <GetDeplicatePrograms>b__41_4
- 0x3b1902c <BuildLoadRequestData>b__54_0

**<>c__DisplayClass38_0**（2 方法）
- 0x3b19044 .ctor
- 0x3b1904c <HasReserved>b__0

**<>c__DisplayClass40_0**（3 方法）
- 0x3b19088 .ctor
- 0x3b19090 <GetDeplicateProgramFromPriorityOrder>b__0
- 0x3b190d8 <GetDeplicateProgramFromPriorityOrder>g__GetMasterTargetRout

**<>c__DisplayClass40_1**（3 方法）
- 0x3b19264 .ctor
- 0x3b1926c <GetDeplicateProgramFromPriorityOrder>b__2
- 0x3b192c8 <GetDeplicateProgramFromPriorityOrder>b__3

**<>c__DisplayClass41_0**（2 方法）
- 0x3b192ec .ctor
- 0x3b192f4 <GetDeplicatePrograms>b__1

**<>c__DisplayClass42_0**（2 方法）
- 0x3b19328 .ctor
- 0x3b19330 <TryGetReservedProgramId>b__0

**<>c__DisplayClass46_0**（2 方法）
- 0x3b19384 .ctor
- 0x3b1938c <ExecuteCancelRequest>b__0

**<>c__DisplayClass54_0**（7 方法）
- 0x3b193a0 .ctor
- 0x3b193a8 <BuildLoadRequestData>b__1
- 0x3b193dc <BuildLoadRequestData>b__2
- 0x3b1951c <BuildLoadRequestData>b__3
- 0x3b19550 <BuildLoadRequestData>b__4
- 0x3b1956c <BuildLoadRequestData>b__5
- 0x3b19594 <BuildLoadRequestData>b__6

**<>c__DisplayClass54_1**（2 方法）
- 0x3b19514 .ctor
- 0x3b196a0 <BuildLoadRequestData>b__7

**<>c__DisplayClass54_2**（2 方法）
- 0x3b19698 .ctor
- 0x3b196f0 <BuildLoadRequestData>b__8

**<>c__DisplayClass55_0**（2 方法）
- 0x3b19820 .ctor
- 0x3b19828 <BuildRequestData>b__1

**<>c__DisplayClass55_1**（2 方法）
- 0x3b1983c .ctor
- 0x3b19844 <BuildRequestData>b__2

**SingleModeRaceReserveAutoReapply**（4 方法）
- 0x4a09478 Update
- 0x4a095ac get_NeedConfirmAutoReapply
- 0x4a0965c get_AutoReapplyDeckIndex
- 0x4a09730 .ctor

**SingleModeRaceReserveAutoReapplyControl**（5 方法）
- 0x4a09738 .ctor
- 0x4a09764 ExecuteAutoReapplyDeckChange
- 0x4a09a28 ConfirmAutoReapply
- 0x4a09c00 ExecuteMultiRaceReserve
- 0x4a09ddc ExecuteAutoReapplyCancel

**<>c__DisplayClass3_0**（3 方法）
- 0x34cd0d4 .ctor
- 0x34cd0dc <ConfirmAutoReapply>b__0
- 0x34cd1c8 <ConfirmAutoReapply>b__1

**<>c__DisplayClass3_1**（2 方法）
- 0x34cd1c0 .ctor
- 0x34cd298 <ConfirmAutoReapply>b__2

**<>c__DisplayClass3_2**（2 方法）
- 0x34cd290 .ctor
- 0x34cd2ec <ConfirmAutoReapply>b__3

**<>c__DisplayClass4_0**（2 方法）
- 0x34cd340 .ctor
- 0x34cd348 <ExecuteMultiRaceReserve>b__0

**SingleModeRaceReserveConnectExtentions**（3 方法）
- 0x3fb42f0 ExecuteCancelRequest
- 0x3fb4958 ExecuteCancelRequestYield
- 0x3fb4a24 ExecuteReplaceRequest

**<>c__DisplayClass0_0**（2 方法）
- 0x34cd47c .ctor
- 0x34cd484 <ExecuteCancelRequest>b__0

**<>c__DisplayClass1_0**（3 方法）
- 0x34cd498 .ctor
- 0x34cd4a0 <ExecuteCancelRequestYield>b__0
- 0x34cd4ac <ExecuteCancelRequestYield>b__1

**<>c__DisplayClass2_0**（2 方法）
- 0x34cd4b4 .ctor
- 0x34cd4bc <ExecuteReplaceRequest>b__0

**<ExecuteCancelRequestYield>d__1**（6 方法）
- 0x34cd4d0 .ctor
- 0x34cd4fc System.IDisposable.Dispose
- 0x34cd500 MoveNext
- 0x34cd694 System.Collections.Generic.IEnumerator<System.Object>.get_Cu
- 0x34cd69c System.Collections.IEnumerator.Reset
- 0x34cd6dc System.Collections.IEnumerator.get_Current

**TempData**（1 方法）
- 0x4835044 .ctor

**SingleModeRaceReserveConnect**（6 方法）
- 0x4a098f0 RequestMultiRaceReserve
- 0x4a0a020 RequestMultiRaceReserve
- 0x4a0a0f0 RequestMultiRaceReserveInternal
- 0x4a0a430 RequestMultiRaceReserve
- 0x4a0a524 RequestMultiRaceReserve
- 0x4a0a62c .ctor

**<>c__DisplayClass4_0**（2 方法）
- 0x34cd368 .ctor
- 0x34cd370 <RequestMultiRaceReserveInternal>b__0

**SingleModeRaceReserveDeckEntity**（22 方法）
- 0x3fb4cec get_DeckInfo
- 0x3fb4cf4 get_DeckIndex
- 0x3fb4cfc set_DeckIndex
- 0x3fb4d04 get_DeckName
- 0x3fb4d0c set_DeckName
- 0x3fb4d14 get_ReservedRaceCount
- 0x3fb4d1c set_ReservedRaceCount
- 0x3fb4d24 .ctor
- 0x3fb4d4c .ctor
- 0x3fb5218 .ctor
- 0x3fb5224 HasReserveData
- 0x3fb52c4 TryGetReserveData
- 0x3fb547c TryGetReserveDataByTurn
- 0x3fb5624 IsEmpty
- …+8 more

**<>c**（13 方法）
- 0x34cd6e4 .cctor
- 0x34cd744 .ctor
- 0x34cd74c <.ctor>b__21_1
- 0x34cd758 <.ctor>b__21_2
- 0x34cd800 <.ctor>b__21_6
- 0x34cd818 <FindNextOrPrevTurn>b__27_4
- 0x34cd858 <FindNextOrPrevTurn>b__27_5
- 0x34cd898 <GetAllValues>b__31_0
- 0x34cd8d8 <BuildDisplayDataIfNeeded>b__33_0
- 0x34cd8e0 <BuildDisplayDataIfNeeded>b__33_2
- 0x34cd930 <BuildDisplayDataIfNeeded>b__33_3
- 0x34cd980 <BuildDisplayDataIfNeeded>b__33_4
- 0x34cd9d0 <BuildDisplayDataIfNeeded>b__33_5

**<>c__DisplayClass21_0**（2 方法）
- 0x34cd9dc .ctor
- 0x34cd9e4 <.ctor>b__0

**<>c__DisplayClass21_1**（2 方法）
- 0x34cda54 .ctor
- 0x34cda5c <.ctor>b__3

**<>c__DisplayClass21_2**（2 方法）
- 0x34cdc50 .ctor
- 0x34cdc58 <.ctor>b__5

**<>c__DisplayClass23_0**（3 方法）
- 0x34cddc0 .ctor
- 0x34cddc8 <TryGetReserveData>b__0
- 0x34cde10 <TryGetReserveData>g__GetActiveProgramId|1

**<>c__DisplayClass24_0**（2 方法）
- 0x34cdef4 .ctor
- 0x34cdefc <TryGetReserveDataByTurn>b__0

**<>c__DisplayClass26_0**（3 方法）
- 0x34cdf20 .ctor
- 0x34cdf28 <BuildReserveData>b__0
- 0x34ce0c8 <BuildReserveData>b__1

**<>c__DisplayClass26_1**（2 方法）
- 0x34ce0c0 .ctor
- 0x34ce13c <BuildReserveData>b__2

**<>c__DisplayClass27_0**（5 方法）
- 0x34ce1e8 .ctor
- 0x34ce1f0 <FindNextOrPrevTurn>b__0
- 0x34ce2b8 <FindNextOrPrevTurn>b__2
- 0x34ce340 <FindNextOrPrevTurn>b__1
- 0x34ce408 <FindNextOrPrevTurn>b__3

**<>c__DisplayClass28_0**（2 方法）
- 0x34ce490 .ctor
- 0x34ce498 <FindAll>b__0

**<>c__DisplayClass32_0**（2 方法）
- 0x34ce4fc .ctor
- 0x34ce504 <FindEntityByTurn>b__0

**<>c__DisplayClass33_0**（2 方法）
- 0x34ce528 .ctor
- 0x34ce530 <BuildDisplayDataIfNeeded>b__1

**DisplayData**（11 方法）
- 0x34ce620 get_G1Count
- 0x34ce628 set_G1Count
- 0x34ce630 get_G2Count
- 0x34ce638 set_G2Count
- 0x34ce640 get_G3Count
- 0x34ce648 set_G3Count
- 0x34ce650 get_ThumbnailRaceIds
- 0x34ce658 set_ThumbnailRaceIds
- 0x34ce660 SetCount
- 0x34ce6e8 SetThumbnailRaceIds
- 0x34ce750 .ctor

**SingleModeRaceReserveDegreeTurnEntity**（11 方法）
- 0x3fb6d38 get_FirstTurn
- 0x3fb6d40 get_LastTurn
- 0x3fb6d48 get_TurnMasters
- 0x3fb6d50 .ctor
- 0x3fb6f9c FindTurn
- 0x3fb700c FindTurn
- 0x3fb7158 IsReserveRange
- 0x3fb71dc CanReserve
- 0x3fb7250 ClampTurn
- 0x3fb72c0 <.ctor>b__9_1
- 0x3fb72c4 <.ctor>b__9_2

**<>c**（3 方法）
- 0x34ce758 .cctor
- 0x34ce7b8 .ctor
- 0x34ce7c0 <.ctor>b__9_0

**<>c__DisplayClass11_0**（2 方法）
- 0x34ce7d8 .ctor
- 0x34ce7e0 <FindTurn>b__0

**SingleModeRaceReserveListCoreControl**（21 方法）
- 0x3fb72c8 get_EnabledDefaultClicked
- 0x3fb72d0 set_EnabledDefaultClicked
- 0x3fb72dc get_OnItemClicked
- 0x3fb72e4 set_OnItemClicked
- 0x3fb72ec get_OnItemUpdate
- 0x3fb72f4 set_OnItemUpdate
- 0x3fb72fc Setup
- 0x3fb785c GetDialogRaceListItemViewModel
- 0x3fb7c08 SetAllTrainingInfoContentsInvalid
- 0x3fb7ce4 UpdateList
- 0x3fb7fdc UpdateList
- 0x3fb822c RemoveItemViewAll
- 0x3fb82fc CallUpdateList
- 0x3fb83cc SortItemViews
- …+7 more

**<>c__DisplayClass14_0**（5 方法）
- 0x34ce81c .ctor
- 0x34ce824 <Setup>b__0
- 0x34ce84c <Setup>b__1
- 0x34ce988 <Setup>b__2
- 0x34ce9a8 <Setup>b__3

**<>c__DisplayClass15_0**（3 方法）
- 0x34cea2c .ctor
- 0x34cea34 <GetDialogRaceListItemViewModel>b__0
- 0x34cea78 <GetDialogRaceListItemViewModel>b__1

**SingleModeRaceReserveListCoreModel**（8 方法）
- 0x3fb75dc SetParam
- 0x3fb76c8 SetViewParamGetter
- 0x3fb7adc GetListItemParam
- 0x3fb7c78 SetAllTrainingInfoContentsInvalid
- 0x3fb8b50 .ctor
- 0x3fb8b58 get_IsDetailAtReserved
- 0x3fb8b60 set_IsDetailAtReserved
- 0x3fb8b6c IsTrainingInfoContentsInvalid

**SingleModeRaceReserveListCoreRaceItemView**（7 方法）
- 0x3fb8bec get_Core
- 0x3fb8c4c Setup
- 0x3fb8cac HideBadge
- 0x3fb8d18 Setup
- 0x3fb8d8c CreateListItem
- 0x3fb8f58 ShowBadge
- 0x3fb8fe0 .ctor

**SingleModeRaceReserveListCoreTurnItemView**（7 方法）
- 0x3fb8fe8 get_Core
- 0x3fb904c get_ItemVew
- 0x3fb90ac Setup
- 0x3fb9110 Setup
- 0x3fb9180 SetTitleEnable
- 0x3fb9200 SetTitleContents
- 0x3fb9338 .ctor

**SingleModeRaceReserveListCoreView**（18 方法）
- 0x3fb7730 Setup
- 0x3fb7e08 UpdateList
- 0x3fb80d0 UpdateList
- 0x3fb8290 RemoveItemViewAll
- 0x3fb8360 CallUpdateList
- 0x3fb8430 SortItemViews
- 0x3fb8518 SetNormalizedPosition
- 0x3fb860c SetNormalizedPositionByIndex
- 0x3fb86f4 FindIndex
- 0x3fb87d0 FindReservedItemView
- 0x3fb9340 get_OnItemClicked
- 0x3fb9348 set_OnItemClicked
- 0x3fb9350 get_OnLongTapped
- 0x3fb9358 set_OnLongTapped
- …+4 more

**<>c__DisplayClass26_0**（2 方法）
- 0x34ceabc .ctor
- 0x34ceac4 <UpdateList>b__0

**<>c__DisplayClass27_0**（2 方法）
- 0x34ceb58 .ctor
- 0x34ceb60 <UpdateList>b__0

**<>c__DisplayClass34_0**（2 方法）
- 0x34cebb4 .ctor
- 0x34cebbc <FindReservedItemView>b__0

**<>c__DisplayClass35_0**（3 方法）
- 0x34cec10 .ctor
- 0x34cec18 <UpdateItemViewInternal>b__0
- 0x34cec9c <UpdateItemViewInternal>b__1

**AbstractScrollView**（4 方法）
- 0x34ced34 Setup
- 0x34cedac SetActive
- 0x34cee2c SetScrollItem
- 0x34cee94 .ctor

**ItemViewProgramIdParamGetter**（4 方法）
- 0x34cee9c .ctor
- 0x34cef28 Add
- 0x34cefdc Clear
- 0x34cf06c GetParam

**ItemViewShardAllParamGetter**（2 方法）
- 0x34cf12c .ctor
- 0x34cf158 GetParam

**LoopScrollViewImpl**（11 方法）
- 0x34cf1c0 OnUpdateItemView
- 0x34cf324 UpdateItemViewEach
- 0x34cf4fc CallUpdateItemView
- 0x34cf564 DestroyAll
- 0x34cf5cc SetupRecommendRace
- 0x34cf658 SortItemViews
- 0x34cf6dc SetNormalizedPosition
- 0x34cf758 SetNormalizedPositionByIndex
- 0x34cf7e4 FindIndex
- 0x34cf870 SetupInternal
- 0x34cf8cc .ctor

**<>c__DisplayClass1_0**（2 方法）
- 0x341c8b0 .ctor
- 0x341c8b8 <OnUpdateItemView>b__0

**Param**（2 方法）
- 0x34cf8d4 set_ListItemParam
- 0x34cf988 .ctor

**ScrollViewImpl**（12 方法）
- 0x34cf990 CloneItemView
- 0x34cfaf8 OnUpdateItemView
- 0x34cfc40 UpdateItemViewEach
- 0x34cfdd0 CallUpdateItemView
- 0x34cfe54 DestroyAll
- 0x34d000c SetupRecommendRace
- 0x34d035c SortItemViews
- 0x34d05a4 SetNormalizedPosition
- 0x34d0624 SetNormalizedPositionByIndex
- 0x34d06d4 FindIndex
- 0x34d0880 SetupInternal
- 0x34d08dc .ctor

**<>c**（5 方法）
- 0x341c944 .cctor
- 0x341c9a4 .ctor
- 0x341c9ac <SetupRecommendRace>b__6_1
- 0x341c9c8 <SortItemViews>b__7_0
- 0x341ca28 <SortItemViews>b__7_1

**<>c__DisplayClass6_0**（2 方法）
- 0x341ca54 .ctor
- 0x341ca5c <SetupRecommendRace>b__0

**SingleModeRaceReserveRepository**（14 方法）
- 0x3fb9604 get_OnUpdateEvent
- 0x3fb960c get_AllEntity
- 0x3fb966c get_DeckNum
- 0x3fb96d4 SetConditionalProgramIdGetter
- 0x3fb9734 Update
- 0x3fb9a1c GetDeckEntity
- 0x3fb9ab8 HasIndex
- 0x3fb9b34 GetActiveDeckEntity
- 0x3fb9b98 GetDeckName
- 0x3fb9c54 FindNextTurn
- 0x3fb9d00 FindNextOrPrevTurn
- 0x3fb9dd4 FindPrevTurn
- 0x3fb9e80 FindEntityByTurn
- 0x3fb9f14 .ctor

**<>c__DisplayClass10_0**（2 方法）
- 0x34d0954 .ctor
- 0x34d095c <Update>b__0

**SingleModeRaceReserveRequestBuilder**（24 方法）
- 0x3fb4790 Clear
- 0x3fb4828 PushCancel
- 0x3fb48d0 Build
- 0x3fb4c58 PushAdd
- 0x3fb9f8c Setup
- 0x3fba000 AddDict
- 0x3fba164 ExistsAtAdd
- 0x3fba1f8 ExistsProgramId
- 0x3fba424 TryGetAddProgramIdByTurn
- 0x3fba4ac TryGetProgramIdByTurn
- 0x3fba798 RemoveOrPushCancelReserved
- 0x3fba850 TryRemoveDictByTurn
- 0x3fbabc0 RemoveCancelOrPushAddReserved
- 0x3fbac94 TryRemoveDict
- …+10 more

**<>c**（5 方法）
- 0x34d09f4 .cctor
- 0x34d0a54 .ctor
- 0x34d0a5c <Exists>b__15_1
- 0x34d0ab8 <Build>b__16_1
- 0x34d0bc0 <FindNextOrPrevTurn>b__17_1

**<>c__DisplayClass16_0**（2 方法）
- 0x34d0bb8 .ctor
- 0x34d0c00 <Build>b__2

**<>c__DisplayClass17_0**（4 方法）
- 0x34d0c88 .ctor
- 0x34d0c90 <FindNextOrPrevTurn>g__FindInternal|0
- 0x34d0e30 <FindNextOrPrevTurn>b__2
- 0x34d0e40 <FindNextOrPrevTurn>b__3

**<>c__DisplayClass18_0**（2 方法）
- 0x34d0e50 .ctor
- 0x34d0e58 <ExistsProgramId>g__GetActiveProgramId|0

**<>c__DisplayClass18_1**（2 方法）
- 0x34d0f3c .ctor
- 0x34d0f44 <ExistsProgramId>b__1

**<>c__DisplayClass20_0**（2 方法）
- 0x34d0fac .ctor
- 0x34d0fb4 <TryGetProgramIdByTurn>b__0

**SingleModeRaceReserveTurnEntity**（3 方法）
- 0x3fba738 get_ProgramId
- 0x3fbbb3c get_ActiveProgramId
- 0x3fbbc2c .ctor

**SingleModeRaceReserveTurnRepository**（16 方法）
- 0x3fbbc7c get_IsUpdated
- 0x3fbbc84 set_IsUpdated
- 0x3fbbc90 get_TurnMasters
- 0x3fbbc98 set_TurnMasters
- 0x3fbbca0 get_DegreeEntities
- 0x3fbbca8 set_DegreeEntities
- 0x3fbbcb0 get_TurnSetId
- 0x3fbbd34 .ctor
- 0x3fbbd60 UpdateAllIfNeeded
- 0x3fbbdcc UpdateAll
- 0x3fbbe44 UpdateDegreeAll
- 0x3fbc164 FindTurn
- 0x3fbc1ec FindTurn
- 0x3fbc2f4 ClampTurn
- …+2 more

**<>c**（5 方法）
- 0x34d1008 .cctor
- 0x34d1068 .ctor
- 0x34d1070 <UpdateDegreeAll>b__23_0
- 0x34d1088 <UpdateDegreeAll>b__23_1
- 0x34d1130 <UpdateDegreeAll>b__23_2

**SingleModeRaceReserveUtil**（7 方法）
- 0x3fbc554 CreateRouteRaceInfoList
- 0x3fbcb50 GetScenarioRouteRaceList
- 0x3fbceac GetRaceProgramList
- 0x3fbd45c GetValidProgramListForRaceReserve
- 0x3fbd7b4 IsValidForScenarioGimmick
- 0x3fbd81c GetRestrictTurnList
- 0x3fbdab0 GetValidProgramFromRaceReserveEntity

**<>c**（13 方法）
- 0x34d1190 .cctor
- 0x34d11f0 .ctor
- 0x34d11f8 <CreateRouteRaceInfoList>b__0_0
- 0x34d1210 <GetRaceProgramList>b__1_0
- 0x34d1230 <GetRaceProgramList>b__1_1
- 0x34d124c <GetRaceProgramList>b__1_6
- 0x34d1264 <GetRaceProgramList>b__1_3
- 0x34d1280 <GetRaceProgramList>b__1_4
- 0x34d129c <GetValidProgramListForRaceReserve>b__2_1
- 0x34d12b8 <GetScenarioRouteRaceList>b__4_0
- 0x34d12d8 <GetScenarioRouteRaceList>b__4_1
- 0x34d12f8 <GetRestrictTurnList>b__5_0
- 0x34d1310 <GetValidProgramFromRaceReserveEntity>b__6_0

**<>c__DisplayClass0_0**（2 方法）
- 0x34d1328 .ctor
- 0x34d1330 <CreateRouteRaceInfoList>b__1

**<>c__DisplayClass1_0**（3 方法）
- 0x34d1380 .ctor
- 0x34d1388 <GetRaceProgramList>b__2
- 0x34d155c <GetRaceProgramList>b__5

**<>c__DisplayClass1_1**（2 方法）
- 0x34d1648 .ctor
- 0x34d1650 <GetRaceProgramList>b__7

**<>c__DisplayClass2_0**（2 方法）
- 0x34d16a0 .ctor
- 0x34d16a8 <GetValidProgramListForRaceReserve>b__0

**<>c__DisplayClass6_0**（2 方法）
- 0x34d16bc .ctor
- 0x34d16c4 <GetValidProgramFromRaceReserveEntity>b__1

**SingleModeRaceRivalUtils**（15 方法）
- 0x3fbdd94 HasRivalInfo
- 0x3fbde34 GetRivalInfoList
- 0x3fbdf2c GetRivalInfoList
- 0x3fbdf90 GetRivalInfoScenarioFree
- 0x3fbe180 GetRivalInfoScenarioArc
- 0x3fbe350 IsRaceWithoutRivalInfoOnRaceEntry
- 0x3fbe444 GetVersusIconPath
- 0x3fbe540 GetVersusTextPath
- 0x3fbe63c GetRivalInfoFramePath
- 0x3fbe738 GetRivalInfoFrameTutorialGuide
- 0x3fbe808 GetRaceEntryRivalInfoPath
- 0x3fbe904 GetRivalIconSprite
- 0x3fbea6c CreateRaceRivalInfoFrame
- 0x3fbebc0 CreateRaceEntryRivalInfo
- …+1 more

**<>c__DisplayClass3_0**（2 方法）
- 0x34d1718 .ctor
- 0x34d1720 <GetRivalInfoScenarioFree>b__0

**<>c__DisplayClass4_0**（2 方法）
- 0x34d1744 .ctor
- 0x34d174c <GetRivalInfoScenarioArc>b__0

**SingleModeRaceStablePanelOption**（6 方法）
- 0x3fbee34 Setup
- 0x3fbeecc ApplyPosition
- 0x3fbef90 OnPlayIn
- 0x3fbefec Awake
- 0x3fbf06c LateUpdate
- 0x3fbf15c .ctor

**SingleModeRaceStablePanelOptionScenarioArcRivalIcon**（4 方法）
- 0x3fbf164 SetupCore
- 0x3fbf294 OnPlayIn
- 0x3fbf380 .ctor
- 0x3fbf388 <>FoxBaseProxy_OnPlayIn

**SingleModeRaceStartRequest**（2 方法）
- 0x3fbf38c CreateTask
- 0x3fbf4f4 .ctor

**SingleModeRaceStartResponse**（1 方法）
- 0x3fc1ae8 .ctor

**CommonResponse**（1 方法）
- 0x34d1770 .ctor

**SingleModeRaceStartTask**（8 方法）
- 0x3fbf44c .ctor
- 0x3fc2cf0 get_CacheTime
- 0x3fc2d50 get_IsCompressed
- 0x3fc2db0 init
- 0x3fc31c4 SetHeader
- 0x3fc3278 Send
- 0x3fc3588 Deserialize
- 0x3fc3724 OnError

**SingleModeScenarioTeamRaceUtils**（1 方法）
- 0x3592fb0 GetRaceHorseData

**<>c**（1 方法）
- 0x38c85b0 <GetRaceHorseData>b__12_1

**<>c__DisplayClass12_0**（1 方法）
- 0x38c8ad8 <GetRaceHorseData>b__0

**<>c__DisplayClass12_1**（2 方法）
- 0x38c8b10 <GetRaceHorseData>b__2
- 0x38c8bc0 <GetRaceHorseData>b__3

**<>c__DisplayClass12_2**（1 方法）
- 0x38c8c90 <GetRaceHorseData>b__4

**<>c__DisplayClass12_3**（2 方法）
- 0x38c8e1c <GetRaceHorseData>b__5
- 0x38c8ecc <GetRaceHorseData>b__6

**<>c__DisplayClass12_4**（1 方法）
- 0x38c8f84 <GetRaceHorseData>b__7

**<>c__DisplayClass12_5**（3 方法）
- 0x38c90fc <GetRaceHorseData>b__8
- 0x38c912c <GetRaceHorseData>b__9
- 0x38c91e4 <GetRaceHorseData>b__10

**SingleModeSportAPI**（1 方法）
- 0x34f5638 IsSingleModeRaceEndRequest

**FriendCardInfo**（1 方法）
- 0x3420048 get_SkillTriggerTagArray

**SingleModeTeamRaceAPI**（1 方法）
- 0x573c698 IsSingleModeRaceEndRequest

**SingleModeURAAPI**（1 方法）
- 0x3571484 IsSingleModeRaceEndRequest

**SingleModeUtils**（2 方法）
- 0x358121c IsExGradeSingleModeRace
- 0x3584bc4 IsNeedRivalStagingRaceHorseData

**<>c**（1 方法）
- 0x346dbac <IsNeedRivalStagingRaceHorseData>b__157_2

**<>c__DisplayClass157_0**（1 方法）
- 0x346dfa4 <IsNeedRivalStagingRaceHorseData>b__0

**<>c__DisplayClass157_1**（1 方法）
- 0x346dfd0 <IsNeedRivalStagingRaceHorseData>b__1

**SingleModeVenusAPI**（1 方法）
- 0x3587564 IsSingleModeRaceEndRequest

**SkillData**（1 方法）
- 0x45a6fec .ctor

**ExhibitionRaceDefine**（2 方法）
- 0x4e81e44 .ctor
- 0x4e81e4c .cctor

**RaceDefineStatic**（2 方法）
- 0x4e83d74 .ctor
- 0x4e83d7c .cctor

**SkillTriggerAllPhaseRandom**（2 方法）
- 0x4e897e8 .ctor
- 0x4e897f0 .cctor

**SkillTriggerBase**（2 方法）
- 0x4e89894 .ctor
- 0x4e8989c .cctor

**<>c**（61 方法）
- 0x54cfbc0 .cctor
- 0x54cfc20 .ctor
- 0x54cfc28 <.cctor>b__3_0
- 0x54cfc30 <.cctor>b__3_1
- 0x54cfc38 <.cctor>b__3_2
- 0x54cfc40 <.cctor>b__3_3
- 0x54cfc48 <.cctor>b__3_4
- 0x54cfc50 <.cctor>b__3_5
- 0x54cfc58 <.cctor>b__3_6
- 0x54cfc60 <.cctor>b__3_7
- 0x54cfc68 <.cctor>b__3_8
- 0x54cfc70 <.cctor>b__3_9
- 0x54cfc78 <.cctor>b__3_10
- 0x54cfc80 <.cctor>b__3_11
- …+47 more

**SkillTriggerPhase**（2 方法）
- 0x4e8cf30 .ctor
- 0x4e8cf38 .cctor

**SkillTriggerType**（2 方法）
- 0x4e8d02c .ctor
- 0x4e8d034 .cctor

**DialogSingleModeRaceAnalyzeResult**（2 方法）
- 0x4e8db44 .ctor
- 0x4e8db4c .cctor

**PartsSingleModeRaceButtonEffect**（2 方法）
- 0x4e8e5c4 .ctor
- 0x4e8e5cc .cctor

**SingleModeRaceEntryViewController**（2 方法）
- 0x4e8ff88 .ctor
- 0x4e8ff90 .cctor

**SingleModeScenarioTeamRaceDefine**（2 方法）
- 0x4e90708 .ctor
- 0x4e90710 .cctor

**StorySceneController**（1 方法）
- 0x4000ab4 CalcLoadZekkenForSingleModeRaceHistory

**ChampionsRaceInfo**（2 方法）
- 0x3601c98 get_RaceHorseDataArray
- 0x3601ca0 set_RaceHorseDataArray

**ScoreBonusSkillData**（1 方法）
- 0x35ef874 .ctor

**UIUtil**（1 方法）
- 0x2b61c14 LoadAndInstantiate<DialogSingleModeRaceListItem>

**FinalRoundInfo**（1 方法）
- 0x51f3534 GetRaceHorseDataArray

**Stage1RoundInfo**（4 方法）
- 0x51f9390 get_RaceHorseDataArray
- 0x51f9398 set_RaceHorseDataArray
- 0x51f99d4 GetMyTeamRaceHorseDataList
- 0x51f9e64 GetOpponentTeamRaceHorseDataList

**<>c**（4 方法）
- 0x54c93cc <GetMyTeamRaceHorseDataList>b__36_0
- 0x54c93ec <GetMyTeamRaceHorseDataList>b__36_1
- 0x54c9430 <GetOpponentTeamRaceHorseDataList>b__38_0
- 0x54c9450 <GetOpponentTeamRaceHorseDataList>b__38_1

**MissionData**（1 方法）
- 0x51ff448 IsSingleModeRaceConditionType

**CurrentRaceInfo**（2 方法）
- 0x52036a0 get_RaceHorseDataArray
- 0x5204a34 GetMyRaceHorseData

**<>c**（1 方法）
- 0x54c9a1c <GetMyRaceHorseData>b__36_0

**RaceResultData**（1 方法）
- 0x3d2cb74 get_RaceHorseDataArray

**SavedRaceResultData**（1 方法）
- 0x3d312b4 get_RaceHorseDataArray

**WorkSingleModeRaceData**（9 方法）
- 0x3c308b0 .ctor
- 0x3c30968 GetPrograms
- 0x3c30b48 GetValidPrograms
- 0x3c30e98 GetLotteryProgramData
- 0x3c31094 GetValidProgramsAreaFilter
- 0x3c311c8 GetValidProgramsForRaceReserve
- 0x3c3148c IsReservableRaceGrade
- 0x3c3163c GetCurrentValidProgram
- 0x3c3170c ApplyLotteryProgram

**<>c**（3 方法）
- 0x3d40254 .cctor
- 0x3d402b4 .ctor
- 0x3d402bc <GetLotteryProgramData>b__12_0

**<>c__DisplayClass9_0**（2 方法）
- 0x3d403a0 .ctor
- 0x3d403a8 <GetValidProgramsAreaFilter>b__0

**LotteryProgramData**（2 方法）
- 0x3d402d4 get_ProgramId
- 0x3d404c4 .ctor

**SingleTeamRaceResult**（2 方法）
- 0x3f24a24 GetTargetRaceHorseData
- 0x3f25568 get_RaceHorseData

**<>c__DisplayClass54_0**（2 方法）
- 0x54cc04c <GetTargetRaceHorseData>b__0
- 0x54cc070 <GetTargetRaceHorseData>b__1

**WorkSkillData**（1 方法）
- 0x3c3c274 .ctor

**AcquirableSkill**（2 方法）
- 0x3f278b8 get_SkillSet
- 0x3f278c0 .ctor

**AcquiredSkill**（4 方法）
- 0x3f279dc .ctor
- 0x3f27ac8 .ctor
- 0x3f27acc Convert
- 0x3f27bc8 Convert

**SkillDataBase**（8 方法）
- 0x3f278ec .ctor
- 0x3f279e0 .ctor
- 0x3f27c5c get_MasterId
- 0x3f27d28 get_Level
- 0x3f27df4 get_MasterData
- 0x3f27f34 .ctor
- 0x3f28014 Validate
- 0x3f280fc Set

**SupportCardData**（2 方法）
- 0x3f29c7c get_SkillTriggerTagArray
- 0x3f29c84 set_SkillTriggerTagArray

**RaceResult**（2 方法）
- 0x54ccfc8 get_RaceHorseDataArray
- 0x54ccfd0 set_RaceHorseDataArray

**TrainedCharaData**（2 方法）
- 0x3f3835c get_SingleModeRaceResultArray
- 0x3f38364 set_SingleModeRaceResultArray

**ChallengeMatchHorsePoint**（3 方法）
- 0x4ec0e54 get_challenge_match_point_array
- 0x4ec0e5c set_challenge_match_point_array
- 0x4ec0e64 .ctor

**ChallengeMatchPointData**（13 方法）
- 0x4ec7f40 get_raw_point_id
- 0x4ec7f48 set_raw_point_id
- 0x4ec7f50 get_num
- 0x4ec7f58 set_num
- 0x4ec7f60 get_point
- 0x4ec7f68 set_point
- 0x4ec7f70 get_point_bonus
- 0x4ec7f78 set_point_bonus
- 0x4ec7f80 get_RawPoint
- 0x4ec7fdc get_HasBonus
- 0x4ec803c .ctor
- 0x4ec806c .ctor
- 0x4ec80b8 Add

**CourseCorner**（7 方法）
- 0x5800d6c get_StartDistance
- 0x5800d74 set_StartDistance
- 0x5800d7c get_EndDistance
- 0x5800d84 set_EndDistance
- 0x5800d8c get_IsFinalCorner
- 0x5800d94 set_IsFinalCorner
- 0x5800da0 .ctor

**CourseEventManager**（14 方法）
- 0x5801dc8 Init
- 0x58021d8 GetCourseEventList
- 0x5802238 GetCourseEventCorner
- 0x5802298 GetCourseEventStraight
- 0x58022f8 GetCourseEventSlope
- 0x5802358 GetFirstCornerDistance
- 0x58023b0 get_FirstMoveLanePointDistance
- 0x5802410 get_IsEnableFirstMoveLane
- 0x58024cc get_IsFirstMoveLaneIsIn
- 0x580252c get_IsExistLastStraightEvent
- 0x580258c Init
- 0x58026ec get_FirstBgmStopDistance
- 0x580274c get_SecondBgmPlayDistance
- 0x58027ac .ctor

**CourseEventParam**（29 方法）
- 0x5801e8c .ctor
- 0x5801f1c InitCourseEvent
- 0x5802154 CalcFirstCornerDistance
- 0x580246c get_IsEnableFirstMoveLane
- 0x580265c InitCourseEvent
- 0x58027b4 get_CourseEventList
- 0x58027bc set_CourseEventList
- 0x58027c4 get_CourseEventCorner
- 0x58027cc set_CourseEventCorner
- 0x58027d4 get_CourseEventStraight
- 0x58027dc set_CourseEventStraight
- 0x58027e4 get_CourseEventSlope
- 0x58027ec set_CourseEventSlope
- 0x58027f4 get_FirstMoveLanePointDistance
- …+15 more

**<>c**（7 方法）
- 0x3b1e23c .cctor
- 0x3b1e29c .ctor
- 0x3b1e2a4 <InitCourseEvent>b__31_0
- 0x3b1e2e0 <_CacheEvent>b__32_0
- 0x3b1e300 <_CacheEvent>b__32_1
- 0x3b1e320 <_CacheEvent>b__32_2
- 0x3b1e340 <_CacheFirstMoveLanePoint>b__33_0

**<>c__DisplayClass35_0**（2 方法）
- 0x3b1e360 .ctor
- 0x3b1e368 <_AddCourseEvent>b__0

**<>c__DisplayClass47_0**（2 方法）
- 0x3b1e378 .ctor
- 0x3b1e380 <CacheFirstBgmControl>b__0

**<>c__DisplayClass48_0**（2 方法）
- 0x3b1e3a4 .ctor
- 0x3b1e3ac <CacheSecondBgmControl>b__0

**CourseSlope**（5 方法）
- 0x5810f70 get_StartDistance
- 0x5810f78 set_StartDistance
- 0x5810f80 get_EndDistance
- 0x5810f88 set_EndDistance
- 0x5810f90 .ctor

**CourseStraight**（8 方法）
- 0x496f25c get_StartDistance
- 0x496f264 set_StartDistance
- 0x496f26c get_EndDistance
- 0x496f274 set_EndDistance
- 0x496f27c get_Range
- 0x496f284 set_Range
- 0x496f28c get_IsLast
- 0x496f2e4 .ctor

**EventHandler<object>**（9 方法）
- 0x1ba0004 get_HorseCount
- 0x1ba005c .ctor
- 0x1ba00d8 Add
- 0x1ba0154 IsExist
- 0x1ba017c Remove
- 0x1ba01f8 GetHorse
- 0x1ba0214 CheckEvent
- 0x1ba0218 InitialEvent
- 0x1ba021c Release

**EventHandlerHorse1**（2 方法）
- 0x3dead38 .ctor
- 0x3deaf7c CallbackExec

**EventHandlerHorse1Values**（2 方法）
- 0x3dea638 .ctor
- 0x3dea810 CallbackExec

**HorseAccumulateConservePowerCalculatorNull**（6 方法）
- 0x4bb2810 get_ConservePower
- 0x4bb2868 UpdateConservePower
- 0x4bb28d0 IncreaseConservePower
- 0x4bb292c DecreaseConservePower
- 0x4bb2988 DecreaseConservePower
- 0x4bb29e4 .ctor

**HorseBaseTargetSpeedCalculatorNull**（3 方法）
- 0x4bb29ec GetBaseTargetSpeed
- 0x4bb2a58 GetBaseTargetSpeedWithoutRandom
- 0x4bb2ab8 .ctor

**HorseChallengeMatchPointCalculator**（1 方法）
- 0x4bb2ac0 .ctor

**HorseCompeteBeforeSpurtCalculatorNull**（4 方法）
- 0x4bb2ac8 get_AddSpeedValue
- 0x4bb2ad0 GetAndResetConsumeStaminaValue
- 0x4bb2b28 UpdateStates
- 0x4bb2b90 .ctor

**HorseConservePowerCalculatorNull**（6 方法）
- 0x4bb2b98 get_AccelValue
- 0x4bb2bf0 UpdateConservePower
- 0x4bb2c58 IncreaseConservePower
- 0x4bb2cb4 DecreaseConservePower
- 0x4bb2d10 DecreaseConservePower
- 0x4bb2d6c .ctor

**HorseDelayCalculator**（4 方法）
- 0x4bb5ce4 IsGoodStart
- 0x4bb5d50 _GetGoodStartDelayTime
- 0x4bb5db0 IsBadStart
- 0x4bb5e1c _GetBadStartDelayTime

**HorseHpCalculator**（1 方法）
- 0x4bb5e7c CalcInitialHp

**HorseInitialLaneCalculator**（1 方法）
- 0x4bb5f8c CalcInitialLane

**HorseOrderCalculator**（6 方法）
- 0x4bb7cf0 SortCurOrder
- 0x4bb7e44 Init
- 0x4bb7f60 UpdateHorseOrder
- 0x4bb82ac GetHorseByOrder
- 0x4bb8340 GetHorseIndexByOrder
- 0x4bb8454 .ctor

**<>c**（3 方法）
- 0x35cc10c .cctor
- 0x35cc16c .ctor
- 0x35cc174 <SortCurOrder>b__3_0

**HorseOrderChangeCounterNull**（11 方法）
- 0x4bb845c get_ChangeCountPhaseStart
- 0x4bb84b4 get_ChangeCountPhaseMiddle
- 0x4bb850c get_ChangeCountPhaseEndAfter
- 0x4bb8564 get_ChangeCountCorner
- 0x4bb85bc get_ChangeCountCornerPhaseEndAfter
- 0x4bb8614 get_ChangeCountLastSpurt
- 0x4bb866c get_ChangeCountDistance1
- 0x4bb86c4 get_ChangeCountFinalCornerAfter
- 0x4bb871c get_IsOrderChangePerFrame
- 0x4bb8774 Update
- 0x4bb87dc .ctor

**HorseOvertakeTargetCalculator**（7 方法）
- 0x4bb87e4 get_OverTakeHorseList
- 0x4bb87ec set_OverTakeHorseList
- 0x4bb87f4 .ctor
- 0x4bb8894 HasOverTakeTarget
- 0x4bb891c CollectOvertakeTarget
- 0x4bb8c5c CheckOvertakeTarget
- 0x4bb8fac <CollectOvertakeTarget>b__9_0

**HorseParameterOrderCalculator**（3 方法）
- 0x53b73bc CalcGutsOrder
- 0x53b75b0 ApplyOrder
- 0x53b7788 CalcWizOrder

**<>c**（6 方法）
- 0x35cc2dc .cctor
- 0x35cc33c .ctor
- 0x35cc344 <CalcGutsOrder>b__0_0
- 0x35cc3f0 <CalcGutsOrder>b__0_1
- 0x35cc4ac <CalcWizOrder>b__1_0
- 0x35cc558 <CalcWizOrder>b__1_1

**<>c__DisplayClass2_0**（2 方法）
- 0x35cc614 .ctor
- 0x35cc61c <ApplyOrder>b__0

**HorsePaseMakerCalculatorNull**（2 方法）
- 0x53b797c .ctor
- 0x53b7984 Update

**HorsePositionKeepCalculatorNull**（6 方法）
- 0x53b79d8 get_IsPositionKeep
- 0x53b79e0 get_IsPositionKeepSection
- 0x53b79e8 get_PositionKeepMode
- 0x53b79f0 get_BaseTargetSpeedMultiply
- 0x53b79f8 Update
- 0x53b7a60 .ctor

**HorsePostNumberCalculator**（5 方法）
- 0x53b7a68 GetPostNumber
- 0x53b7ba4 GetPostNumberMax
- 0x53b7cb8 GetPostNumberColor
- 0x53b7d8c GetPostNumberColor
- 0x53b7de8 .cctor

**HorseScore**（3 方法）
- 0x2e6b20c get_score_array
- 0x2e6b214 set_score_array
- 0x2e6b21c .ctor

**HorseScoreCalculator**（1 方法）
- 0x2e6b224 .ctor

**HorseSecureLeadCalculatorNull**（4 方法）
- 0x2e6b22c get_AddSpeedValue
- 0x2e6b234 GetAndResetConsumeStaminaValue
- 0x2e6b340 UpdateStates
- 0x2e6b468 .ctor

**HorseSlopeCalculator**（6 方法）
- 0x2e6b470 ClampEulerX2SlopeAngle
- 0x2e6b5d0 SlopePer2SlopeType
- 0x2e6b6f8 CalcUpSlopeAddSpeed
- 0x2e6b8d4 CalcDownSlopeAddSpeed
- 0x2e6ba7c CalcDownSlopeAccelStartPer
- 0x2e6baf8 CalcDownSlopeAccelEndPer

**HorseStaminaKeepCalculatorNull**（3 方法）
- 0x2e6bb50 get_IsStaminaKeepState
- 0x2e6bc60 UpdateStates
- 0x2e6bcc4 .ctor

**HorseStaminaLimitBreakBuffCalculatorNull**（3 方法）
- 0x2e6bccc get_TargetSpeed
- 0x2e6bd20 UpdateStaminaLimitBreakBuff
- 0x2e6bd84 .ctor

**HorseTargetLaneCalculatorNull**（8 方法）
- 0x2e6bd8c get_TargetLane
- 0x2e6be6c get_IsForceCheckNextLaneOneTime
- 0x2e6be74 set_IsForceCheckNextLaneOneTime
- 0x2e6be80 get_IsUseExtraMove
- 0x2e6be88 get_ExtraMoveLane
- 0x2e6be90 .ctor
- 0x2e6bebc Update
- 0x2e6bf20 IsTargetLaneFixed

**HorseTargetSpeedCalculatorNull**（4 方法）
- 0x2e6c4c8 .ctor
- 0x2e6c4d0 get_BaseTargetSpeed
- 0x2e6c524 get_TargetSpeed
- 0x2e6c578 Update

**HorseTeamInfo**（6 方法）
- 0x2e6ca7c get_TeamId
- 0x2e6ca84 set_TeamId
- 0x2e6ca8c get_TeamMemberArray
- 0x2e6ca94 set_TeamMemberArray
- 0x2e6ca9c get_ScoreList
- 0x2e6cbe0 .ctor

**HorseTemptationCalculatorNull**（8 方法）
- 0x2e6cc64 LotTemptationStartEnable
- 0x2e6cd5c get_Mode
- 0x2e6ce68 get_IsTemptation
- 0x2e6cebc get_TemptationCount
- 0x2e6cfc8 get_IsTemptationStartEnable
- 0x2e6d01c Update
- 0x2e6d080 SetForceEndTimeBySkill
- 0x2e6d0e4 .ctor

**HorseVisibleCalculator**（9 方法）
- 0x2e6d0ec get_VisibleHorses
- 0x2e6d0f4 set_VisibleHorses
- 0x2e6d0fc get_VisibleHorseCount
- 0x2e6d104 set_VisibleHorseCount
- 0x2e6d10c .ctor
- 0x2e6d17c CheckVisible
- 0x2e6d344 IsVisible
- 0x2e6d3e4 Clear
- 0x2e6d540 CalcVisibleLaneDistance

**RaceBorderTimeCalculator**（1 方法）
- 0x518056c CalcBorderTime

**RaceEventCallbackHorse1**（4 方法）
- 0x447b684 .ctor
- 0x447b6e4 Invoke
- 0x447ba78 BeginInvoke
- 0x447bb10 EndInvoke

**RaceEventCallbackHorse1Values**（4 方法）
- 0x447bb1c .ctor
- 0x447bb7c Invoke
- 0x447bf34 BeginInvoke
- 0x447bfd0 EndInvoke

**RaceEventManager**（13 方法）
- 0x447cdf4 get_IsInitialEvent
- 0x447cdfc set_IsInitialEvent
- 0x447ce08 InitProcess
- 0x447d0ac _CheckUpdate
- 0x447d34c Release
- 0x447d65c .ctor
- 0x447d870 IsExist
- 0x447d95c IsExist
- 0x447da48 Add
- 0x447db28 Add
- 0x447dc08 Remove
- 0x447dce8 Remove
- 0x447ddc8 Update

**RaceParameter**（29 方法）
- 0x39cea60 get_RawSpeed
- 0x39cea68 set_RawSpeed
- 0x39cea70 get_RawStamina
- 0x39cea78 set_RawStamina
- 0x39cea80 get_RawPow
- 0x39cea88 set_RawPow
- 0x39cea90 get_RawGuts
- 0x39cea98 set_RawGuts
- 0x39ceaa0 get_RawWiz
- 0x39ceaa8 set_RawWiz
- 0x39ceab0 get_BaseSpeed
- 0x39ceab8 set_BaseSpeed
- 0x39ceac0 get_BaseStamina
- 0x39ceac8 set_BaseStamina
- …+15 more

**RacePhaseCalculator**（10 方法）
- 0x39cefe8 get_PhaseMiddleStartDistance
- 0x39ceff0 set_PhaseMiddleStartDistance
- 0x39ceff8 get_PhaseEndStartDistance
- 0x39cf000 set_PhaseEndStartDistance
- 0x39cf008 get_PhaseLastStartDistance
- 0x39cf010 set_PhaseLastStartDistance
- 0x39cf018 Init
- 0x39cf0bc GetPhaseByDistance
- 0x39cf174 GetPhaseDistance
- 0x39cf264 .ctor

**RaceRandom**（6 方法）
- 0x39d3414 .ctor
- 0x39d347c .ctor
- 0x39d34f4 GetRandom
- 0x39d358c GetRandom
- 0x39d35f4 GetRandom
- 0x39d373c GetRandom

**RaceSimulateData**（34 方法）
- 0x3bc12b4 get_Header
- 0x3bc12bc set_Header
- 0x3bc12c4 get_FrameDataList
- 0x3bc131c .ctor
- 0x3bc1404 Deserialize
- 0x3bc14a8 GetHorseDataNum
- 0x3bc1508 GetHorseResultDataArray
- 0x3bc1560 GetHorseResultData
- 0x3bc15f4 GetDistanceDiffMax
- 0x3bc164c GetStartDelayTime
- 0x3bc172c GetGutsOrder
- 0x3bc180c GetWizOrder
- 0x3bc18ec GetResult
- 0x3bc1a54 GetResult
- …+20 more

**RaceSimulateDataHeader**（4 方法）
- 0x3bc3460 .ctor
- 0x3bc35d4 .ctor
- 0x3bc360c Deserialize
- 0x3bc36c8 Serialize

**<>c**（3 方法）
- 0x34525ac .cctor
- 0x345260c .ctor
- 0x3452614 <Serialize>b__10_0

**RaceSimulateEventData**（5 方法）
- 0x3bc2de4 .ctor
- 0x3bc353c Deserialize
- 0x3bc3968 IntArray2Bytes
- 0x3bc3ac4 ToStr
- 0x3bc3c74 _Deserialize_Ver20200406_OrNewer

**RaceSimulateFrameData**（4 方法）
- 0x3bc349c .ctor
- 0x3bc47fc .ctor
- 0x3bc4838 Deserialize
- 0x3bc48fc Deserialize_Ver20200406_OrNewer

**RaceSimulateHorseFrameData**（5 方法）
- 0x3bc4ae0 .ctor
- 0x3bc4b28 Deserialize
- 0x3bc4be4 CalcSize
- 0x3bc4c28 Deserialize_Ver20201027_OrNewer
- 0x3bc4d38 Deserialize_Ver20200406_OrNewer

**RaceSimulateHorseResultData**（15 方法）
- 0x3bc16d4 GetStartDelayTime
- 0x3bc17b4 GetGutsOrder
- 0x3bc1894 GetWizOrder
- 0x3bc19a8 GetResult
- 0x3bc1bac GetLastSpurtStartDistance
- 0x3bc1c8c GetDefeat
- 0x3bc34f4 .ctor
- 0x3bc4e58 .ctor
- 0x3bc4f08 SetLastSpurtStartDistance
- 0x3bc4f74 SetRunningStyle
- 0x3bc4fd4 SetDefeat
- 0x3bc5034 Deserialize
- 0x3bc50c4 GetRunningStyle
- 0x3bc511c CalcSize
- …+1 more

**RaceUtil**（62 方法）
- 0x5072e08 Distance2BashinFloat
- 0x5072e70 BashinFloat2Int
- 0x5072eec CalcDistanceType
- 0x5072f6c GetHorseLength
- 0x50730a4 DiffTime2Distance
- 0x5073100 GetHorseLengthByDiffTime
- 0x507315c FinishTimeInt2Float
- 0x50731c0 FinishTimeFloat2Int
- 0x507323c HorseIndex2FrameOrder
- 0x5073294 FrameOrder2HorseIndex
- 0x50732ec IsFinalCorner
- 0x5073370 GetCornerDistance
- 0x507347c GetSlopeDistance
- 0x5073550 CalcWorldPosXFromLane
- …+48 more

**RaceUtilMath**（5 方法）
- 0x50740f4 FloorToInt
- 0x507606c Approximately
- 0x5076128 MasterFloat2Int
- 0x50761a4 MasterInt2Float
- 0x5076208 .cctor

**ScoreBonusData**（8 方法）
- 0x35ef700 get_score_bonus_id
- 0x35ef708 set_score_bonus_id
- 0x35ef710 get_bonus_score
- 0x35ef718 set_bonus_score
- 0x35ef720 get_BonusName
- 0x35ef7c4 .ctor
- 0x35ef7f8 .ctor
- 0x35ef830 .ctor

**ScoreData**（18 方法）
- 0x35ef87c get_raw_score_id
- 0x35ef884 set_raw_score_id
- 0x35ef88c get_num
- 0x35ef894 set_num
- 0x35ef89c get_score
- 0x35ef8a4 set_score
- 0x35ef8ac get_bonus_num
- 0x35ef8b4 set_bonus_num
- 0x35ef8bc get_bonus_array
- 0x35ef8c4 set_bonus_array
- 0x35ef8cc .ctor
- 0x35ef8f0 .ctor
- 0x35efa50 .ctor
- 0x35efac0 .ctor
- …+4 more

**<>c**（3 方法）
- 0x3745148 .cctor
- 0x37451a8 .ctor
- 0x37451b0 <SumAllBonus>b__27_0

**SkillAbilityValueLevelCalculator**（3 方法）
- 0x45a59dc ApplyLevelToValue
- 0x45a5a74 GetLevelCoef
- 0x45a5c6c ApplyLevelCoefToValue

**<>c__DisplayClass1_0**（2 方法）
- 0x32c8ee0 .ctor
- 0x32c8ee8 <GetLevelCoef>b__0

**SkillDetail**（19 方法）
- 0x45a6d74 .ctor
- 0x45a77c4 get_SkillId
- 0x45a782c get_SkillLevel
- 0x45a7834 set_SkillLevel
- 0x45a783c get_IsDebuff
- 0x45a7894 set_IsDebuff
- 0x45a78f8 get_Category
- 0x45a7900 set_Category
- 0x45a7908 get_Abilities
- 0x45a7910 set_Abilities
- 0x45a7918 get_SkillMaster
- 0x45a7920 get_ActivateEffectName
- 0x45a7928 set_ActivateEffectName
- 0x45a7930 get_SkillEffectName
- …+5 more

**SkillTriggerActivateCount**（2 方法）
- 0x45b0598 GetTag
- 0x45b05dc .ctor

**SkillTriggerActivateCountAllTeam**（2 方法）
- 0x45b05ec GetTag
- 0x45b0630 .ctor

**SkillTriggerActivateCountLaterHalf**（2 方法）
- 0x45b0638 GetTag
- 0x45b067c .ctor

**SkillTriggerActivateCountPhase**（2 方法）
- 0x45b0684 GetTag
- 0x45b06c8 .ctor

**SkillTriggerActivateHealSkillCount**（2 方法）
- 0x45b06d0 GetTag
- 0x45b0714 .ctor

**SkillTriggerActivateOtherSkillDetail**（1 方法）
- 0x45b071c .ctor

**SkillTriggerActivateSkillTagGroup**（2 方法）
- 0x45b0724 GetTag
- 0x45b0768 .ctor

**SkillTriggerAllCornerRandom**（2 方法）
- 0x45b0770 GetTag
- 0x45b07b4 .ctor

**SkillTriggerAllPhaseRandom**（1 方法）
- 0x45b07c4 .ctor

**SkillTriggerAlways**（2 方法）
- 0x45b07d4 GetTag
- 0x45b0818 .ctor

**SkillTriggerBadStart**（1 方法）
- 0x45b0820 .ctor

**SkillTriggerBase**（1 方法）
- 0x45b0828 .ctor

**SkillTriggerBaseGuts**（1 方法）
- 0x45b0830 .ctor

**SkillTriggerBasePower**（1 方法）
- 0x45b0838 .ctor

**SkillTriggerBaseSpeed**（1 方法）
- 0x45b0840 .ctor

**SkillTriggerBaseStamina**（1 方法）
- 0x45b0848 .ctor

**SkillTriggerBaseWiz**（1 方法）
- 0x45b0850 .ctor

**SkillTriggerBashinDiffBehind**（1 方法）
- 0x45b0858 .ctor

**SkillTriggerBashinDiffInfront**（1 方法）
- 0x45b0868 .ctor

**SkillTriggerBeBlocked**（1 方法）
- 0x45b0870 .ctor

**SkillTriggerBeBlockedAllContinueTime**（1 方法）
- 0x45b0878 .ctor

**SkillTriggerBeBlockedFront**（1 方法）
- 0x45b0880 .ctor

**SkillTriggerBeBlockedFrontContinueTime**（1 方法）
- 0x45b0888 .ctor

**SkillTriggerBeBlockedFrontHpEmpty**（1 方法）
- 0x45b0890 .ctor

**SkillTriggerBeBlockedFrontHpEmptyContinueTime**（1 方法）
- 0x45b0898 .ctor

**SkillTriggerBeBlockedSide**（1 方法）
- 0x45b08a0 .ctor

**SkillTriggerBeBlockedSideContinueTime**（1 方法）
- 0x45b08a8 .ctor

**SkillTriggerBuildInfo**（1 方法）
- 0x45b08b0 .ctor

**SkillTriggerChangeOrder**（1 方法）
- 0x45b08e0 .ctor

**SkillTriggerChangeOrderDownCorner**（2 方法）
- 0x45b08e8 GetTag
- 0x45b092c .ctor

**SkillTriggerChangeOrderDownFinalCornerAfter**（2 方法）
- 0x45b0934 GetTag
- 0x45b0978 .ctor

**SkillTriggerChangeOrderDownLastSpurt**（2 方法）
- 0x45b0980 GetTag
- 0x45b09c4 .ctor

**SkillTriggerChangeOrderDownPhaseEndAfter**（2 方法）
- 0x45b09cc GetTag
- 0x45b0a10 .ctor

**SkillTriggerChangeOrderDownPhaseMiddle**（2 方法）
- 0x45b0a18 GetTag
- 0x45b0a5c .ctor

**SkillTriggerChangeOrderOneTime**（1 方法）
- 0x45b0a64 .ctor

**SkillTriggerChangeOrderUpCorner**（2 方法）
- 0x45b0a6c GetTag
- 0x45b0ab0 .ctor

**SkillTriggerChangeOrderUpFinalCornerAfter**（2 方法）
- 0x45b0ab8 GetTag
- 0x45b0afc .ctor

**SkillTriggerChangeOrderUpLastSpurt**（2 方法）
- 0x45b0b04 GetTag
- 0x45b0b48 .ctor

**SkillTriggerChangeOrderUpPhaseEndAfter**（2 方法）
- 0x45b0b50 GetTag
- 0x45b0b94 .ctor

**SkillTriggerChangeOrderUpPhaseMiddle**（2 方法）
- 0x45b0b9c GetTag
- 0x45b0be0 .ctor

**SkillTriggerCompeteFightCount**（1 方法）
- 0x45b0be8 .ctor

**SkillTriggerCorner**（1 方法）
- 0x45b0bf0 .ctor

**SkillTriggerCornerRandom**（2 方法）
- 0x45b0bf8 GetTag
- 0x45b0c3c .ctor

**SkillTriggerCourseBasisDistance**（2 方法）
- 0x45b0c4c GetTag
- 0x45b0c90 .ctor

**SkillTriggerCourseCornerCount**（1 方法）
- 0x45b0c98 .ctor

**SkillTriggerCourseDistance**（1 方法）
- 0x45b0ca0 .ctor

**SkillTriggerCourseDistanceType**（2 方法）
- 0x45b0ca8 GetTag
- 0x45b0d10 .ctor

**SkillTriggerCourseRotation**（2 方法）
- 0x45b0d18 GetTag
- 0x45b0d5c .ctor

**SkillTriggerCreatorSimulate**（7 方法）
- 0x45b0d64 Parse2Context
- 0x45b0f40 Str2Operator
- 0x45b10c8 CreateTriggerTagList
- 0x45b1284 CreateTriggerTagList
- 0x45b157c CreateTriggerTagListForKeywordSet
- 0x45b1870 CreateTriggerTagListForKeyword
- 0x45b1a04 .ctor

**SkillTriggerCurrentSpeed**（1 方法）
- 0x45b1a0c .ctor

**SkillTriggerDistanceBase**（1 方法）
- 0x45b0c44 .ctor

**SkillTriggerDistanceDiffBehind**（1 方法）
- 0x45b1a14 .ctor

**SkillTriggerDistanceDiffInfront**（1 方法）
- 0x45b1a1c .ctor

**SkillTriggerDistanceDiffTop**（1 方法）
- 0x45b1a24 .ctor

**SkillTriggerDistanceDiffTopFloat**（1 方法）
- 0x45b1a2c .ctor

**SkillTriggerDistanceRateAfterRandom**（1 方法）
- 0x45b1a3c .ctor

**SkillTriggerDistanceSetBase**（1 方法）
- 0x45b07bc .ctor

**SkillTriggerDownSlopeRandom**（1 方法）
- 0x45b1a44 .ctor

**SkillTriggerExistCharaId**（1 方法）
- 0x45b1a54 .ctor

**SkillTriggerFinalCorner**（2 方法）
- 0x45b1a5c GetTag
- 0x45b1aa0 .ctor

**SkillTriggerFinalCornerLaterHalf**（2 方法）
- 0x45b1aa8 GetTag
- 0x45b1aec .ctor

**SkillTriggerFinalCornerRandom**（2 方法）
- 0x45b1af4 GetTag
- 0x45b1b38 .ctor

**SkillTriggerFinalGradeHigherCount**（1 方法）
- 0x45b1b40 .ctor

**SkillTriggerFinalGradeLowerCount**（1 方法）
- 0x45b1b48 .ctor

**SkillTriggerFurlong**（1 方法）
- 0x45b1b50 .ctor

**SkillTriggerFurlongRandom**（1 方法）
- 0x45b1b58 .ctor

**SkillTriggerGateNumber**（1 方法）
- 0x45b1b60 .ctor

**SkillTriggerGateNumberRate**（1 方法）
- 0x45b1b68 .ctor

**SkillTriggerGoodStart**（1 方法）
- 0x45b1b70 .ctor

**SkillTriggerGrade**（1 方法）
- 0x45b1b78 .ctor

**SkillTriggerGroundCondition**（2 方法）
- 0x45b1b80 GetTag
- 0x45b1bc4 .ctor

**SkillTriggerGroundType**（2 方法）
- 0x45b1bcc GetTag
- 0x45b1c3c .ctor

**SkillTriggerHorseBehindIn**（1 方法）
- 0x45b1c44 .ctor

**SkillTriggerHorseBehindNearLaneTime**（1 方法）
- 0x45b1c4c .ctor

**SkillTriggerHorseBehindNearLaneTimeParamSet**（1 方法）
- 0x45b1c54 .ctor

**SkillTriggerHorseBehindNearTime**（1 方法）
- 0x45b1c5c .ctor

**SkillTriggerHorseBehindOut**（1 方法）
- 0x45b1c64 .ctor

**SkillTriggerHorseDistanceDiffRate**（1 方法）
- 0x45b1c6c .ctor

**SkillTriggerHorseDistanceRate**（1 方法）
- 0x45b1c74 .ctor

**SkillTriggerHorseInfrontNearLaneTime**（1 方法）
- 0x45b1c7c .ctor

**SkillTriggerHorseInfrontNearTime**（1 方法）
- 0x45b1c84 .ctor

**SkillTriggerHorseRemainDistance**（1 方法）
- 0x45b1c8c .ctor

**SkillTriggerHorseViewerIdRemainDistance**（1 方法）
- 0x45b1c94 .ctor

**SkillTriggerHp**（1 方法）
- 0x45b1c9c .ctor

**SkillTriggerHpEmpty**（1 方法）
- 0x45b1ca4 .ctor

**SkillTriggerHpEmptyOneTime**（1 方法）
- 0x45b1cac .ctor

**SkillTriggerHpPer**（1 方法）
- 0x45b1cb4 .ctor

**SkillTriggerIsActivateAnySkill**（2 方法）
- 0x45b1cbc GetTag
- 0x45b1d00 .ctor

**SkillTriggerIsDirtGrade**（1 方法）
- 0x45b1d08 .ctor

**SkillTriggerIsLastSpurt**（2 方法）
- 0x45b1d10 GetTag
- 0x45b1d54 .ctor

**SkillTriggerIsRunningStyleCountMax**（1 方法）
- 0x45b1d5c .ctor

**SkillTriggerLanePer**（1 方法）
- 0x45b1d64 .ctor

**SkillTriggerLaneType**（1 方法）
- 0x45b1d6c .ctor

**SkillTriggerLastSpurt**（2 方法）
- 0x45b1d74 GetTag
- 0x45b1db8 .ctor

**SkillTriggerLastStraight**（2 方法）
- 0x45b1dc0 GetTag
- 0x45b1e04 .ctor

**SkillTriggerLastStraightOneTime**（2 方法）
- 0x45b1e0c GetTag
- 0x45b1e50 .ctor

**SkillTriggerLastStraightRandom**（2 方法）
- 0x45b1e58 GetTag
- 0x45b1e9c .ctor

**SkillTriggerMonth**（1 方法）
- 0x45b1ea4 .ctor

**SkillTriggerMotivation**（1 方法）
- 0x45b1eac .ctor

**SkillTriggerMoveLane**（1 方法）
- 0x45b1eb4 .ctor

**SkillTriggerNearAroundAccumulateTime**（1 方法）
- 0x45b1ebc .ctor

**SkillTriggerNearBehindHorseCount**（1 方法）
- 0x45b1ec4 .ctor

**SkillTriggerNearFrontHorseCount**（1 方法）
- 0x45b1ecc .ctor

**SkillTriggerNearHorseCount**（1 方法）
- 0x45b1ed4 .ctor

**SkillTriggerNull**（4 方法）
- 0x45b1edc get_IsActivated
- 0x45b1f34 Update
- 0x45b1f9c .ctor
- 0x45b1fa4 .cctor

**SkillTriggerOrder**（1 方法）
- 0x45b2004 .ctor

**SkillTriggerOrderFinalCornerEnd**（1 方法）
- 0x45b200c .ctor

**SkillTriggerOrderLastSpurt**（1 方法）
- 0x45b2014 .ctor

**SkillTriggerOrderRate**（1 方法）
- 0x45b201c .ctor

**SkillTriggerOrderRateFinalCornerEnd**（1 方法）
- 0x45b2024 .ctor

**SkillTriggerOrderRateInContinue**（1 方法）
- 0x45b202c .ctor

**SkillTriggerOrderRateLastSpurt**（1 方法）
- 0x45b2034 .ctor

**SkillTriggerOrderRateOutContinue**（1 方法）
- 0x45b203c .ctor

**SkillTriggerOtherCharacterActivateAdvantageSkill**（1 方法）
- 0x45b2044 .ctor

**SkillTriggerOtherHorseBehind**（1 方法）
- 0x45b204c .ctor

**SkillTriggerOvertake**（1 方法）
- 0x45b2054 .ctor

**SkillTriggerOvertakeTargetContinueTime**（1 方法）
- 0x45b205c .ctor

**SkillTriggerOvertakeTargetHaveNoOrderDownContinueTime**（1 方法）
- 0x45b2064 .ctor

**SkillTriggerOvertakeTargetHaveNoOrderUpContinueTime**（1 方法）
- 0x45b206c .ctor

**SkillTriggerParamBase**（1 方法）
- 0x45b05e4 .ctor

**SkillTriggerParamBaseFloat**（1 方法）
- 0x45b0860 .ctor

**SkillTriggerParamBaseInputFloat**（1 方法）
- 0x45b1a34 .ctor

**SkillTriggerPhase**（4 方法）
- 0x45b2074 GetTag
- 0x45b2150 GetTagList
- 0x45b23c4 .ctor
- 0x45b23cc .cctor

**SkillTriggerPhaseCornerRandom**（2 方法）
- 0x45b24c0 GetTagList
- 0x45b25f0 .ctor

**SkillTriggerPhaseFirstHalfRandom**（2 方法）
- 0x45b25f8 GetTag
- 0x45b2690 .ctor

**SkillTriggerPhaseFirstQuarterRandom**（2 方法）
- 0x45b2698 GetTag
- 0x45b2730 .ctor

**SkillTriggerPhaseLaterHalfRandom**（2 方法）
- 0x45b2738 GetTag
- 0x45b27d0 .ctor

**SkillTriggerPhaseLatterHalfCornerRandom**（1 方法）
- 0x45b27d8 .ctor

**SkillTriggerPhaseRandom**（2 方法）
- 0x45b07cc .ctor
- 0x45b27e0 GetTag

**SkillTriggerPopularity**（2 方法）
- 0x45b2878 GetTag
- 0x45b28bc .ctor

**SkillTriggerPopularityIconNum**（2 方法）
- 0x45b28c4 GetTag
- 0x45b2904 .ctor

**SkillTriggerPopularityRate**（2 方法）
- 0x45b290c GetTag
- 0x45b294c .ctor

**SkillTriggerPopularityTopIconNum**（2 方法）
- 0x45b2954 GetTag
- 0x45b2994 .ctor

**SkillTriggerPostNumber**（2 方法）
- 0x45b299c GetTag
- 0x45b29e0 .ctor

**SkillTriggerPostNumberRate**（2 方法）
- 0x45b29e8 GetTag
- 0x45b2a28 .ctor

**SkillTriggerRaceAccumulateTime**（1 方法）
- 0x45b2a30 .ctor

**SkillTriggerRaceAccumulateTimeRandom**（1 方法）
- 0x45b2a38 .ctor

**SkillTriggerRaceId**（1 方法）
- 0x45b2a40 .ctor

**SkillTriggerRaceTrackId**（2 方法）
- 0x45b2a48 GetTag
- 0x45b2a8c .ctor

**SkillTriggerRandomLot**（1 方法）
- 0x45b2a94 .ctor

**SkillTriggerRandomLotOtherActivate**（1 方法）
- 0x45b2a9c .ctor

**SkillTriggerRunningStyle**（2 方法）
- 0x45b2aa4 GetTag
- 0x45b2b14 .ctor

**SkillTriggerRunningStyleCount**（1 方法）
- 0x45b2b1c .ctor

**SkillTriggerRunningStyleCountOtherSelf**（1 方法）
- 0x45b2b24 .ctor

**SkillTriggerRunningStyleCountSame**（2 方法）
- 0x45b2b2c GetTag
- 0x45b2b70 .ctor

**SkillTriggerRunningStyleCountSameRate**（2 方法）
- 0x45b2b78 GetTag
- 0x45b2bb8 .ctor

**SkillTriggerRunningStyleEqualPopularityOne**（2 方法）
- 0x45b2bc0 GetTag
- 0x45b2c04 .ctor

**SkillTriggerRunningStyleTemptationCount**（1 方法）
- 0x45b2c0c .ctor

**SkillTriggerSameSkillHorseCount**（1 方法）
- 0x45b2c14 .ctor

**SkillTriggerSeason**（2 方法）
- 0x45b2c1c GetTag
- 0x45b2c60 .ctor

**SkillTriggerSlope**（1 方法）
- 0x45b2c68 .ctor

**SkillTriggerSlopeRandom**（1 方法）
- 0x45b1a4c .ctor

**SkillTriggerSpeedOrder**（1 方法）
- 0x45b2c70 .ctor

**SkillTriggerStraightFrontType**（2 方法）
- 0x45b2c78 GetTag
- 0x45b2cbc .ctor

**SkillTriggerStraightRandom**（2 方法）
- 0x45b2cc4 GetTag
- 0x45b2d08 .ctor

**SkillTriggerSurrounded**（1 方法）
- 0x45b2d10 .ctor

**SkillTriggerTemptation**（2 方法）
- 0x45b2d18 GetTag
- 0x45b2d5c .ctor

**SkillTriggerTemptationBehind**（1 方法）
- 0x45b2d64 .ctor

**SkillTriggerTemptationCount**（1 方法）
- 0x45b2d6c .ctor

**SkillTriggerTemptationInfront**（1 方法）
- 0x45b2d74 .ctor

**SkillTriggerTime**（1 方法）
- 0x45b2d7c .ctor

**SkillTriggerUpSlopeRandom**（1 方法）
- 0x45b2d84 .ctor

**SkillTriggerUsedParticularSkillId**（1 方法）
- 0x45b2d8c .ctor

**SkillTriggerVisibleHorse**（1 方法）
- 0x45b2d94 .ctor

**SkillTriggerWeather**（2 方法）
- 0x45b2d9c GetTag
- 0x45b2de0 .ctor

**SkillTriggerWhileInStraightRandom**（2 方法）
- 0x45b2de8 GetTag
- 0x45b2e2c .ctor

**TargetLaneStrategyBase**（5 方法）
- 0x3f9942c get_OwnerDistance
- 0x3f99510 get_OwnerLane
- 0x3f995f4 get_OwnerPhase
- 0x3f996d8 .ctor
- 0x3f99724 AddLaneByDirection

**TargetLaneStrategyOverTake**（10 方法）
- 0x3f99c6c .ctor
- 0x3f99d14 Search
- 0x3f9ab88 CalcInHorseRecursively
- 0x3f9ac10 CalcOutHorseRecursively
- 0x3f9ac98 CheckHorseExist
- 0x3f9aeac CalcLaneGapCoefByPhase
- 0x3f9af68 CalcLaneGapCoefBySkill
- 0x3f9b120 CheckEnableMoveLane
- 0x3f9b418 CalcInHorse
- 0x3f9b70c CalcOutHorse

**TeamResult**（9 方法）
- 0x3d02f00 get_team_id
- 0x3d02f08 set_team_id
- 0x3d02f10 get_team_score_num
- 0x3d02f18 set_team_score_num
- 0x3d02f20 get_team_score_array
- 0x3d02f28 set_team_score_array
- 0x3d02f30 get_team_total_score
- 0x3d02f38 set_team_total_score
- 0x3d02f40 .ctor

**TeamScoreCalculator**（3 方法）
- 0x3d02f48 get_ScoreList
- 0x3d02f50 set_ScoreList
- 0x3d02f58 .ctor

**YamlLoadHelper**（1 方法）
- 0x4c5a508 Hex2Int

**RoomRaceType>>**（3 方法）
- 0x206c77c MoveNext
- 0x206c8cc get_Current
- 0x206c8d8 Dispose

**HorsePhase, float>**（1 方法）
- 0x29fc92c Clear

**RoomRaceType>>**（4 方法）
- 0x2a561a4 get_Count
- 0x2a565bc Clear
- 0x2a569b0 GetEnumerator
- 0x2a57d8c Remove

**RoomRaceType>>**（2 方法）
- 0x1c28004 get_Key
- 0x1c2800c get_Value

**List<SingleModeRaceReserveTurnEntity>**（1 方法）
- 0x2d58ba0 FindLast

**DegreeType, List<SingleModeRaceReserveTurnEntity>>**（3 方法）
- 0x212ce60 MoveNext
- 0x212ce9c Dispose
- 0x212ced8 get_Current

**Enumerable**（11 方法）
- 0x18a99f8 Any<KeyValuePair<int, DialogSingleModeRaceListItem>>
- 0x19e4fe4 OrderBy<<>f__AnonymousType0<WorkSkillData.AcquiredSkill, Mas
- 0x19e5058 OrderBy<DialogSingleModeRaceListItem, RaceDefine.Grade>
- 0x19e588c OrderByDescending<ValueTuple<int, DialogSingleModeRaceListIt
- 0x19ee144 Select<DialogSingleModeRaceListItem, ValueTuple<int, DialogS
- 0x19eff10 Select<<>f__AnonymousType0<WorkSkillData.AcquiredSkill, Mast
- 0x19f3090 SelectMany<List<SingleModeRaceReserveTurnEntity>, SingleMode
- 0x19f50a8 SingleOrDefault<IGrouping<int, WorkSkillData.AcquiredSkill>>
- 0x19f68c4 ThenByDescending<ValueTuple<int, DialogSingleModeRaceListIte
- 0x19f821c ToDictionary<IGrouping<RaceDefine.Grade, MasterSingleModePro
- 0x19f8230 ToDictionary<IGrouping<int, MasterSingleModeTurn.SingleModeT

## 网络端点/URL（stringliteral 全扫）

命中 37 条：

- `com.buma.appiconchanger.BUMA_AppIconChanger` @ 0x7B4A2B0
- `com.buma.appiconchanger.UmamusumeActivityAlias2` @ 0x7B4A2B8
- `com.buma.appiconchanger.UmamusumeActivityAlias3` @ 0x7B4A2C0
- `http` @ 0x7B4C6E0
- `http:` @ 0x7B4C6E8
- `http://localhost/` @ 0x7B4C6F0
- `http://schemas.microsoft.com/clr/assem/` @ 0x7B4C6F8
- `http://schemas.microsoft.com/clr/ns/` @ 0x7B4C700
- `http://schemas.microsoft.com/clr/nsassem/` @ 0x7B4C708
- `http://twitter.com/intent/tweet?text=` @ 0x7B4C710
- `https` @ 0x7B4C718
- `https:` @ 0x7B4C720
- `https://` @ 0x7B4C728
- `https://appleid.apple.com/auth/authorize?client_id=jp.co.cygames.umamusume.serviceID&redirect_uri=ht` @ 0x7B4C730
- `https://asset-dev11-gallop.cygames.jp/dl/vertical/` @ 0x7B4C738
- `https://beian.miit.gov.cn/` @ 0x7B4C740
- `https://game.bilibili.com/sdk/aihelp/` @ 0x7B4C748
- `https://google.com` @ 0x7B4C750
- `https://l1-bak-prod-bili-gs-uma.bilibiligame.net` @ 0x7B4C758
- `https://l1-prod-bili-gs-uma.bilibiligame.net` @ 0x7B4C760
- `https://l2-prod-bili-gs-uma.bilibiligame.net` @ 0x7B4C768
- `https://le1-prod-bili-gs-uma.bilibiligame.net` @ 0x7B4C770
- `https://support.umamusume.jp/faq` @ 0x7B4C778
- `https://support.umamusume.jp/feedback` @ 0x7B4C780
- `https://umamusume.jp/tb_act/` @ 0x7B4C788
- `https://xxxxxxxxxx/` @ 0x7B4C790
- `https://xxxxxxxxxx/dl/vertical/` @ 0x7B4C798
- `jp.co.cygames.androidroot.CheckApp` @ 0x7B4DD68
- `jp.co.cygames.emulatordetector.AndroidEmulatorDetectCallback` @ 0x7B4DD70
- `jp.co.cygames.emulatordetector.AndroidEmulatorDetectorWrapper` @ 0x7B4DD78
- `jp.co.cygames.nativetask.NativePlugin.NativePlugin` @ 0x7B4DD80
- `jp.co.cygames.signatureplugin.SignaturePlugin` @ 0x7B4DD88
- `jp.co.cygames.umamusume.SavePictureFile` @ 0x7B4DD90
- `jp.co.cygames.umamusume_activity.RequestPermissionListener` @ 0x7B4DD98
- `jp.co.cygames.umamusume_activity.UmamusumeActivity` @ 0x7B4DDA0
- `jp.co.cygames.urlscheme.IntentReceiveActivity` @ 0x7B4DDA8
- `wss` @ 0x7B564A8

## ObscuredInt/Bool 解密静态扫描

EOR⊕LDRB 模式命中：310 处（解密函数候选）
- 0x1b0cdf4 所在函数 0x1b01b84: System.Array.InternalEnumerator<KeyValuePair<ValueTuple<object, object, boo
- 0x1b2f040 所在函数 0x1b24074: System.Tuple<object, object, int, int>$$System.ITupleInternal.ToString
- 0x1be7638 所在函数 0x1be7620: CriWare.CriAtomListener$$set_isActive
- 0x1c2ceb8 所在函数 0x1c289bc: System.Collections.Generic.KeyValuePair<float, object>$$ToString
- 0x1cc1664 所在函数 0x1cc164c: System.Nullable<ArraySegment<byte>>$$Equals
- 0x1cc1b7c 所在函数 0x1cc1b50: System.Nullable<ValueTuple<Int32Enum, int>>$$Equals
- 0x1cc2008 所在函数 0x1cc1fdc: System.Nullable<ValueTuple<Int32Enum, Int32Enum>>$$Equals
- 0x1cc2480 所在函数 0x1cc2468: System.Nullable<ValueTuple<object, int>>$$Equals
- 0x1cc295c 所在函数 0x1cc2944: System.Nullable<ValueTuple<object, object>>$$Equals
- 0x1cc2e68 所在函数 0x1cc2e3c: System.Nullable<AudioPlayback>$$Equals
- 0x1cc3404 所在函数 0x1cc33dc: System.Nullable<bool>$$Equals
- 0x1cc37cc 所在函数 0x1cc37b4: System.Nullable<Bounds>$$Equals
- 0x1cc3c04 所在函数 0x1cc3bdc: System.Nullable<byte>$$Equals
- 0x1cc3fa8 所在函数 0x1cc3f94: System.Nullable<ByteEnum>$$Equals
- 0x1cc4460 所在函数 0x1cc443c: System.Nullable<char>$$Equals
- 0x1cc4840 所在函数 0x1cc4814: System.Nullable<CircleSearchParam>$$Equals
- 0x1cc4e1c 所在函数 0x1cc4e00: System.Nullable<Color>$$Equals
- 0x1cc5228 所在函数 0x1cc5200: System.Nullable<Color32>$$Equals
- 0x1cc56c4 所在函数 0x1cc569c: System.Nullable<DateTime>$$Equals
- 0x1cc5a80 所在函数 0x1cc5a68: System.Nullable<DateTimeOffset>$$Equals
- 0x1cc5e9c 所在函数 0x1cc5e84: System.Nullable<Decimal>$$Equals
- 0x1cc62b8 所在函数 0x1cc6290: System.Nullable<double>$$Equals
- 0x1cc6674 所在函数 0x1cc664c: System.Nullable<GCHandle>$$Equals
- 0x1cc6aac 所在函数 0x1cc6a80: System.Nullable<GlobalDynamicResolutionSettings>$$Equals
- 0x1cc7030 所在函数 0x1cc7018: System.Nullable<Guid>$$Equals
- 0x1cc743c 所在函数 0x1cc7418: System.Nullable<short>$$Equals
- 0x1cc77e4 所在函数 0x1cc77bc: System.Nullable<int>$$Equals
- 0x1cc7b88 所在函数 0x1cc7b74: System.Nullable<Int32Enum>$$Equals
- 0x1cc804c 所在函数 0x1cc8024: System.Nullable<long>$$Equals
- 0x1cc8408 所在函数 0x1cc81b4: System.Nullable<long>$$Unbox
- 0x1d0b438 所在函数 0x1cfe4b8: Gallop.IconLongTapInfoPopBase<CharaEffectIcon>$$.ctor
- 0x1d29f38 所在函数 0x1d262b0: UnityEngine.Rendering.Universal.UniversalRenderPipeline.Profiling.Pipeline.
- 0x1d6f0f0 所在函数 0x1d57e10: System.Collections.Generic.Dictionary.ValueCollection<Int32Enum, Vector3>$$
- 0x1e10a08 所在函数 0x1e108d4: CriWare.CriWareDecrypter$$Initialize
- 0x1e17c68 所在函数 0x1e17bc8: CriWare.CriMana.Detail.RendererResourceAndroidH264Rgb$$IsSuitable
- 0x1e2d040 所在函数 0x1e2cf9c: System.Linq.OrderedEnumerable<ValueTuple<object, object, object, object>, D
- 0x1e4522c 所在函数 0x1e44004: UnityEngine.Rendering.DebugUI.Table.Row$$.ctor
- 0x1e6f0c0 所在函数 0x1e6f028: ZXing.QrCode.Internal.MatrixUtil$$calculateBCHCode
- 0x1e77f90 所在函数 0x1e77c20: ZXing.OneD.PlesseyWriter$$encode
- 0x1e926a0 所在函数 0x1e92630: UnityEngine.Rendering.RTHandleSystem$$SetHardwareDynamicResolutionState

## SingleMode 相关类族规模统计

SingleMode 相关符号：35498 个
## StandaloneSimulator 全函数表（比赛模拟器，773 方法）

- 0x1ba0004 EventHandler<RaceEventCallbackHorse1>$$get_HorseCount
- 0x1ba0004 EventHandler<RaceEventCallbackHorse1Values>$$get_HorseCount
- 0x1ba0004 EventHandler<object>$$get_HorseCount
- 0x1ba005c EventHandler<RaceEventCallbackHorse1>$$.ctor
- 0x1ba005c EventHandler<RaceEventCallbackHorse1Values>$$.ctor
- 0x1ba005c EventHandler<object>$$.ctor
- 0x1ba00d8 EventHandler<RaceEventCallbackHorse1>$$Add
- 0x1ba00d8 EventHandler<RaceEventCallbackHorse1Values>$$Add
- 0x1ba00d8 EventHandler<object>$$Add
- 0x1ba0154 EventHandler<RaceEventCallbackHorse1>$$IsExist
- 0x1ba0154 EventHandler<RaceEventCallbackHorse1Values>$$IsExist
- 0x1ba0154 EventHandler<object>$$IsExist
- 0x1ba017c EventHandler<RaceEventCallbackHorse1>$$Remove
- 0x1ba017c EventHandler<RaceEventCallbackHorse1Values>$$Remove
- 0x1ba017c EventHandler<object>$$Remove
- 0x1ba01f8 EventHandler<RaceEventCallbackHorse1>$$GetHorse
- 0x1ba01f8 EventHandler<RaceEventCallbackHorse1Values>$$GetHorse
- 0x1ba01f8 EventHandler<object>$$GetHorse
- 0x1ba0214 EventHandler<RaceEventCallbackHorse1>$$CheckEvent
- 0x1ba0214 EventHandler<RaceEventCallbackHorse1Values>$$CheckEvent
- 0x1ba0214 EventHandler<object>$$CheckEvent
- 0x1ba0218 EventHandler<RaceEventCallbackHorse1>$$InitialEvent
- 0x1ba0218 EventHandler<RaceEventCallbackHorse1Values>$$InitialEvent
- 0x1ba0218 EventHandler<object>$$InitialEvent
- 0x1ba021c EventHandler<RaceEventCallbackHorse1>$$Release
- 0x1ba021c EventHandler<RaceEventCallbackHorse1Values>$$Release
- 0x1ba021c EventHandler<object>$$Release
- 0x2e6b20c HorseScore$$get_score_array
- 0x2e6b214 HorseScore$$set_score_array
- 0x2e6b21c HorseScore$$.ctor
- 0x2e6b224 HorseScoreCalculator$$.ctor
- 0x2e6b22c HorseSecureLeadCalculatorNull$$get_AddSpeedValue
- 0x2e6b234 HorseSecureLeadCalculatorNull$$GetAndResetConsumeStaminaValue
- 0x2e6b340 HorseSecureLeadCalculatorNull$$UpdateStates
- 0x2e6b468 HorseSecureLeadCalculatorNull$$.ctor
- 0x2e6b470 HorseSlopeCalculator$$ClampEulerX2SlopeAngle
- 0x2e6b5d0 HorseSlopeCalculator$$SlopePer2SlopeType
- 0x2e6b6f8 HorseSlopeCalculator$$CalcUpSlopeAddSpeed
- 0x2e6b8d4 HorseSlopeCalculator$$CalcDownSlopeAddSpeed
- 0x2e6ba7c HorseSlopeCalculator$$CalcDownSlopeAccelStartPer
- 0x2e6baf8 HorseSlopeCalculator$$CalcDownSlopeAccelEndPer
- 0x2e6bb50 HorseStaminaKeepCalculatorNull$$get_IsStaminaKeepState
- 0x2e6bc60 HorseStaminaKeepCalculatorNull$$UpdateStates
- 0x2e6bcc4 HorseStaminaKeepCalculatorNull$$.ctor
- 0x2e6bccc HorseStaminaLimitBreakBuffCalculatorNull$$get_TargetSpeed
- 0x2e6bd20 HorseStaminaLimitBreakBuffCalculatorNull$$UpdateStaminaLimitBreakBuff
- 0x2e6bd84 HorseStaminaLimitBreakBuffCalculatorNull$$.ctor
- 0x2e6bd8c HorseTargetLaneCalculatorNull$$get_TargetLane
- 0x2e6be6c HorseTargetLaneCalculatorNull$$get_IsForceCheckNextLaneOneTime
- 0x2e6be74 HorseTargetLaneCalculatorNull$$set_IsForceCheckNextLaneOneTime
- 0x2e6be80 HorseTargetLaneCalculatorNull$$get_IsUseExtraMove
- 0x2e6be88 HorseTargetLaneCalculatorNull$$get_ExtraMoveLane
- 0x2e6be90 HorseTargetLaneCalculatorNull$$.ctor
- 0x2e6bebc HorseTargetLaneCalculatorNull$$Update
- 0x2e6bf20 HorseTargetLaneCalculatorNull$$IsTargetLaneFixed
- 0x2e6c4c8 HorseTargetSpeedCalculatorNull$$.ctor
- 0x2e6c4d0 HorseTargetSpeedCalculatorNull$$get_BaseTargetSpeed
- 0x2e6c524 HorseTargetSpeedCalculatorNull$$get_TargetSpeed
- 0x2e6c578 HorseTargetSpeedCalculatorNull$$Update
- 0x2e6ca7c HorseTeamInfo$$get_TeamId
- 0x2e6ca84 HorseTeamInfo$$set_TeamId
- 0x2e6ca8c HorseTeamInfo$$get_TeamMemberArray
- 0x2e6ca94 HorseTeamInfo$$set_TeamMemberArray
- 0x2e6ca9c HorseTeamInfo$$get_ScoreList
- 0x2e6cbe0 HorseTeamInfo$$.ctor
- 0x2e6cc64 HorseTemptationCalculatorNull$$LotTemptationStartEnable
- 0x2e6cd5c HorseTemptationCalculatorNull$$get_Mode
- 0x2e6ce68 HorseTemptationCalculatorNull$$get_IsTemptation
- 0x2e6cebc HorseTemptationCalculatorNull$$get_TemptationCount
- 0x2e6cfc8 HorseTemptationCalculatorNull$$get_IsTemptationStartEnable
- 0x2e6d01c HorseTemptationCalculatorNull$$Update
- 0x2e6d080 HorseTemptationCalculatorNull$$SetForceEndTimeBySkill
- 0x2e6d0e4 HorseTemptationCalculatorNull$$.ctor
- 0x2e6d0ec HorseVisibleCalculator$$get_VisibleHorses
- 0x2e6d0f4 HorseVisibleCalculator$$set_VisibleHorses
- 0x2e6d0fc HorseVisibleCalculator$$get_VisibleHorseCount
- 0x2e6d104 HorseVisibleCalculator$$set_VisibleHorseCount
- 0x2e6d10c HorseVisibleCalculator$$.ctor
- 0x2e6d17c HorseVisibleCalculator$$CheckVisible
- 0x2e6d344 HorseVisibleCalculator$$IsVisible
- 0x2e6d3e4 HorseVisibleCalculator$$Clear
- 0x2e6d540 HorseVisibleCalculator$$CalcVisibleLaneDistance
- 0x32c8ee0 SkillAbilityValueLevelCalculator.<>c__DisplayClass1_0$$.ctor
- 0x32c8ee8 SkillAbilityValueLevelCalculator.<>c__DisplayClass1_0$$<GetLevelCoef>b__0
- 0x34525ac RaceSimulateDataHeader.<>c$$.cctor
- 0x345260c RaceSimulateDataHeader.<>c$$.ctor
- 0x3452614 RaceSimulateDataHeader.<>c$$<Serialize>b__10_0
- 0x35cc10c HorseOrderCalculator.<>c$$.cctor
- 0x35cc16c HorseOrderCalculator.<>c$$.ctor
- 0x35cc174 HorseOrderCalculator.<>c$$<SortCurOrder>b__3_0
- 0x35cc2dc HorseParameterOrderCalculator.<>c$$.cctor
- 0x35cc33c HorseParameterOrderCalculator.<>c$$.ctor
- 0x35cc344 HorseParameterOrderCalculator.<>c$$<CalcGutsOrder>b__0_0
- 0x35cc3f0 HorseParameterOrderCalculator.<>c$$<CalcGutsOrder>b__0_1
- 0x35cc4ac HorseParameterOrderCalculator.<>c$$<CalcWizOrder>b__1_0
- 0x35cc558 HorseParameterOrderCalculator.<>c$$<CalcWizOrder>b__1_1
- 0x35cc614 HorseParameterOrderCalculator.<>c__DisplayClass2_0$$.ctor
- 0x35cc61c HorseParameterOrderCalculator.<>c__DisplayClass2_0$$<ApplyOrder>b__0
- 0x35ef700 ScoreBonusData$$get_score_bonus_id
- 0x35ef708 ScoreBonusData$$set_score_bonus_id
- 0x35ef710 ScoreBonusData$$get_bonus_score
- 0x35ef718 ScoreBonusData$$set_bonus_score
- 0x35ef720 ScoreBonusData$$get_BonusName
- 0x35ef7c4 ScoreBonusData$$.ctor
- 0x35ef7f8 ScoreBonusData$$.ctor
- 0x35ef830 ScoreBonusData$$.ctor
- 0x35ef87c ScoreData$$get_raw_score_id
- 0x35ef884 ScoreData$$set_raw_score_id
- 0x35ef88c ScoreData$$get_num
- 0x35ef894 ScoreData$$set_num
- 0x35ef89c ScoreData$$get_score
- 0x35ef8a4 ScoreData$$set_score
- 0x35ef8ac ScoreData$$get_bonus_num
- 0x35ef8b4 ScoreData$$set_bonus_num
- 0x35ef8bc ScoreData$$get_bonus_array
- 0x35ef8c4 ScoreData$$set_bonus_array
- 0x35ef8cc ScoreData$$.ctor
- 0x35ef8f0 ScoreData$$.ctor
- 0x35efa50 ScoreData$$.ctor
- 0x35efac0 ScoreData$$.ctor
- 0x35efb7c ScoreData$$Add
- 0x35efbe8 ScoreData$$AddArray
- 0x35efcdc ScoreData$$ApplyBonus
- 0x35efd44 ScoreData$$SumAllBonus
- 0x3745148 ScoreData.<>c$$.cctor
- 0x37451a8 ScoreData.<>c$$.ctor
- 0x37451b0 ScoreData.<>c$$<SumAllBonus>b__27_0
- 0x39cea60 RaceParameter$$get_RawSpeed
- 0x39cea68 RaceParameter$$set_RawSpeed
- 0x39cea70 RaceParameter$$get_RawStamina
- 0x39cea78 RaceParameter$$set_RawStamina
- 0x39cea80 RaceParameter$$get_RawPow
- 0x39cea88 RaceParameter$$set_RawPow
- 0x39cea90 RaceParameter$$get_RawGuts
- 0x39cea98 RaceParameter$$set_RawGuts
- 0x39ceaa0 RaceParameter$$get_RawWiz
- 0x39ceaa8 RaceParameter$$set_RawWiz
- 0x39ceab0 RaceParameter$$get_BaseSpeed
- 0x39ceab8 RaceParameter$$set_BaseSpeed
- 0x39ceac0 RaceParameter$$get_BaseStamina
- 0x39ceac8 RaceParameter$$set_BaseStamina
- 0x39cead0 RaceParameter$$get_BasePow
- 0x39cead8 RaceParameter$$set_BasePow
- 0x39ceae0 RaceParameter$$get_BaseGuts
- 0x39ceae8 RaceParameter$$set_BaseGuts
- 0x39ceaf0 RaceParameter$$get_BaseWiz
- 0x39ceaf8 RaceParameter$$set_BaseWiz
- 0x39ceb00 RaceParameter$$get_Motivation
- 0x39ceb08 RaceParameter$$set_Motivation
- 0x39ceb10 RaceParameter$$get_MotivationCoef
- 0x39ceb18 RaceParameter$$set_MotivationCoef
- 0x39ceb20 RaceParameter$$.ctor
- 0x39cec9c RaceParameter$$AdjustRawStatus
- 0x39ced1c RaceParameter$$GetTeamRankStatusBonus
- 0x39ced90 RaceParameter$$GetMotivationCoef
- 0x39cef18 RaceParameter$$AdjustByMotivation
- 0x39cefe8 RacePhaseCalculator$$get_PhaseMiddleStartDistance
- 0x39ceff0 RacePhaseCalculator$$set_PhaseMiddleStartDistance
- 0x39ceff8 RacePhaseCalculator$$get_PhaseEndStartDistance
- 0x39cf000 RacePhaseCalculator$$set_PhaseEndStartDistance
- 0x39cf008 RacePhaseCalculator$$get_PhaseLastStartDistance
- 0x39cf010 RacePhaseCalculator$$set_PhaseLastStartDistance
- 0x39cf018 RacePhaseCalculator$$Init
- 0x39cf0bc RacePhaseCalculator$$GetPhaseByDistance
- 0x39cf174 RacePhaseCalculator$$GetPhaseDistance
- 0x39cf264 RacePhaseCalculator$$.ctor
- 0x39d3414 RaceRandom$$.ctor
- 0x39d347c RaceRandom$$.ctor
- 0x39d34f4 RaceRandom$$GetRandom
- 0x39d358c RaceRandom$$GetRandom
- 0x39d35f4 RaceRandom$$GetRandom
- 0x39d373c RaceRandom$$GetRandom
- 0x3b1e23c CourseEventParam.<>c$$.cctor
- 0x3b1e29c CourseEventParam.<>c$$.ctor
- 0x3b1e2a4 CourseEventParam.<>c$$<InitCourseEvent>b__31_0
- 0x3b1e2e0 CourseEventParam.<>c$$<_CacheEvent>b__32_0
- 0x3b1e300 CourseEventParam.<>c$$<_CacheEvent>b__32_1
- 0x3b1e320 CourseEventParam.<>c$$<_CacheEvent>b__32_2
- 0x3b1e340 CourseEventParam.<>c$$<_CacheFirstMoveLanePoint>b__33_0
- 0x3b1e360 CourseEventParam.<>c__DisplayClass35_0$$.ctor
- 0x3b1e368 CourseEventParam.<>c__DisplayClass35_0$$<_AddCourseEvent>b__0
- 0x3b1e378 CourseEventParam.<>c__DisplayClass47_0$$.ctor
- 0x3b1e380 CourseEventParam.<>c__DisplayClass47_0$$<CacheFirstBgmControl>b__0
- 0x3b1e3a4 CourseEventParam.<>c__DisplayClass48_0$$.ctor
- 0x3b1e3ac CourseEventParam.<>c__DisplayClass48_0$$<CacheSecondBgmControl>b__0
- 0x3bc12b4 RaceSimulateData$$get_Header
- 0x3bc12bc RaceSimulateData$$set_Header
- 0x3bc12c4 RaceSimulateData$$get_FrameDataList
- 0x3bc131c RaceSimulateData$$.ctor
- 0x3bc1404 RaceSimulateData$$Deserialize
- 0x3bc14a8 RaceSimulateData$$GetHorseDataNum
- 0x3bc1508 RaceSimulateData$$GetHorseResultDataArray
- 0x3bc1560 RaceSimulateData$$GetHorseResultData
- 0x3bc15f4 RaceSimulateData$$GetDistanceDiffMax
- 0x3bc164c RaceSimulateData$$GetStartDelayTime
- 0x3bc16d4 RaceSimulateHorseResultData$$GetStartDelayTime
- 0x3bc172c RaceSimulateData$$GetGutsOrder
- 0x3bc17b4 RaceSimulateHorseResultData$$GetGutsOrder
- 0x3bc180c RaceSimulateData$$GetWizOrder
- 0x3bc1894 RaceSimulateHorseResultData$$GetWizOrder
- 0x3bc18ec RaceSimulateData$$GetResult
- 0x3bc19a8 RaceSimulateHorseResultData$$GetResult
- 0x3bc1a54 RaceSimulateData$$GetResult
- 0x3bc1b24 RaceSimulateData$$GetLastSpurtStartDistance
- 0x3bc1bac RaceSimulateHorseResultData$$GetLastSpurtStartDistance
- 0x3bc1c04 RaceSimulateData$$GetDefeat
- 0x3bc1c8c RaceSimulateHorseResultData$$GetDefeat
- 0x3bc1ce4 RaceSimulateData$$GetLastFrameTime
- 0x3bc1d94 RaceSimulateData$$GetLastFrameDistance
- 0x3bc1e84 RaceSimulateData$$GetFrameData
- 0x3bc1f48 RaceSimulateData$$GetFrameDataIndex
- 0x3bc20e8 RaceSimulateData$$GetTimeByDistance
- 0x3bc22d0 RaceSimulateData$$GetFirstReachedTimeByDistance
- 0x3bc2504 RaceSimulateData$$GetDistance
- 0x3bc26a8 RaceSimulateData$$CalcFrameDataCache
- 0x3bc274c RaceSimulateData$$GetHorseFrameDataFromCache
- 0x3bc2830 RaceSimulateData$$GetDistanceFormCache
- 0x3bc29b4 RaceSimulateData$$GetLanePositionFromCache
- 0x3bc2b38 RaceSimulateData$$ResetDistanceIndex
- 0x3bc2b9c RaceSimulateData$$CopyEventData
- 0x3bc2c60 RaceSimulateData$$GetEventOriginal
- 0x3bc2cb8 RaceSimulateData$$AddEvent
- 0x3bc2de4 RaceSimulateEventData$$.ctor
- 0x3bc2dec RaceSimulateData$$DeserializeHeader
- 0x3bc2f10 RaceSimulateData$$Deserialize_Ver20200303_OrNewer
- 0x3bc33fc RaceSimulateData$$DeserializeHeader
- 0x3bc3460 RaceSimulateDataHeader$$.ctor
- 0x3bc349c RaceSimulateFrameData$$.ctor
- 0x3bc34f4 RaceSimulateHorseResultData$$.ctor
- 0x3bc353c RaceSimulateEventData$$Deserialize
- 0x3bc35d4 RaceSimulateDataHeader$$.ctor
- 0x3bc360c RaceSimulateDataHeader$$Deserialize
- 0x3bc36c8 RaceSimulateDataHeader$$Serialize
- 0x3bc3968 RaceSimulateEventData$$IntArray2Bytes
- 0x3bc3ac4 RaceSimulateEventData$$ToStr
- 0x3bc3c74 RaceSimulateEventData$$_Deserialize_Ver20200406_OrNewer
- 0x3bc47fc RaceSimulateFrameData$$.ctor
- 0x3bc4838 RaceSimulateFrameData$$Deserialize
- 0x3bc48fc RaceSimulateFrameData$$Deserialize_Ver20200406_OrNewer
- 0x3bc4ae0 RaceSimulateHorseFrameData$$.ctor
- 0x3bc4b28 RaceSimulateHorseFrameData$$Deserialize
- 0x3bc4be4 RaceSimulateHorseFrameData$$CalcSize
- 0x3bc4c28 RaceSimulateHorseFrameData$$Deserialize_Ver20201027_OrNewer
- 0x3bc4d38 RaceSimulateHorseFrameData$$Deserialize_Ver20200406_OrNewer
- 0x3bc4e58 RaceSimulateHorseResultData$$.ctor
- 0x3bc4f08 RaceSimulateHorseResultData$$SetLastSpurtStartDistance
- 0x3bc4f74 RaceSimulateHorseResultData$$SetRunningStyle
- 0x3bc4fd4 RaceSimulateHorseResultData$$SetDefeat
- 0x3bc5034 RaceSimulateHorseResultData$$Deserialize
- 0x3bc50c4 RaceSimulateHorseResultData$$GetRunningStyle
- 0x3bc511c RaceSimulateHorseResultData$$CalcSize
- 0x3bc5160 RaceSimulateHorseResultData$$Deserialize_Ver20200406_OrNewer
- 0x3d02f00 TeamResult$$get_team_id
- 0x3d02f08 TeamResult$$set_team_id
- 0x3d02f10 TeamResult$$get_team_score_num
- 0x3d02f18 TeamResult$$set_team_score_num
- 0x3d02f20 TeamResult$$get_team_score_array
- 0x3d02f28 TeamResult$$set_team_score_array
- 0x3d02f30 TeamResult$$get_team_total_score
- 0x3d02f38 TeamResult$$set_team_total_score
- 0x3d02f40 TeamResult$$.ctor
- 0x3d02f48 TeamScoreCalculator$$get_ScoreList
- 0x3d02f50 TeamScoreCalculator$$set_ScoreList
- 0x3d02f58 TeamScoreCalculator$$.ctor
- 0x3dea638 EventHandlerHorse1Values$$.ctor
- 0x3dea810 EventHandlerHorse1Values$$CallbackExec
- 0x3dead38 EventHandlerHorse1$$.ctor
- 0x3deaf7c EventHandlerHorse1$$CallbackExec
- 0x3f9942c TargetLaneStrategyBase$$get_OwnerDistance
- 0x3f99510 TargetLaneStrategyBase$$get_OwnerLane
- 0x3f995f4 TargetLaneStrategyBase$$get_OwnerPhase
- 0x3f996d8 TargetLaneStrategyBase$$.ctor
- 0x3f99724 TargetLaneStrategyBase$$AddLaneByDirection
- 0x3f99c6c TargetLaneStrategyOverTake$$.ctor
- 0x3f99d14 TargetLaneStrategyOverTake$$Search
- 0x3f9ab88 TargetLaneStrategyOverTake$$CalcInHorseRecursively
- 0x3f9ac10 TargetLaneStrategyOverTake$$CalcOutHorseRecursively
- 0x3f9ac98 TargetLaneStrategyOverTake$$CheckHorseExist
- 0x3f9aeac TargetLaneStrategyOverTake$$CalcLaneGapCoefByPhase
- 0x3f9af68 TargetLaneStrategyOverTake$$CalcLaneGapCoefBySkill
- 0x3f9b120 TargetLaneStrategyOverTake$$CheckEnableMoveLane
- 0x3f9b418 TargetLaneStrategyOverTake$$CalcInHorse
- 0x3f9b70c TargetLaneStrategyOverTake$$CalcOutHorse
- 0x447b684 RaceEventCallbackHorse1$$.ctor
- 0x447b6e4 RaceEventCallbackHorse1$$Invoke
- 0x447ba78 RaceEventCallbackHorse1$$BeginInvoke
- 0x447bb10 RaceEventCallbackHorse1$$EndInvoke
- 0x447bb1c RaceEventCallbackHorse1Values$$.ctor
- 0x447bb7c RaceEventCallbackHorse1Values$$Invoke
- 0x447bf34 RaceEventCallbackHorse1Values$$BeginInvoke
- 0x447bfd0 RaceEventCallbackHorse1Values$$EndInvoke
- 0x447cdf4 RaceEventManager$$get_IsInitialEvent
- 0x447cdfc RaceEventManager$$set_IsInitialEvent
- 0x447ce08 RaceEventManager$$InitProcess
- 0x447d0ac RaceEventManager$$_CheckUpdate
- 0x447d34c RaceEventManager$$Release
- 0x447d65c RaceEventManager$$.ctor
- 0x447d870 RaceEventManager$$IsExist
- 0x447d95c RaceEventManager$$IsExist
- 0x447da48 RaceEventManager$$Add
- 0x447db28 RaceEventManager$$Add
- 0x447dc08 RaceEventManager$$Remove
- 0x447dce8 RaceEventManager$$Remove
- 0x447ddc8 RaceEventManager$$Update
- 0x45a59dc SkillAbilityValueLevelCalculator$$ApplyLevelToValue
- 0x45a5a74 SkillAbilityValueLevelCalculator$$GetLevelCoef
- 0x45a5c6c SkillAbilityValueLevelCalculator$$ApplyLevelCoefToValue
- 0x45a6d74 SkillDetail$$.ctor
- 0x45a77c4 SkillDetail$$get_SkillId
- 0x45a782c SkillDetail$$get_SkillLevel
- 0x45a7834 SkillDetail$$set_SkillLevel
- 0x45a783c SkillDetail$$get_IsDebuff
- 0x45a7894 SkillDetail$$set_IsDebuff
- 0x45a78f8 SkillDetail$$get_Category
- 0x45a7900 SkillDetail$$set_Category
- 0x45a7908 SkillDetail$$get_Abilities
- 0x45a7910 SkillDetail$$set_Abilities
- 0x45a7918 SkillDetail$$get_SkillMaster
- 0x45a7920 SkillDetail$$get_ActivateEffectName
- 0x45a7928 SkillDetail$$set_ActivateEffectName
- 0x45a7930 SkillDetail$$get_SkillEffectName
- 0x45a7938 SkillDetail$$set_SkillEffectName
- 0x45a7940 SkillDetail$$get_ActivateCueName
- 0x45a7948 SkillDetail$$set_ActivateCueName
- 0x45a7950 SkillDetail$$get_MainCueName
- 0x45a7958 SkillDetail$$set_MainCueName
- 0x45b0598 SkillTriggerActivateCount$$GetTag
- 0x45b05dc SkillTriggerActivateCount$$.ctor
- 0x45b05e4 SkillTriggerParamBase$$.ctor
- 0x45b05ec SkillTriggerActivateCountAllTeam$$GetTag
- 0x45b0630 SkillTriggerActivateCountAllTeam$$.ctor
- 0x45b0638 SkillTriggerActivateCountLaterHalf$$GetTag
- 0x45b067c SkillTriggerActivateCountLaterHalf$$.ctor
- 0x45b0684 SkillTriggerActivateCountPhase$$GetTag
- 0x45b06c8 SkillTriggerActivateCountPhase$$.ctor
- 0x45b06d0 SkillTriggerActivateHealSkillCount$$GetTag
- 0x45b0714 SkillTriggerActivateHealSkillCount$$.ctor
- 0x45b071c SkillTriggerActivateOtherSkillDetail$$.ctor
- 0x45b0724 SkillTriggerActivateSkillTagGroup$$GetTag
- 0x45b0768 SkillTriggerActivateSkillTagGroup$$.ctor
- 0x45b0770 SkillTriggerAllCornerRandom$$GetTag
- 0x45b07b4 SkillTriggerAllCornerRandom$$.ctor
- 0x45b07bc SkillTriggerDistanceSetBase$$.ctor
- 0x45b07c4 SkillTriggerAllPhaseRandom$$.ctor
- 0x45b07cc SkillTriggerPhaseRandom$$.ctor
- 0x45b07d4 SkillTriggerAlways$$GetTag
- 0x45b0818 SkillTriggerAlways$$.ctor
- 0x45b0820 SkillTriggerBadStart$$.ctor
- 0x45b0828 SkillTriggerBase$$.ctor
- 0x45b0830 SkillTriggerBaseGuts$$.ctor
- 0x45b0838 SkillTriggerBasePower$$.ctor
- 0x45b0840 SkillTriggerBaseSpeed$$.ctor
- 0x45b0848 SkillTriggerBaseStamina$$.ctor
- 0x45b0850 SkillTriggerBaseWiz$$.ctor
- 0x45b0858 SkillTriggerBashinDiffBehind$$.ctor
- 0x45b0860 SkillTriggerParamBaseFloat$$.ctor
- 0x45b0868 SkillTriggerBashinDiffInfront$$.ctor
- 0x45b0870 SkillTriggerBeBlocked$$.ctor
- 0x45b0878 SkillTriggerBeBlockedAllContinueTime$$.ctor
- 0x45b0880 SkillTriggerBeBlockedFront$$.ctor
- 0x45b0888 SkillTriggerBeBlockedFrontContinueTime$$.ctor
- 0x45b0890 SkillTriggerBeBlockedFrontHpEmpty$$.ctor
- 0x45b0898 SkillTriggerBeBlockedFrontHpEmptyContinueTime$$.ctor
- 0x45b08a0 SkillTriggerBeBlockedSide$$.ctor
- 0x45b08a8 SkillTriggerBeBlockedSideContinueTime$$.ctor
- 0x45b08b0 SkillTriggerBuildInfo$$.ctor
- 0x45b08e0 SkillTriggerChangeOrder$$.ctor
- 0x45b08e8 SkillTriggerChangeOrderDownCorner$$GetTag
- 0x45b092c SkillTriggerChangeOrderDownCorner$$.ctor
- 0x45b0934 SkillTriggerChangeOrderDownFinalCornerAfter$$GetTag
- 0x45b0978 SkillTriggerChangeOrderDownFinalCornerAfter$$.ctor
- 0x45b0980 SkillTriggerChangeOrderDownLastSpurt$$GetTag
- 0x45b09c4 SkillTriggerChangeOrderDownLastSpurt$$.ctor
- 0x45b09cc SkillTriggerChangeOrderDownPhaseEndAfter$$GetTag
- 0x45b0a10 SkillTriggerChangeOrderDownPhaseEndAfter$$.ctor
- 0x45b0a18 SkillTriggerChangeOrderDownPhaseMiddle$$GetTag
- 0x45b0a5c SkillTriggerChangeOrderDownPhaseMiddle$$.ctor
- 0x45b0a64 SkillTriggerChangeOrderOneTime$$.ctor
- 0x45b0a6c SkillTriggerChangeOrderUpCorner$$GetTag
- 0x45b0ab0 SkillTriggerChangeOrderUpCorner$$.ctor
- 0x45b0ab8 SkillTriggerChangeOrderUpFinalCornerAfter$$GetTag
- 0x45b0afc SkillTriggerChangeOrderUpFinalCornerAfter$$.ctor
- 0x45b0b04 SkillTriggerChangeOrderUpLastSpurt$$GetTag
- 0x45b0b48 SkillTriggerChangeOrderUpLastSpurt$$.ctor
- 0x45b0b50 SkillTriggerChangeOrderUpPhaseEndAfter$$GetTag
- 0x45b0b94 SkillTriggerChangeOrderUpPhaseEndAfter$$.ctor
- 0x45b0b9c SkillTriggerChangeOrderUpPhaseMiddle$$GetTag
- 0x45b0be0 SkillTriggerChangeOrderUpPhaseMiddle$$.ctor
- 0x45b0be8 SkillTriggerCompeteFightCount$$.ctor
- 0x45b0bf0 SkillTriggerCorner$$.ctor
- 0x45b0bf8 SkillTriggerCornerRandom$$GetTag
- 0x45b0c3c SkillTriggerCornerRandom$$.ctor
- 0x45b0c44 SkillTriggerDistanceBase$$.ctor
- 0x45b0c4c SkillTriggerCourseBasisDistance$$GetTag
- 0x45b0c90 SkillTriggerCourseBasisDistance$$.ctor
- 0x45b0c98 SkillTriggerCourseCornerCount$$.ctor
- 0x45b0ca0 SkillTriggerCourseDistance$$.ctor
- 0x45b0ca8 SkillTriggerCourseDistanceType$$GetTag
- 0x45b0d10 SkillTriggerCourseDistanceType$$.ctor
- 0x45b0d18 SkillTriggerCourseRotation$$GetTag
- 0x45b0d5c SkillTriggerCourseRotation$$.ctor
- 0x45b0d64 SkillTriggerCreatorSimulate$$Parse2Context
- 0x45b0f40 SkillTriggerCreatorSimulate$$Str2Operator
- 0x45b10c8 SkillTriggerCreatorSimulate$$CreateTriggerTagList
- 0x45b1284 SkillTriggerCreatorSimulate$$CreateTriggerTagList
- 0x45b157c SkillTriggerCreatorSimulate$$CreateTriggerTagListForKeywordSet
- 0x45b1870 SkillTriggerCreatorSimulate$$CreateTriggerTagListForKeyword
- 0x45b1a04 SkillTriggerCreatorSimulate$$.ctor
- 0x45b1a0c SkillTriggerCurrentSpeed$$.ctor
- 0x45b1a14 SkillTriggerDistanceDiffBehind$$.ctor
- 0x45b1a1c SkillTriggerDistanceDiffInfront$$.ctor
- 0x45b1a24 SkillTriggerDistanceDiffTop$$.ctor
- 0x45b1a2c SkillTriggerDistanceDiffTopFloat$$.ctor
- 0x45b1a34 SkillTriggerParamBaseInputFloat$$.ctor
- 0x45b1a3c SkillTriggerDistanceRateAfterRandom$$.ctor
- 0x45b1a44 SkillTriggerDownSlopeRandom$$.ctor
- 0x45b1a4c SkillTriggerSlopeRandom$$.ctor
- 0x45b1a54 SkillTriggerExistCharaId$$.ctor
- 0x45b1a5c SkillTriggerFinalCorner$$GetTag
- 0x45b1aa0 SkillTriggerFinalCorner$$.ctor
- 0x45b1aa8 SkillTriggerFinalCornerLaterHalf$$GetTag
- 0x45b1aec SkillTriggerFinalCornerLaterHalf$$.ctor
- 0x45b1af4 SkillTriggerFinalCornerRandom$$GetTag
- 0x45b1b38 SkillTriggerFinalCornerRandom$$.ctor
- 0x45b1b40 SkillTriggerFinalGradeHigherCount$$.ctor
- 0x45b1b48 SkillTriggerFinalGradeLowerCount$$.ctor
- 0x45b1b50 SkillTriggerFurlong$$.ctor
- 0x45b1b58 SkillTriggerFurlongRandom$$.ctor
- 0x45b1b60 SkillTriggerGateNumber$$.ctor
- 0x45b1b68 SkillTriggerGateNumberRate$$.ctor
- 0x45b1b70 SkillTriggerGoodStart$$.ctor
- 0x45b1b78 SkillTriggerGrade$$.ctor
- 0x45b1b80 SkillTriggerGroundCondition$$GetTag
- 0x45b1bc4 SkillTriggerGroundCondition$$.ctor
- 0x45b1bcc SkillTriggerGroundType$$GetTag
- 0x45b1c3c SkillTriggerGroundType$$.ctor
- 0x45b1c44 SkillTriggerHorseBehindIn$$.ctor
- 0x45b1c4c SkillTriggerHorseBehindNearLaneTime$$.ctor
- 0x45b1c54 SkillTriggerHorseBehindNearLaneTimeParamSet$$.ctor
- 0x45b1c5c SkillTriggerHorseBehindNearTime$$.ctor
- 0x45b1c64 SkillTriggerHorseBehindOut$$.ctor
- 0x45b1c6c SkillTriggerHorseDistanceDiffRate$$.ctor
- 0x45b1c74 SkillTriggerHorseDistanceRate$$.ctor
- 0x45b1c7c SkillTriggerHorseInfrontNearLaneTime$$.ctor
- 0x45b1c84 SkillTriggerHorseInfrontNearTime$$.ctor
- 0x45b1c8c SkillTriggerHorseRemainDistance$$.ctor
- 0x45b1c94 SkillTriggerHorseViewerIdRemainDistance$$.ctor
- 0x45b1c9c SkillTriggerHp$$.ctor
- 0x45b1ca4 SkillTriggerHpEmpty$$.ctor
- 0x45b1cac SkillTriggerHpEmptyOneTime$$.ctor
- 0x45b1cb4 SkillTriggerHpPer$$.ctor
- 0x45b1cbc SkillTriggerIsActivateAnySkill$$GetTag
- 0x45b1d00 SkillTriggerIsActivateAnySkill$$.ctor
- 0x45b1d08 SkillTriggerIsDirtGrade$$.ctor
- 0x45b1d10 SkillTriggerIsLastSpurt$$GetTag
- 0x45b1d54 SkillTriggerIsLastSpurt$$.ctor
- 0x45b1d5c SkillTriggerIsRunningStyleCountMax$$.ctor
- 0x45b1d64 SkillTriggerLanePer$$.ctor
- 0x45b1d6c SkillTriggerLaneType$$.ctor
- 0x45b1d74 SkillTriggerLastSpurt$$GetTag
- 0x45b1db8 SkillTriggerLastSpurt$$.ctor
- 0x45b1dc0 SkillTriggerLastStraight$$GetTag
- 0x45b1e04 SkillTriggerLastStraight$$.ctor
- 0x45b1e0c SkillTriggerLastStraightOneTime$$GetTag
- 0x45b1e50 SkillTriggerLastStraightOneTime$$.ctor
- 0x45b1e58 SkillTriggerLastStraightRandom$$GetTag
- 0x45b1e9c SkillTriggerLastStraightRandom$$.ctor
- 0x45b1ea4 SkillTriggerMonth$$.ctor
- 0x45b1eac SkillTriggerMotivation$$.ctor
- 0x45b1eb4 SkillTriggerMoveLane$$.ctor
- 0x45b1ebc SkillTriggerNearAroundAccumulateTime$$.ctor
- 0x45b1ec4 SkillTriggerNearBehindHorseCount$$.ctor
- 0x45b1ecc SkillTriggerNearFrontHorseCount$$.ctor
- 0x45b1ed4 SkillTriggerNearHorseCount$$.ctor
- 0x45b1edc SkillTriggerNull$$get_IsActivated
- 0x45b1f34 SkillTriggerNull$$Update
- 0x45b1f9c SkillTriggerNull$$.ctor
- 0x45b1fa4 SkillTriggerNull$$.cctor
- 0x45b2004 SkillTriggerOrder$$.ctor
- 0x45b200c SkillTriggerOrderFinalCornerEnd$$.ctor
- 0x45b2014 SkillTriggerOrderLastSpurt$$.ctor
- 0x45b201c SkillTriggerOrderRate$$.ctor
- 0x45b2024 SkillTriggerOrderRateFinalCornerEnd$$.ctor
- 0x45b202c SkillTriggerOrderRateInContinue$$.ctor
- 0x45b2034 SkillTriggerOrderRateLastSpurt$$.ctor
- 0x45b203c SkillTriggerOrderRateOutContinue$$.ctor
- 0x45b2044 SkillTriggerOtherCharacterActivateAdvantageSkill$$.ctor
- 0x45b204c SkillTriggerOtherHorseBehind$$.ctor
- 0x45b2054 SkillTriggerOvertake$$.ctor
- 0x45b205c SkillTriggerOvertakeTargetContinueTime$$.ctor
- 0x45b2064 SkillTriggerOvertakeTargetHaveNoOrderDownContinueTime$$.ctor
- 0x45b206c SkillTriggerOvertakeTargetHaveNoOrderUpContinueTime$$.ctor
- 0x45b2074 SkillTriggerPhase$$GetTag
- 0x45b2150 SkillTriggerPhase$$GetTagList
- 0x45b23c4 SkillTriggerPhase$$.ctor
- 0x45b23cc SkillTriggerPhase$$.cctor
- 0x45b24c0 SkillTriggerPhaseCornerRandom$$GetTagList
- 0x45b25f0 SkillTriggerPhaseCornerRandom$$.ctor
- 0x45b25f8 SkillTriggerPhaseFirstHalfRandom$$GetTag
- 0x45b2690 SkillTriggerPhaseFirstHalfRandom$$.ctor
- 0x45b2698 SkillTriggerPhaseFirstQuarterRandom$$GetTag
- 0x45b2730 SkillTriggerPhaseFirstQuarterRandom$$.ctor
- 0x45b2738 SkillTriggerPhaseLaterHalfRandom$$GetTag
- 0x45b27d0 SkillTriggerPhaseLaterHalfRandom$$.ctor
- 0x45b27d8 SkillTriggerPhaseLatterHalfCornerRandom$$.ctor
- 0x45b27e0 SkillTriggerPhaseRandom$$GetTag
- 0x45b2878 SkillTriggerPopularity$$GetTag
- 0x45b28bc SkillTriggerPopularity$$.ctor
- 0x45b28c4 SkillTriggerPopularityIconNum$$GetTag
- 0x45b2904 SkillTriggerPopularityIconNum$$.ctor
- 0x45b290c SkillTriggerPopularityRate$$GetTag
- 0x45b294c SkillTriggerPopularityRate$$.ctor
- 0x45b2954 SkillTriggerPopularityTopIconNum$$GetTag
- 0x45b2994 SkillTriggerPopularityTopIconNum$$.ctor
- 0x45b299c SkillTriggerPostNumber$$GetTag
- 0x45b29e0 SkillTriggerPostNumber$$.ctor
- 0x45b29e8 SkillTriggerPostNumberRate$$GetTag
- 0x45b2a28 SkillTriggerPostNumberRate$$.ctor
- 0x45b2a30 SkillTriggerRaceAccumulateTime$$.ctor
- 0x45b2a38 SkillTriggerRaceAccumulateTimeRandom$$.ctor
- 0x45b2a40 SkillTriggerRaceId$$.ctor
- 0x45b2a48 SkillTriggerRaceTrackId$$GetTag
- 0x45b2a8c SkillTriggerRaceTrackId$$.ctor
- 0x45b2a94 SkillTriggerRandomLot$$.ctor
- 0x45b2a9c SkillTriggerRandomLotOtherActivate$$.ctor
- 0x45b2aa4 SkillTriggerRunningStyle$$GetTag
- 0x45b2b14 SkillTriggerRunningStyle$$.ctor
- 0x45b2b1c SkillTriggerRunningStyleCount$$.ctor
- 0x45b2b24 SkillTriggerRunningStyleCountOtherSelf$$.ctor
- 0x45b2b2c SkillTriggerRunningStyleCountSame$$GetTag
- 0x45b2b70 SkillTriggerRunningStyleCountSame$$.ctor
- 0x45b2b78 SkillTriggerRunningStyleCountSameRate$$GetTag
- 0x45b2bb8 SkillTriggerRunningStyleCountSameRate$$.ctor
- 0x45b2bc0 SkillTriggerRunningStyleEqualPopularityOne$$GetTag
- 0x45b2c04 SkillTriggerRunningStyleEqualPopularityOne$$.ctor
- 0x45b2c0c SkillTriggerRunningStyleTemptationCount$$.ctor
- 0x45b2c14 SkillTriggerSameSkillHorseCount$$.ctor
- 0x45b2c1c SkillTriggerSeason$$GetTag
- 0x45b2c60 SkillTriggerSeason$$.ctor
- 0x45b2c68 SkillTriggerSlope$$.ctor
- 0x45b2c70 SkillTriggerSpeedOrder$$.ctor
- 0x45b2c78 SkillTriggerStraightFrontType$$GetTag
- 0x45b2cbc SkillTriggerStraightFrontType$$.ctor
- 0x45b2cc4 SkillTriggerStraightRandom$$GetTag
- 0x45b2d08 SkillTriggerStraightRandom$$.ctor
- 0x45b2d10 SkillTriggerSurrounded$$.ctor
- 0x45b2d18 SkillTriggerTemptation$$GetTag
- 0x45b2d5c SkillTriggerTemptation$$.ctor
- 0x45b2d64 SkillTriggerTemptationBehind$$.ctor
- 0x45b2d6c SkillTriggerTemptationCount$$.ctor
- 0x45b2d74 SkillTriggerTemptationInfront$$.ctor
- 0x45b2d7c SkillTriggerTime$$.ctor
- 0x45b2d84 SkillTriggerUpSlopeRandom$$.ctor
- 0x45b2d8c SkillTriggerUsedParticularSkillId$$.ctor
- 0x45b2d94 SkillTriggerVisibleHorse$$.ctor
- 0x45b2d9c SkillTriggerWeather$$GetTag
- 0x45b2de0 SkillTriggerWeather$$.ctor
- 0x45b2de8 SkillTriggerWhileInStraightRandom$$GetTag
- 0x45b2e2c SkillTriggerWhileInStraightRandom$$.ctor
- 0x496f25c CourseStraight$$get_StartDistance
- 0x496f264 CourseStraight$$set_StartDistance
- 0x496f26c CourseStraight$$get_EndDistance
- 0x496f274 CourseStraight$$set_EndDistance
- 0x496f27c CourseStraight$$get_Range
- 0x496f284 CourseStraight$$set_Range
- 0x496f28c CourseStraight$$get_IsLast
- 0x496f2e4 CourseStraight$$.ctor
- 0x4bb2810 HorseAccumulateConservePowerCalculatorNull$$get_ConservePower
- 0x4bb2868 HorseAccumulateConservePowerCalculatorNull$$UpdateConservePower
- 0x4bb28d0 HorseAccumulateConservePowerCalculatorNull$$IncreaseConservePower
- 0x4bb292c HorseAccumulateConservePowerCalculatorNull$$DecreaseConservePower
- 0x4bb2988 HorseAccumulateConservePowerCalculatorNull$$DecreaseConservePower
- 0x4bb29e4 HorseAccumulateConservePowerCalculatorNull$$.ctor
- 0x4bb29ec HorseBaseTargetSpeedCalculatorNull$$GetBaseTargetSpeed
- 0x4bb2a58 HorseBaseTargetSpeedCalculatorNull$$GetBaseTargetSpeedWithoutRandom
- 0x4bb2ab8 HorseBaseTargetSpeedCalculatorNull$$.ctor
- 0x4bb2ac0 HorseChallengeMatchPointCalculator$$.ctor
- 0x4bb2ac8 HorseCompeteBeforeSpurtCalculatorNull$$get_AddSpeedValue
- 0x4bb2ad0 HorseCompeteBeforeSpurtCalculatorNull$$GetAndResetConsumeStaminaValue
- 0x4bb2b28 HorseCompeteBeforeSpurtCalculatorNull$$UpdateStates
- 0x4bb2b90 HorseCompeteBeforeSpurtCalculatorNull$$.ctor
- 0x4bb2b98 HorseConservePowerCalculatorNull$$get_AccelValue
- 0x4bb2bf0 HorseConservePowerCalculatorNull$$UpdateConservePower
- 0x4bb2c58 HorseConservePowerCalculatorNull$$IncreaseConservePower
- 0x4bb2cb4 HorseConservePowerCalculatorNull$$DecreaseConservePower
- 0x4bb2d10 HorseConservePowerCalculatorNull$$DecreaseConservePower
- 0x4bb2d6c HorseConservePowerCalculatorNull$$.ctor
- 0x4bb5ce4 HorseDelayCalculator$$IsGoodStart
- 0x4bb5d50 HorseDelayCalculator$$_GetGoodStartDelayTime
- 0x4bb5db0 HorseDelayCalculator$$IsBadStart
- 0x4bb5e1c HorseDelayCalculator$$_GetBadStartDelayTime
- 0x4bb5e7c HorseHpCalculator$$CalcInitialHp
- 0x4bb5f8c HorseInitialLaneCalculator$$CalcInitialLane
- 0x4bb7cf0 HorseOrderCalculator$$SortCurOrder
- 0x4bb7e44 HorseOrderCalculator$$Init
- 0x4bb7f60 HorseOrderCalculator$$UpdateHorseOrder
- 0x4bb82ac HorseOrderCalculator$$GetHorseByOrder
- 0x4bb8340 HorseOrderCalculator$$GetHorseIndexByOrder
- 0x4bb8454 HorseOrderCalculator$$.ctor
- 0x4bb845c HorseOrderChangeCounterNull$$get_ChangeCountPhaseStart
- 0x4bb84b4 HorseOrderChangeCounterNull$$get_ChangeCountPhaseMiddle
- 0x4bb850c HorseOrderChangeCounterNull$$get_ChangeCountPhaseEndAfter
- 0x4bb8564 HorseOrderChangeCounterNull$$get_ChangeCountCorner
- 0x4bb85bc HorseOrderChangeCounterNull$$get_ChangeCountCornerPhaseEndAfter
- 0x4bb8614 HorseOrderChangeCounterNull$$get_ChangeCountLastSpurt
- 0x4bb866c HorseOrderChangeCounterNull$$get_ChangeCountDistance1
- 0x4bb86c4 HorseOrderChangeCounterNull$$get_ChangeCountFinalCornerAfter
- 0x4bb871c HorseOrderChangeCounterNull$$get_IsOrderChangePerFrame
- 0x4bb8774 HorseOrderChangeCounterNull$$Update
- 0x4bb87dc HorseOrderChangeCounterNull$$.ctor
- 0x4bb87e4 HorseOvertakeTargetCalculator$$get_OverTakeHorseList
- 0x4bb87ec HorseOvertakeTargetCalculator$$set_OverTakeHorseList
- 0x4bb87f4 HorseOvertakeTargetCalculator$$.ctor
- 0x4bb8894 HorseOvertakeTargetCalculator$$HasOverTakeTarget
- 0x4bb891c HorseOvertakeTargetCalculator$$CollectOvertakeTarget
- 0x4bb8c5c HorseOvertakeTargetCalculator$$CheckOvertakeTarget
- 0x4bb8fac HorseOvertakeTargetCalculator$$<CollectOvertakeTarget>b__9_0
- 0x4c5a508 YamlLoadHelper$$Hex2Int
- 0x4ec0e54 ChallengeMatchHorsePoint$$get_challenge_match_point_array
- 0x4ec0e5c ChallengeMatchHorsePoint$$set_challenge_match_point_array
- 0x4ec0e64 ChallengeMatchHorsePoint$$.ctor
- 0x4ec7f40 ChallengeMatchPointData$$get_raw_point_id
- 0x4ec7f48 ChallengeMatchPointData$$set_raw_point_id
- 0x4ec7f50 ChallengeMatchPointData$$get_num
- 0x4ec7f58 ChallengeMatchPointData$$set_num
- 0x4ec7f60 ChallengeMatchPointData$$get_point
- 0x4ec7f68 ChallengeMatchPointData$$set_point
- 0x4ec7f70 ChallengeMatchPointData$$get_point_bonus
- 0x4ec7f78 ChallengeMatchPointData$$set_point_bonus
- 0x4ec7f80 ChallengeMatchPointData$$get_RawPoint
- 0x4ec7fdc ChallengeMatchPointData$$get_HasBonus
- 0x4ec803c ChallengeMatchPointData$$.ctor
- 0x4ec806c ChallengeMatchPointData$$.ctor
- 0x4ec80b8 ChallengeMatchPointData$$Add
- 0x5072e08 RaceUtil$$Distance2BashinFloat
- 0x5072e70 RaceUtil$$BashinFloat2Int
- 0x5072eec RaceUtil$$CalcDistanceType
- 0x5072f6c RaceUtil$$GetHorseLength
- 0x50730a4 RaceUtil$$DiffTime2Distance
- 0x5073100 RaceUtil$$GetHorseLengthByDiffTime
- 0x507315c RaceUtil$$FinishTimeInt2Float
- 0x50731c0 RaceUtil$$FinishTimeFloat2Int
- 0x507323c RaceUtil$$HorseIndex2FrameOrder
- 0x5073294 RaceUtil$$FrameOrder2HorseIndex
- 0x50732ec RaceUtil$$IsFinalCorner
- 0x5073370 RaceUtil$$GetCornerDistance
- 0x507347c RaceUtil$$GetSlopeDistance
- 0x5073550 RaceUtil$$CalcWorldPosXFromLane
- 0x50735b0 RaceUtil$$GetCourseRotationCategory
- 0x5073624 RaceUtil$$SupportCardBonusInt2Float
- 0x5073688 RaceUtil$$CalcMaxSpeedBlock
- 0x5073814 RaceUtil$$CalcDeclPerSec
- 0x5073924 RaceUtil$$CalcLane
- 0x50739c0 RaceUtil$$CalcLaneMoveSpeedBeforeFirstMoveLanePoint
- 0x5073bb0 RaceUtil$$CalcMoveLaneAccelPerSec
- 0x5073c14 RaceUtil$$GetSkillCategory
- 0x5073c84 RaceUtil$$IsSkillDemerit
- 0x5073d40 RaceUtil$$IsSkillModifierDemerit
- 0x5073dfc RaceUtil$$IsDebuff
- 0x5073e6c RaceUtil$$IsDebuff
- 0x5073ef4 RaceUtil$$GetBlockAllContinueTime
- 0x5073fa8 RaceUtil$$GetIntThresholdByPer
- 0x5074040 RaceUtil$$Distance2Furlong
- 0x50740f4 RaceUtilMath$$FloorToInt
- 0x50741b4 RaceUtil$$IsBasisDistance
- 0x5074230 RaceUtil$$UpdateTimer
- 0x50742bc RaceUtil$$CalcCornerList
- 0x50744a0 RaceUtil$$CalcSlopeList
- 0x507465c RaceUtil$$BashinServerVal2ClientVal
- 0x50746bc RaceUtil$$Int64ToBytesAddOffset
- 0x507479c RaceUtil$$BytesToInt16AddOffset
- 0x5074870 RaceUtil$$BytesToInt16AddOffset
- 0x5074938 RaceUtil$$BytesToUInt16AddOffset
- 0x5074a0c RaceUtil$$BytesToUInt16AddOffset
- 0x5074ad4 RaceUtil$$BytesToInt32AddOffset
- 0x5074ba8 RaceUtil$$BytesToInt32AddOffset
- 0x5074c70 RaceUtil$$BytesToInt64AddOffsetCastInt32
- 0x5074db4 RaceUtil$$BytesToUInt32AddOffset
- 0x5074e88 RaceUtil$$BytesToInt64AddOffsetCastInt32
- 0x5074fe4 RaceUtil$$BytesToUInt64AddOffsetCastInt32
- 0x507513c RaceUtil$$BytesToInt64AddOffset
- 0x5075210 RaceUtil$$BytesToFloatAddOffset
- 0x50752e4 RaceUtil$$BytesToFloatAddOffset
- 0x50753ac RaceUtil$$BytesToByteAddOffset
- 0x5075454 RaceUtil$$BytesToByteAddOffset
- 0x50754e0 RaceUtil$$BytesToSByteAddOffset
- 0x5075588 RaceUtil$$BytesToSByteAddOffset
- 0x5075614 RaceUtil$$BytesToInt32ArrayAddOffset
- 0x5075754 RaceUtil$$BytesToStringAddOffset
- 0x5075898 RaceUtil$$Int32ToBytesAddOffset
- 0x5075978 RaceUtil$$UInt32ToBytesAddOffset
- 0x5075a58 RaceUtil$$UInt16ToBytesAddOffset
- 0x5075b38 RaceUtil$$FloatToBytesAddOffset
- 0x5075c24 RaceUtil$$Int32ArrayToBytesAddOffset
- 0x5075db0 RaceUtil$$StringToBytesAddOffset
- 0x5075f24 RaceUtil$$ByteToBytesAddOffset
- 0x5075fcc RaceUtil$$BytesToBytesAddOffset
- 0x507606c RaceUtilMath$$Approximately
- 0x5076128 RaceUtilMath$$MasterFloat2Int
- 0x50761a4 RaceUtilMath$$MasterInt2Float
- 0x5076208 RaceUtilMath$$.cctor
- 0x518056c RaceBorderTimeCalculator$$CalcBorderTime
- 0x53b73bc HorseParameterOrderCalculator$$CalcGutsOrder
- 0x53b75b0 HorseParameterOrderCalculator$$ApplyOrder
- 0x53b7788 HorseParameterOrderCalculator$$CalcWizOrder
- 0x53b797c HorsePaseMakerCalculatorNull$$.ctor
- 0x53b7984 HorsePaseMakerCalculatorNull$$Update
- 0x53b79d8 HorsePositionKeepCalculatorNull$$get_IsPositionKeep
- 0x53b79e0 HorsePositionKeepCalculatorNull$$get_IsPositionKeepSection
- 0x53b79e8 HorsePositionKeepCalculatorNull$$get_PositionKeepMode
- 0x53b79f0 HorsePositionKeepCalculatorNull$$get_BaseTargetSpeedMultiply
- 0x53b79f8 HorsePositionKeepCalculatorNull$$Update
- 0x53b7a60 HorsePositionKeepCalculatorNull$$.ctor
- 0x53b7a68 HorsePostNumberCalculator$$GetPostNumber
- 0x53b7ba4 HorsePostNumberCalculator$$GetPostNumberMax
- 0x53b7cb8 HorsePostNumberCalculator$$GetPostNumberColor
- 0x53b7d8c HorsePostNumberCalculator$$GetPostNumberColor
- 0x53b7de8 HorsePostNumberCalculator$$.cctor
- 0x5800d6c CourseCorner$$get_StartDistance
- 0x5800d74 CourseCorner$$set_StartDistance
- 0x5800d7c CourseCorner$$get_EndDistance
- 0x5800d84 CourseCorner$$set_EndDistance
- 0x5800d8c CourseCorner$$get_IsFinalCorner
- 0x5800d94 CourseCorner$$set_IsFinalCorner
- 0x5800da0 CourseCorner$$.ctor
- 0x5801dc8 CourseEventManager$$Init
- 0x5801e8c CourseEventParam$$.ctor
- 0x5801f1c CourseEventParam$$InitCourseEvent
- 0x5802154 CourseEventParam$$CalcFirstCornerDistance
- 0x58021d8 CourseEventManager$$GetCourseEventList
- 0x5802238 CourseEventManager$$GetCourseEventCorner
- 0x5802298 CourseEventManager$$GetCourseEventStraight
- 0x58022f8 CourseEventManager$$GetCourseEventSlope
- 0x5802358 CourseEventManager$$GetFirstCornerDistance
- 0x58023b0 CourseEventManager$$get_FirstMoveLanePointDistance
- 0x5802410 CourseEventManager$$get_IsEnableFirstMoveLane
- 0x580246c CourseEventParam$$get_IsEnableFirstMoveLane
- 0x58024cc CourseEventManager$$get_IsFirstMoveLaneIsIn
- 0x580252c CourseEventManager$$get_IsExistLastStraightEvent
- 0x580258c CourseEventManager$$Init
- 0x580265c CourseEventParam$$InitCourseEvent
- 0x58026ec CourseEventManager$$get_FirstBgmStopDistance
- 0x580274c CourseEventManager$$get_SecondBgmPlayDistance
- 0x58027ac CourseEventManager$$.ctor
- 0x58027b4 CourseEventParam$$get_CourseEventList
- 0x58027bc CourseEventParam$$set_CourseEventList
- 0x58027c4 CourseEventParam$$get_CourseEventCorner
- 0x58027cc CourseEventParam$$set_CourseEventCorner
- 0x58027d4 CourseEventParam$$get_CourseEventStraight
- 0x58027dc CourseEventParam$$set_CourseEventStraight
- 0x58027e4 CourseEventParam$$get_CourseEventSlope
- 0x58027ec CourseEventParam$$set_CourseEventSlope
- 0x58027f4 CourseEventParam$$get_FirstMoveLanePointDistance
- 0x58027fc CourseEventParam$$set_FirstMoveLanePointDistance
- 0x5802804 CourseEventParam$$get_IsEmptyInMove
- 0x580280c CourseEventParam$$set_IsEmptyInMove
- 0x5802818 CourseEventParam$$get_IsExistLastStraightEvent
- 0x5802820 CourseEventParam$$set_IsExistLastStraightEvent
- 0x580282c CourseEventParam$$_AddCourseEvent
- 0x5802994 CourseEventParam$$_CacheEvent
- 0x5802c90 CourseEventParam$$_CacheFirstMoveLanePoint
- 0x5802e74 CourseEventParam$$CacheIsExistLastStraightEvent
- 0x5802fe0 CourseEventParam$$get_FirstBgmStopDistance
- 0x5802fe8 CourseEventParam$$set_FirstBgmStopDistance
- 0x5802ff0 CourseEventParam$$get_SecondBgmPlayDistance
- 0x5802ff8 CourseEventParam$$set_SecondBgmPlayDistance
- 0x5803000 CourseEventParam$$CacheFirstBgmControl
- 0x5803190 CourseEventParam$$CacheSecondBgmControl
- 0x5810f70 CourseSlope$$get_StartDistance
- 0x5810f78 CourseSlope$$set_StartDistance
- 0x5810f80 CourseSlope$$get_EndDistance
- 0x5810f88 CourseSlope$$set_EndDistance
- 0x5810f90 CourseSlope$$.ctor