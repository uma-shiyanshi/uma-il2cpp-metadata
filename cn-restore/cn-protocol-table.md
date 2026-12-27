# 国服 2.0.5 msgpack 协议字段序全表（Formatter 族批量解密）

来源：libil2cpp.dec.so 反汇编（Deserialize 函数逐个分析）+C# 字段声明序对齐。
分析 Formatter：3076 个。日期：2026-12-27。
说明：Map 模式下 key=字段序号（0-based，对应 C# 字段声明序）；字段名来自国服 C# 还原本体。

---

## Binary.Binary

`System.Runtime.Serialization.Formatters.Binary.BinaryFormatter$Deserialize @0x1f80830` | 模式：? | key 数：0

## BitArray

`MessagePack.Formatters.BitArrayFormatter$Deserialize @0x1fb4214` | 模式：Array | key 数：0

读类型：bool

## BooleanArray

`MessagePack.Formatters.BooleanArrayFormatter$Deserialize @0x1fb47f4` | 模式：Array | key 数：2

读类型：bool

## Boolean

`MessagePack.Formatters.BooleanFormatter$Deserialize @0x1fb4a50` | 模式：Array | key 数：2

## Bounds

`MessagePack.Unity.BoundsFormatter$Deserialize @0x1fb4e04` | 模式：Map | key 数：2

## ByteArray

`MessagePack.Formatters.ByteArrayFormatter$Deserialize @0x1fb763c` | 模式：? | key 数：0

## ByteArraySegment

`MessagePack.Formatters.ByteArraySegmentFormatter$Deserialize @0x1fb7c00` | 模式：? | key 数：2

## Byte

`MessagePack.Formatters.ByteFormatter$Deserialize @0x1fb7eec` | 模式：Array | key 数：2

读类型：char

## CharArray

`MessagePack.Formatters.CharArrayFormatter$Deserialize @0x1fb82a4` | 模式：Array | key 数：2

读类型：char

## Char

`MessagePack.Formatters.CharFormatter$Deserialize @0x1fb856c` | 模式：Array | key 数：4

读类型：float32

## Color

`MessagePack.Unity.ColorFormatter$Deserialize @0x1fb8928` | 模式：Array | key 数：4

读类型：float32

## DateTimeArray

`MessagePack.Formatters.DateTimeArrayFormatter$Deserialize @0x1fb95ec` | 模式：Array | key 数：2

## DateTime

`MessagePack.Formatters.DateTimeFormatter$Deserialize @0x1fb99f8` | 模式：Array | key 数：0

读类型：int16

## DateTimeOffset

`MessagePack.Formatters.DateTimeOffsetFormatter$Deserialize @0x1fb9e34` | 模式：Array | key 数：0

读类型：int16

## Decimal

`MessagePack.Formatters.DecimalFormatter$Deserialize @0x1fba630` | 模式：? | key 数：2

读类型：string

## DoubleArray

`MessagePack.Formatters.DoubleArrayFormatter$Deserialize @0x1fbad20` | 模式：Array | key 数：2

读类型：float64

## Double

`MessagePack.Formatters.DoubleFormatter$Deserialize @0x1fbb0b8` | 模式：? | key 数：0

## Guid

`MessagePack.Formatters.GuidFormatter$Deserialize @0x1fbda6c` | 模式：? | key 数：2

## Int16Array

`MessagePack.Formatters.Int16ArrayFormatter$Deserialize @0x1fbdc98` | 模式：? | key 数：2

## Int16

`MessagePack.Formatters.Int16Formatter$Deserialize @0x1fbe058` | 模式：? | key 数：4

## Int32Array

`MessagePack.Formatters.Int32ArrayFormatter$Deserialize @0x1fbe990` | 模式：? | key 数：0

## Int32

`MessagePack.Formatters.Int32Formatter$Deserialize @0x1fbee84` | 模式：? | key 数：0

## Int64Array

`MessagePack.Formatters.Int64ArrayFormatter$Deserialize @0x1fbf918` | 模式：Array | key 数：2

读类型：int64

## Int64

`MessagePack.Formatters.Int64Formatter$Deserialize @0x1fbfe0c` | 模式：? | key 数：0

## Nil

`MessagePack.Formatters.NilFormatter$Deserialize @0x1fcb070` | 模式：? | key 数：0

## NullableBoolean

`MessagePack.Formatters.NullableBooleanFormatter$Deserialize @0x1fcb3b8` | 模式：? | key 数：2

## NullableByte

`MessagePack.Formatters.NullableByteFormatter$Deserialize @0x1fcb608` | 模式：? | key 数：2

## NullableChar

`MessagePack.Formatters.NullableCharFormatter$Deserialize @0x1fcb854` | 模式：? | key 数：2

## NullableDateTime

`MessagePack.Formatters.NullableDateTimeFormatter$Deserialize @0x1fcbaa0` | 模式：? | key 数：2

## NullableDouble

`MessagePack.Formatters.NullableDoubleFormatter$Deserialize @0x1fcbcf0` | 模式：? | key 数：2

## NullableInt16

`MessagePack.Formatters.NullableInt16Formatter$Deserialize @0x1fcbf34` | 模式：? | key 数：2

## NullableInt32

`MessagePack.Formatters.NullableInt32Formatter$Deserialize @0x1fcc180` | 模式：? | key 数：2

## NullableInt64

`MessagePack.Formatters.NullableInt64Formatter$Deserialize @0x1fcc3cc` | 模式：? | key 数：2

## NullableNil

`MessagePack.Formatters.NullableNilFormatter$Deserialize @0x1fcc594` | 模式：? | key 数：0

## NullableSByte

`MessagePack.Formatters.NullableSByteFormatter$Deserialize @0x1fcc7a8` | 模式：? | key 数：2

## NullableSingle

`MessagePack.Formatters.NullableSingleFormatter$Deserialize @0x1fcc9f4` | 模式：? | key 数：2

## NullableStringArray

`MessagePack.Formatters.NullableStringArrayFormatter$Deserialize @0x1fccc6c` | 模式：? | key 数：2

## NullableString

`MessagePack.Formatters.NullableStringFormatter$Deserialize @0x1fcceec` | 模式：? | key 数：2

## NullableUInt16

`MessagePack.Formatters.NullableUInt16Formatter$Deserialize @0x1fcd0c4` | 模式：? | key 数：2

## NullableUInt32

`MessagePack.Formatters.NullableUInt32Formatter$Deserialize @0x1fcd310` | 模式：? | key 数：2

## NullableUInt64

`MessagePack.Formatters.NullableUInt64Formatter$Deserialize @0x1fcd55c` | 模式：? | key 数：2

## PrimitiveObject

`MessagePack.Formatters.PrimitiveObjectFormatter$Deserialize @0x1fce6a4` | 模式：? | key 数：0

## Quaternion

`MessagePack.Unity.QuaternionFormatter$Deserialize @0x1fcf59c` | 模式：Array | key 数：4

读类型：float32

## Rect

`MessagePack.Unity.RectFormatter$Deserialize @0x1fd074c` | 模式：Array | key 数：4

读类型：float32, sbyte

## SByteArray

`MessagePack.Formatters.SByteArrayFormatter$Deserialize @0x1fd0b50` | 模式：Array | key 数：2

读类型：sbyte, float32

## SByte

`MessagePack.Formatters.SByteFormatter$Deserialize @0x1fd0da0` | 模式：Array | key 数：2

读类型：float32

## SingleArray

`MessagePack.Formatters.SingleArrayFormatter$Deserialize @0x1fd0fb0` | 模式：Array | key 数：2

读类型：float32

## Single

`MessagePack.Formatters.SingleFormatter$Deserialize @0x1fd1210` | 模式：? | key 数：2

## StringBuilder

`MessagePack.Formatters.StringBuilderFormatter$Deserialize @0x1fd1d90` | 模式：Array | key 数：2

读类型：string, uint16

## TimeSpan

`MessagePack.Formatters.TimeSpanFormatter$Deserialize @0x1fd1fd4` | 模式：Array | key 数：2

读类型：uint16

## UInt16Array

`MessagePack.Formatters.UInt16ArrayFormatter$Deserialize @0x1fd224c` | 模式：Array | key 数：2

读类型：uint16

## UInt16

`MessagePack.Formatters.UInt16Formatter$Deserialize @0x1fd260c` | 模式：? | key 数：0

## UInt32Array

`MessagePack.Formatters.UInt32ArrayFormatter$Deserialize @0x1fd2e78` | 模式：Array | key 数：2

读类型：uint32

## UInt32

`MessagePack.Formatters.UInt32Formatter$Deserialize @0x1fd3234` | 模式：? | key 数：0

## UInt64Array

`MessagePack.Formatters.UInt64ArrayFormatter$Deserialize @0x1fd3a14` | 模式：Array | key 数：2

读类型：uint64

## UInt64

`MessagePack.Formatters.UInt64Formatter$Deserialize @0x1fd3dd0` | 模式：? | key 数：0

## Binary.ObjectReader

`System.Runtime.Serialization.Formatters.Binary.ObjectReader$Deserialize @0x23ad0d4` | 模式：? | key 数：0

## DefaultSerializer

`BUMA_Notifications.DefaultSerializer$Deserialize @0x2def8c0` | 模式：? | key 数：0

## Uri

`MessagePack.Formatters.UriFormatter$Deserialize @0x2e47294` | 模式：Array | key 数：2

读类型：string, float32

## Vector2

`MessagePack.Unity.Vector2Formatter$Deserialize @0x2e474b4` | 模式：Array | key 数：2

读类型：float32

## Vector3

`MessagePack.Unity.Vector3Formatter$Deserialize @0x2e4779c` | 模式：Array | key 数：3

读类型：float32

## Vector4

`MessagePack.Unity.Vector4Formatter$Deserialize @0x2e47af0` | 模式：Array | key 数：4

读类型：float32, string

## Version

`MessagePack.Formatters.VersionFormatter$Deserialize @0x2e47ecc` | 模式：? | key 数：2

读类型：string

## RaceResultData

`Gallop.MsgPack.Formatters.RaceResultDataFormatter$Deserialize @0x33796b0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | finish_order |
| 2 | finish_time |
| 3 | finish_time_raw |
| 4 | bashin_diff_from_behind |

读类型：int64, int32

## RaceResultInfo

`Gallop.MsgPack.Formatters.RaceResultInfoFormatter$Deserialize @0x337bd44` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_instance_id |
| 1 | race_horse_data_array |
| 2 | season |
| 3 | weather |
| 4 | ground_condition |
| 5 | random_seed |
| 6 | race_scenario |

读类型：int32, nested

## SingleModeSelectedDifficultyInfo

`Gallop.MsgPack.Formatters.SingleModeSelectedDifficultyInfoFormatter$Deserialize @0x34ea6e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | difficulty_id |
| 1 | difficulty |
| 2 | is_boost |

读类型：int32

## SingleModeSkillFilterSet

`Gallop.MsgPack.Formatters.SingleModeSkillFilterSetFormatter$Deserialize @0x34eadcc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | set_type |
| 1 | set_value |

## SingleModeSkillUpgrade

`Gallop.MsgPack.Formatters.SingleModeSkillUpgradeFormatter$Deserialize @0x34f40e0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | condition_id |
| 1 | total_count |
| 2 | current_count |

读类型：int32

## SingleModeSpecialTrainingInfo

`Gallop.MsgPack.Formatters.SingleModeSpecialTrainingInfoFormatter$Deserialize @0x34f513c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | support_card_position |
| 3 | params_inc_dec_info_array |

读类型：int32, nested

## TrainingChallengeScoreSummary

`Gallop.MsgPack.Formatters.TrainingChallengeScoreSummaryFormatter$Deserialize @0x34f9514` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | total |
| 1 | rank_score |
| 2 | base_rank_score |
| 3 | score_ids |
| 4 | add_event_coin |

读类型：int32, nested

## TrainingChallengeUserInfo

`Gallop.MsgPack.Formatters.TrainingChallengeUserInfoFormatter$Deserialize @0x3500900` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_coin |
| 1 | select_exam_id |

读类型：int32

## TrainingLevelInfo

`Gallop.MsgPack.Formatters.TrainingLevelInfoFormatter$Deserialize @0x3503c54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_id |
| 1 | level |

读类型：int32

## SingleModeResultDifficultyBox

`Gallop.MsgPack.Formatters.SingleModeResultDifficultyBoxFormatter$Deserialize @0x3511f74` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | box_id |
| 1 | reward_array |

读类型：int32, nested

## SingleModeResultDifficultyDataSet

`Gallop.MsgPack.Formatters.SingleModeResultDifficultyDataSetFormatter$Deserialize @0x3512cac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | single_mode_difficulty_info_array |
| 1 | type1_reward_info |
| 2 | type2_reward_info |
| 3 | box_reward_array |
| 4 | single_reward_array |
| 5 | is_boost |

读类型：nested, int32

## SingleModeRivalRaceInfo

`Gallop.MsgPack.Formatters.SingleModeRivalRaceInfoFormatter$Deserialize @0x351b900` | 模式：? | key 数：5

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | chara_id |

## SingleModeTwikleRaceNpcResult

`Gallop.MsgPack.Formatters.SingleModeTwikleRaceNpcResultFormatter$Deserialize @0x3570fd8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | turn |
| 1 | program_id |
| 2 | race_result_array |

读类型：int32, nested

## SingleModeUraCommandInfo

`Gallop.MsgPack.Formatters.SingleModeUraCommandInfoFormatter$Deserialize @0x357417c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | versus_event_partner_id |

读类型：int32

## SingleModeUraDataSet

`Gallop.MsgPack.Formatters.SingleModeUraDataSetFormatter$Deserialize @0x3574a84` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_info_array |
| 1 | evaluation_info_array |
| 2 | versus_level |

读类型：nested, int32

## ScenarioData

`Gallop.MsgPack.Formatters.ScenarioDataFormatter$Deserialize @0x35e13ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | type |
| 1 | value |

读类型：int32

## ScenarioRecord

`Gallop.MsgPack.Formatters.ScenarioRecordFormatter$Deserialize @0x35e224c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | scenario_id |
| 1 | directory_ranking |
| 2 | trained_chara |

读类型：int32, nested

## ScenarioRecordHighestScore

`Gallop.MsgPack.Formatters.ScenarioRecordHighestScoreFormatter$Deserialize @0x35e29b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | scenario_id |
| 1 | highest_rank_score |

读类型：int32

## AlternateAppIcon_BUMA

`Gallop.MsgPack.Formatters.AlternateAppIcon_BUMAFormatter$Deserialize @0x365c814` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | buma_open_date |
| 1 | buma_icon_name |
| 2 | buma_is_builtin_default_icon |
| 3 | buma_dialog_title |
| 4 | buma_dialog_message |

## AppAnnounce

`Gallop.MsgPack.Formatters.AppAnnounceFormatter$Deserialize @0x366600c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | app_announce_id |
| 1 | message |
| 2 | begin_date |
| 3 | end_date |
| 4 | announce2_date |
| 5 | announce3_date |
| 6 | announce4_date |

读类型：int32, nested

## HomeBannerDataForDisplay

`Gallop.MsgPack.Formatters.HomeBannerDataForDisplayFormatter$Deserialize @0x3732024` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## HomeBannerDataForRegist

`Gallop.MsgPack.Formatters.HomeBannerDataForRegistFormatter$Deserialize @0x37325b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## RaceAnalyzeRequest

`Gallop.MsgPack.Formatters.RaceAnalyzeRequestFormatter$Deserialize @0x37f9900` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## RaceAnalyzeResponse

`Gallop.MsgPack.Formatters.RaceAnalyzeResponseFormatter$Deserialize @0x37fabb8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RaceAnalyzeResponse_CommonResponse

`Gallop.MsgPack.Formatters.RaceAnalyzeResponse_CommonResponseFormatter$Deserialize @0x37fb354` | 模式：Map | key 数：0

读类型：nested

## RaceAnalyzeTask

`Gallop.RaceAnalyzeTask$Deserialize @0x37fbf6c` | 模式：? | key 数：0

## LegendRaceResumeResponse

`Gallop.MsgPack.Formatters.LegendRaceResumeResponseFormatter$Deserialize @0x385e3a8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## LegendRaceResumeResponse_CommonResponse

`Gallop.MsgPack.Formatters.LegendRaceResumeResponse_CommonResponseFormatter$Deserialize @0x385f290` | 模式：Map | key 数：0

读类型：nested, int32

## LegendRaceResumeTask

`Gallop.LegendRaceResumeTask$Deserialize @0x3860240` | 模式：? | key 数：0

## LimitedGoodsInfo

`Gallop.MsgPack.Formatters.LimitedGoodsInfoFormatter$Deserialize @0x3870bdc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | disp_order |
| 1 | open_count |
| 2 | reward_id |
| 3 | exchange_count |

读类型：int32

## LimitedShopInfo

`Gallop.MsgPack.Formatters.LimitedShopInfoFormatter$Deserialize @0x3871be0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | limited_exchange_id |
| 1 | open_flag |
| 2 | appear_flag |
| 3 | close_time |
| 4 | open_count |
| 5 | limited_sale_all_change_flag |
| 6 | last_open_time |

读类型：int32

## TeamStadiumIndexRequest

`Gallop.MsgPack.Formatters.TeamStadiumIndexRequestFormatter$Deserialize @0x38ff2e0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TeamStadiumIndexResponse

`Gallop.MsgPack.Formatters.TeamStadiumIndexResponseFormatter$Deserialize @0x3900520` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamStadiumIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamStadiumIndexResponse_CommonResponseFormatter$Deserialize @0x39013c8` | 模式：Map | key 数：0

读类型：int32, nested

## TeamStadiumIndexTask

`Gallop.TeamStadiumIndexTask$Deserialize @0x3902374` | 模式：? | key 数：2

## TeamStadiumOpponent

`Gallop.MsgPack.Formatters.TeamStadiumOpponentFormatter$Deserialize @0x39077f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | strength |
| 1 | opponent_viewer_id |
| 2 | evaluation_point |
| 3 | user_info |
| 4 | team_data_array |
| 5 | trained_chara_array |
| 6 | winning_reward_guarantee_status |

读类型：int32, nested, int64

## TeamStadiumOpponentListRequest

`Gallop.MsgPack.Formatters.TeamStadiumOpponentListRequestFormatter$Deserialize @0x3909618` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TeamStadiumOpponentListResponse

`Gallop.MsgPack.Formatters.TeamStadiumOpponentListResponseFormatter$Deserialize @0x390a858` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamStadiumOpponentListResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamStadiumOpponentListResponse_CommonResponseFormatter$Deserialize @0x390aff4` | 模式：? | key 数：0

## TeamStadiumOpponentListTask

`Gallop.TeamStadiumOpponentListTask$Deserialize @0x390bc0c` | 模式：? | key 数：0

## TeamStadiumRaceCharaResult

`Gallop.MsgPack.Formatters.TeamStadiumRaceCharaResultFormatter$Deserialize @0x390e5b8` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | frame_order |
| 2 | trained_chara_id |
| 3 | team_id |
| 4 | finish_order |
| 5 | finish_time |
| 6 | score_array |

## SingleModeTeamTeamRaceAnalyzeResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceAnalyzeResponseFormatter$Deserialize @0x393350c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamTeamRaceAnalyzeResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceAnalyzeResponse_CommonResponseFormatter$Deserialize @0x3933ca8` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamTeamRaceAnalyzeTask

`Gallop.SingleModeTeamTeamRaceAnalyzeTask$Deserialize @0x3934968` | 模式：? | key 数：0

## SingleModeTeamTeamRaceContinueRequest

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceContinueRequestFormatter$Deserialize @0x393651c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | continue_type |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeTeamTeamRaceContinueResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceContinueResponseFormatter$Deserialize @0x39377d4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamTeamRaceContinueResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceContinueResponse_CommonResponseFormatter$Deserialize @0x393838c` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamTeamRaceContinueTask

`Gallop.SingleModeTeamTeamRaceContinueTask$Deserialize @0x3939208` | 模式：? | key 数：0

## SingleModeTeamTeamRaceEndOutRequest

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceEndOutRequestFormatter$Deserialize @0x393acfc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested

## SingleModeTeamTeamRaceEndOutResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceEndOutResponseFormatter$Deserialize @0x393bf84` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeTeamTeamRaceEndOutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceEndOutResponse_CommonResponseFormatter$Deserialize @0x393cbfc` | 模式：? | key 数：2

## SingleModeTeamTeamRaceEndOutTask

`Gallop.SingleModeTeamTeamRaceEndOutTask$Deserialize @0x393dad4` | 模式：? | key 数：2

## SingleModeTeamTeamRaceEndRequest

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceEndRequestFormatter$Deserialize @0x393f5c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeTeamTeamRaceEndResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceEndResponseFormatter$Deserialize @0x3940850` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamTeamRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceEndResponse_CommonResponseFormatter$Deserialize @0x39412b0` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamTeamRaceEndTask

`Gallop.SingleModeTeamTeamRaceEndTask$Deserialize @0x394206c` | 模式：? | key 数：0

## SingleModeTeamTeamRaceOutRequest

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceOutRequestFormatter$Deserialize @0x3943b60` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeTeamTeamRaceOutResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceOutResponseFormatter$Deserialize @0x3944de8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamTeamRaceOutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceOutResponse_CommonResponseFormatter$Deserialize @0x3945900` | 模式：Map | key 数：0

读类型：int32, nested

## SingleModeTeamTeamRaceOutTask

`Gallop.SingleModeTeamTeamRaceOutTask$Deserialize @0x3946710` | 模式：? | key 数：0

## SingleModeTeamTeamRaceStartRequest

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceStartRequestFormatter$Deserialize @0x39482c4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_race_set_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeTeamTeamRaceStartResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceStartResponseFormatter$Deserialize @0x394957c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamTeamRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceStartResponse_CommonResponseFormatter$Deserialize @0x3949e7c` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamTeamRaceStartTask

`Gallop.SingleModeTeamTeamRaceStartTask$Deserialize @0x394ab60` | 模式：? | key 数：2

## RaceRewardData

`Gallop.MsgPack.Formatters.RaceRewardDataFormatter$Deserialize @0x39a15f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_type |
| 1 | item_id |
| 2 | item_num |

读类型：int32

## RaceRewardLimitData

`Gallop.MsgPack.Formatters.RaceRewardLimitDataFormatter$Deserialize @0x39a23e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | reward_id |
| 1 | item_type |
| 2 | item_id |
| 3 | item_num |
| 4 | rest_count |

读类型：int32

## RaceRewardLimitMoreData

`Gallop.MsgPack.Formatters.RaceRewardLimitMoreDataFormatter$Deserialize @0x39a2b5c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | reward_id |
| 1 | rest_count |

读类型：int32

## RaceRewardSetData

`Gallop.MsgPack.Formatters.RaceRewardSetDataFormatter$Deserialize @0x39a34c4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | reward_list |
| 1 | trainer_exp |
| 2 | love_point |
| 3 | trained_chara_param |

读类型：nested, int32

## RaceRotationInfo

`Gallop.MsgPack.Formatters.RaceRotationInfoFormatter$Deserialize @0x39a3db4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_race_num |
| 1 | race_condition_array |

读类型：int32, nested

## ShortEpisodeDataForDisplay

`Gallop.MsgPack.Formatters.ShortEpisodeDataForDisplayFormatter$Deserialize @0x3a20040` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## ShortEpisodeDataForRegist

`Gallop.MsgPack.Formatters.ShortEpisodeDataForRegistFormatter$Deserialize @0x3a205d4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## SingleModeStartTask

`Gallop.SingleModeStartTask$Deserialize @0x3aa117c` | 模式：? | key 数：0

## SingleModeSuccessionDressInfo

`Gallop.MsgPack.Formatters.SingleModeSuccessionDressInfoFormatter$Deserialize @0x3aa9548` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | dress_id |

读类型：int32

## SingleModeSuccessionEventInfo

`Gallop.MsgPack.Formatters.SingleModeSuccessionEventInfoFormatter$Deserialize @0x3aa9b24` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | effect_type |

读类型：int32

## HomeCharacterDressInfo

`Gallop.MsgPack.Formatters.HomeCharacterDressInfoFormatter$Deserialize @0x3ae01b0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | position1_chara_id |
| 1 | position2_chara_id |
| 2 | position3_chara_id |
| 3 | position4_chara_id |
| 4 | position1_cloth_id |
| 5 | position2_cloth_id |
| 6 | position3_cloth_id |
| 7 | position4_cloth_id |

读类型：int32

## HomePosterDataForDisplay

`Gallop.MsgPack.Formatters.HomePosterDataForDisplayFormatter$Deserialize @0x3af1f80` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## HomePosterDataForRegist

`Gallop.MsgPack.Formatters.HomePosterDataForRegistFormatter$Deserialize @0x3af2514` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## ResponseCommon

`Gallop.MsgPack.Formatters.ResponseCommonFormatter$Deserialize @0x3b42b88` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data_headers |

读类型：nested

## ResponseItem

`Gallop.MsgPack.Formatters.ResponseItemFormatter$Deserialize @0x3b43324` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_type |
| 1 | item_id |
| 2 | item_num |

读类型：int32

## RewardAddSupportCardNum

`Gallop.MsgPack.Formatters.RewardAddSupportCardNumFormatter$Deserialize @0x3b43c18` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |
| 1 | number |
| 2 | item_type |

读类型：int32

## RewardSummaryInfo

`Gallop.MsgPack.Formatters.RewardSummaryInfoFormatter$Deserialize @0x3b46384` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | add_present_num |
| 1 | add_item_list |
| 2 | add_card_list |
| 3 | add_card_bonus_info |
| 4 | add_support_card_list |
| 5 | add_support_card_num_array |
| 6 | add_chara_list |
| 7 | add_cloth_list |
| 8 | add_music_list |
| 9 | add_fcoin |
| 10 | add_honor_list |
| 11 | add_piece_list |
| 12 | add_total_fan |
| 13 | new_chara_profile_array |
| 14 | force_update_honor_id |
| 15 | add_memory_list |

读类型：int32, nested

## RoomMatchChangeAllowDisplayRequest

`Gallop.MsgPack.Formatters.RoomMatchChangeAllowDisplayRequestFormatter$Deserialize @0x3b4ec18` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |
| 1 | is_allow_display |

## RoomMatchChangeAllowDisplayResponse

`Gallop.MsgPack.Formatters.RoomMatchChangeAllowDisplayResponseFormatter$Deserialize @0x3b4fed0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchChangeAllowDisplayResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchChangeAllowDisplayResponse_CommonResponseFormatter$Deserialize @0x3b5066c` | 模式：Map | key 数：0

读类型：nested

## RoomMatchChangeAllowDisplayTask

`Gallop.RoomMatchChangeAllowDisplayTask$Deserialize @0x3b51284` | 模式：? | key 数：0

## RoomMatchChangeLockRaceResultRequest

`Gallop.MsgPack.Formatters.RoomMatchChangeLockRaceResultRequestFormatter$Deserialize @0x3b52f0c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | saved_room_id |
| 1 | register_id |
| 2 | lock_flag |

读类型：int32, nested, int64, uint64

## RoomMatchChangeLockRaceResultResponse

`Gallop.MsgPack.Formatters.RoomMatchChangeLockRaceResultResponseFormatter$Deserialize @0x3b54260` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchChangeLockRaceResultResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchChangeLockRaceResultResponse_CommonResponseFormatter$Deserialize @0x3b54ac0` | 模式：Map | key 数：0

读类型：int32, uint64

## RoomMatchChangeLockRaceResultTask

`Gallop.RoomMatchChangeLockRaceResultTask$Deserialize @0x3b556e8` | 模式：? | key 数：0

## EntryMobChara

`Gallop.MsgPack.Formatters.EntryMobCharaFormatter$Deserialize @0x3b65460` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | npc_id |
| 1 | rank |
| 2 | rank_score |
| 3 | running_style |

读类型：int32

## RaceSimulateData

`StandaloneSimulator.RaceSimulateData$Deserialize @0x3bc1404` | 模式：? | key 数：0

## RaceSimulateEventData

`StandaloneSimulator.RaceSimulateEventData$Deserialize @0x3bc353c` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | frameTime |
| 1 | type |
| 2 | param |

## RaceSimulateDataHeader

`StandaloneSimulator.RaceSimulateDataHeader$Deserialize @0x3bc360c` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | Version |

## RaceSimulateFrameData

`StandaloneSimulator.RaceSimulateFrameData$Deserialize @0x3bc4838` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | Time |
| 1 | HorseDataArray |

## RaceSimulateHorseFrameData

`StandaloneSimulator.RaceSimulateHorseFrameData$Deserialize @0x3bc4b28` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | Distance |
| 1 | LanePosition |
| 2 | Speed |
| 3 | Hp |
| 4 | TemptationMode |
| 5 | BlockFrontHorseIndex |

## RaceSimulateHorseResultData

`StandaloneSimulator.RaceSimulateHorseResultData$Deserialize @0x3bc5034` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | FinishOrder |
| 1 | FinishTime |
| 2 | FinishTimeRaw |
| 3 | FinishDiffTime |
| 4 | StartDelayTime |
| 5 | GutsOrder |
| 6 | WizOrder |
| 7 | LastSpurtStartDistance |
| 8 | RunningStyle |
| 9 | Defeat |

## RaceSimulateResult

`Gallop.MsgPack.Formatters.RaceSimulateResultFormatter$Deserialize @0x3bc6bac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | single_mode_chara_id |
| 2 | finish_order |
| 3 | time |
| 4 | popularity |
| 5 | popularity_mark_rank_array |
| 6 | score |

读类型：int64, int32, nested

## TransferRotationIndexResponse

`Gallop.MsgPack.Formatters.TransferRotationIndexResponseFormatter$Deserialize @0x3bd1a68` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TransferRotationIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.TransferRotationIndexResponse_CommonResponseFormatter$Deserialize @0x3bd22b8` | 模式：Map | key 数：0

读类型：int32, nested

## TransferRotationIndexTask

`Gallop.TransferRotationIndexTask$Deserialize @0x3bd2fc4` | 模式：? | key 数：2

读类型：nested

## TransferRotationInfo

`Gallop.MsgPack.Formatters.TransferRotationInfoFormatter$Deserialize @0x3bd3624` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | transfer_rotation_id |
| 1 | transfer_rotation_home_detail_info |

读类型：int32, nested

## TrophyCharaInfo

`Gallop.MsgPack.Formatters.TrophyCharaInfoFormatter$Deserialize @0x3bde83c` | 模式：? | key 数：4

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | win_count |

## TrophyNumInfo

`Gallop.MsgPack.Formatters.TrophyNumInfoFormatter$Deserialize @0x3bdf830` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | grade_1 |
| 1 | grade_2 |
| 2 | grade_3 |
| 3 | grade_ex |

读类型：int32

## TutorialGuideDataForDisplay

`Gallop.MsgPack.Formatters.TutorialGuideDataForDisplayFormatter$Deserialize @0x3be39d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## TutorialGuideDataForRegist

`Gallop.MsgPack.Formatters.TutorialGuideDataForRegistFormatter$Deserialize @0x3be3f6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## StoryEventUseStoryEventShioriRequest

`Gallop.MsgPack.Formatters.StoryEventUseStoryEventShioriRequestFormatter$Deserialize @0x3c4a410` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | story_event_id |

读类型：int32, nested, int64

## StoryEventUseStoryEventShioriResponse

`Gallop.MsgPack.Formatters.StoryEventUseStoryEventShioriResponseFormatter$Deserialize @0x3c4b698` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## StoryEventUseStoryEventShioriResponse_CommonResponse

`Gallop.MsgPack.Formatters.StoryEventUseStoryEventShioriResponse_CommonResponseFormatter$Deserialize @0x3c4c0f8` | 模式：? | key 数：2

## StoryEventUseStoryEventShioriTask

`Gallop.StoryEventUseStoryEventShioriTask$Deserialize @0x3c4ceb4` | 模式：? | key 数：0

## StoryEventUserInfo

`Gallop.MsgPack.Formatters.StoryEventUserInfoFormatter$Deserialize @0x3c4d524` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_point |
| 1 | roulette_coin_num |
| 2 | roulette_sheet_num |

## StoryExtraStoryData

`Gallop.MsgPack.Formatters.StoryExtraStoryDataFormatter$Deserialize @0x3c55da4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | Id |
| 1 | StoryExtraId |
| 2 | EpisodeIndexId |
| 3 | StoryType1 |
| 4 | StoryId1 |
| 5 | StoryType2 |
| 6 | StoryId2 |
| 7 | StoryType3 |
| 8 | StoryId3 |
| 9 | StoryType4 |
| 10 | StoryId4 |
| 11 | StoryType5 |
| 12 | StoryId5 |
| 13 | AddRewardCategory1 |
| 14 | AddRewardId1 |
| 15 | AddRewardNum1 |
| 16 | AddRewardCategory2 |
| 17 | AddRewardId2 |
| 18 | AddRewardNum2 |
| 19 | StartDate |
| 20 | NoticeEndDate |
| 21 | EndDate |

读类型：int32

## StoryFavorite

`Gallop.MsgPack.Formatters.StoryFavoriteFormatter$Deserialize @0x3c58a84` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_type |
| 1 | episode_id |
| 2 | is_mark |

读类型：int32

## TeamBuidingTeamInfo

`Gallop.MsgPack.Formatters.TeamBuidingTeamInfoFormatter$Deserialize @0x3c61e58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_id |
| 1 | viewer_id |
| 2 | user_name |
| 3 | honor_data |
| 4 | team_name |
| 5 | team_score |
| 6 | entry_chara_array |

读类型：int32, nested, int64

## TeamBuildingChangeCaptainRequest

`Gallop.MsgPack.Formatters.TeamBuildingChangeCaptainRequestFormatter$Deserialize @0x3c65c00` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | running_style |

读类型：int32, nested, int64

## TeamBuildingChangeCaptainResponse

`Gallop.MsgPack.Formatters.TeamBuildingChangeCaptainResponseFormatter$Deserialize @0x3c66eb8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingChangeCaptainResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingChangeCaptainResponse_CommonResponseFormatter$Deserialize @0x3c67878` | 模式：Map | key 数：0

读类型：nested, int32

## TeamBuildingChangeCaptainTask

`Gallop.TeamBuildingChangeCaptainTask$Deserialize @0x3c685ac` | 模式：? | key 数：0

## TeamBuildingChangeRunningStyleRequest

`Gallop.MsgPack.Formatters.TeamBuildingChangeRunningStyleRequestFormatter$Deserialize @0x3c6a140` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | running_style_info_array |

读类型：nested, int64, int32

## TeamBuildingChangeRunningStyleResponse

`Gallop.MsgPack.Formatters.TeamBuildingChangeRunningStyleResponseFormatter$Deserialize @0x3c6b484` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingChangeRunningStyleResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingChangeRunningStyleResponse_CommonResponseFormatter$Deserialize @0x3c6ba74` | 模式：Map | key 数：0

## TeamBuildingChangeRunningStyleTask

`Gallop.TeamBuildingChangeRunningStyleTask$Deserialize @0x3c6c59c` | 模式：? | key 数：0

## TeamBuildingChangeTeamNameRequest

`Gallop.MsgPack.Formatters.TeamBuildingChangeTeamNameRequestFormatter$Deserialize @0x3c6e108` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | name |

读类型：nested, int64, int32

## TeamBuildingChangeTeamNameResponse

`Gallop.MsgPack.Formatters.TeamBuildingChangeTeamNameResponseFormatter$Deserialize @0x3c6f434` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingChangeTeamNameResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingChangeTeamNameResponse_CommonResponseFormatter$Deserialize @0x3c6fbd0` | 模式：Map | key 数：0

读类型：nested

## TeamBuildingChangeTeamNameTask

`Gallop.TeamBuildingChangeTeamNameTask$Deserialize @0x3c707e8` | 模式：? | key 数：2

## TeamBuildingCollectionChara

`Gallop.MsgPack.Formatters.TeamBuildingCollectionCharaFormatter$Deserialize @0x3c70e58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | Id |
| 1 | TeamBuildingEventId |
| 2 | CharaId |
| 3 | ConditionType1 |
| 4 | BonusType1 |
| 5 | BonusValue1 |
| 6 | ConditionType2 |
| 7 | BonusType2 |
| 8 | BonusValue2 |

读类型：int32

## TeamEvaluationInfo

`Gallop.MsgPack.Formatters.TeamEvaluationInfoFormatter$Deserialize @0x3d02454` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_id |
| 1 | chara_id |
| 2 | member_state |
| 3 | soul_threshold_id |
| 4 | soul_event_state |

读类型：int32

## TeamParameterCode

`Gallop.MsgPack.Formatters.TeamParameterCodeFormatter$Deserialize @0x3d02bcc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | training_partner_id |
| 1 | code |

读类型：int32

## TeamSkillTips

`Gallop.MsgPack.Formatters.TeamSkillTipsFormatter$Deserialize @0x3d03698` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | training_partner_id |
| 1 | skill_tips_array |
| 2 | not_up_skill_tips_array |
| 3 | not_up_skill_id_array |

读类型：int32, nested

## TeamStadiumAddFanInfo

`Gallop.MsgPack.Formatters.TeamStadiumAddFanInfoFormatter$Deserialize @0x3d07be8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | add_fan |

读类型：int32

## TeamStadiumAllRaceEndRequest

`Gallop.MsgPack.Formatters.TeamStadiumAllRaceEndRequestFormatter$Deserialize @0x3d09d48` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TeamStadiumAllRaceEndResponse

`Gallop.MsgPack.Formatters.TeamStadiumAllRaceEndResponseFormatter$Deserialize @0x3d0af88` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## TeamStadiumAllRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamStadiumAllRaceEndResponse_CommonResponseFormatter$Deserialize @0x3d0ccb0` | 模式：? | key 数：0

## TeamStadiumAllRaceEndTask

`Gallop.TeamStadiumAllRaceEndTask$Deserialize @0x3d0e42c` | 模式：? | key 数：2

## TeamStadiumBonusData

`Gallop.MsgPack.Formatters.TeamStadiumBonusDataFormatter$Deserialize @0x3d0e9dc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | score_bonus_id |
| 1 | bonus_score |

## TeamStadiumBorderLine

`Gallop.MsgPack.Formatters.TeamStadiumBorderLineFormatter$Deserialize @0x3d0f35c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | promotion_rank |
| 1 | demotion_rank |
| 2 | keep_rank |
| 3 | promotion_point |
| 4 | demotion_point |
| 5 | keep_point |

读类型：int32

## TeamStadiumDecideFrameOrderRequest

`Gallop.MsgPack.Formatters.TeamStadiumDecideFrameOrderRequestFormatter$Deserialize @0x3d12314` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | opponent_strength |

读类型：int32, nested, int64

## CallPaymentStartDummyRequest

`Gallop.MsgPack.Formatters.CallPaymentStartDummyRequestFormatter$Deserialize @0x3d18bf4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | payment |
| 1 | isalertagree |
| 2 | isalertactive |

读类型：nested, int64, int32

## CallPaymentStartDummyResponse

`Gallop.MsgPack.Formatters.CallPaymentStartDummyResponseFormatter$Deserialize @0x3d19fb4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CallPaymentStartDummyResponse_CommonResponse

`Gallop.MsgPack.Formatters.CallPaymentStartDummyResponse_CommonResponseFormatter$Deserialize @0x3d1a754` | 模式：Map | key 数：0

读类型：int32

## CallPaymentStartDummyTask

`Gallop.CallPaymentStartDummyTask$Deserialize @0x3d1b320` | 模式：? | key 数：0

## JukeboxLike

`Gallop.MsgPack.Formatters.JukeboxLikeFormatter$Deserialize @0x3d5cd48` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | request_id |
| 1 | sort_id |
| 2 | like_chara_id |
| 3 | like_viewer_id |

## JukeboxPlayUserRequestRequest

`Gallop.MsgPack.Formatters.JukeboxPlayUserRequestRequestFormatter$Deserialize @0x3d6379c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | music_id |
| 1 | music_size |

读类型：int32, nested, int64

## JukeboxPlayUserRequestResponse

`Gallop.MsgPack.Formatters.JukeboxPlayUserRequestResponseFormatter$Deserialize @0x3d64a54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## JukeboxPlayUserRequestResponse_CommonResponse

`Gallop.MsgPack.Formatters.JukeboxPlayUserRequestResponse_CommonResponseFormatter$Deserialize @0x3d65140` | 模式：Map | key 数：0

读类型：int32

## JukeboxPlayUserRequestTask

`Gallop.JukeboxPlayUserRequestTask$Deserialize @0x3d65cc4` | 模式：? | key 数：2

## JukeboxRequest

`Gallop.MsgPack.Formatters.JukeboxRequestFormatter$Deserialize @0x3d66614` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | request_id |
| 1 | request_type |
| 2 | request_value |
| 3 | requester_id |
| 4 | music_id |
| 5 | request_time |

读类型：int32, uint64, nested

## RaceHorseDataRaceResult

`Gallop.MsgPack.Formatters.RaceHorseDataRaceResultFormatter$Deserialize @0x3dce67c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | turn |
| 1 | program_id |
| 2 | result_rank |

## RaceInstanceInfo

`Gallop.MsgPack.Formatters.RaceInstanceInfoFormatter$Deserialize @0x3dd96ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_instance_id |
| 1 | trophy_chara_info_array |

读类型：int32, nested

## EvaluationInfo

`Gallop.MsgPack.Formatters.EvaluationInfoFormatter$Deserialize @0x3de366c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_id |
| 1 | evaluation |
| 2 | is_outing |
| 3 | story_step |
| 4 | is_appear |
| 5 | group_outing_info_array |

读类型：int32, nested

## EventChoiceReward

`Gallop.MsgPack.Formatters.EventChoiceRewardFormatter$Deserialize @0x3de87b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | select_index |
| 1 | gain_param_array |

读类型：int32, nested

## EventChoiceRewardGainParam

`Gallop.MsgPack.Formatters.EventChoiceRewardGainParamFormatter$Deserialize @0x3de9054` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | display_id |
| 1 | effect_value_0 |
| 2 | effect_value_1 |
| 3 | effect_value_2 |

读类型：int32

## EventContentsInfo

`Gallop.MsgPack.Formatters.EventContentsInfoFormatter$Deserialize @0x3de9fcc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |
| 1 | show_clear |
| 2 | show_clear_sort_id |
| 3 | choice_array |
| 4 | is_effected_multi_chara |
| 5 | tips_training_partner_id |

读类型：int32, nested, bool

## EventSkill

`Gallop.MsgPack.Formatters.EventSkillFormatter$Deserialize @0x3deb920` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | story_id |
| 1 | skill_id_array |

读类型：int32, nested

## ChampionsUserChara

`Gallop.MsgPack.Formatters.ChampionsUserCharaFormatter$Deserialize @0x3e9ce50` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | race_cloth_id |
| 2 | nick_name_id |
| 3 | team_member_id |

## ChampionsUserCharaTop

`Gallop.MsgPack.Formatters.ChampionsUserCharaTopFormatter$Deserialize @0x3e9d7b8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | chara_id |
| 2 | race_cloth_id |
| 3 | nick_name_id |
| 4 | team_member_id |

## UserSupportCard

`Gallop.MsgPack.Formatters.UserSupportCardFormatter$Deserialize @0x3eadd80` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | support_card_id |
| 2 | exp |
| 3 | limit_break_count |
| 4 | favorite_flag |
| 5 | stock |
| 6 | possess_time |

## UserTrainedCharaAtFriend

`Gallop.MsgPack.Formatters.UserTrainedCharaAtFriendFormatter$Deserialize @0x3eaf638` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | trained_chara_id |
| 2 | card_id |
| 3 | rank_score |
| 4 | rank |
| 5 | proper_distance_short |
| 6 | proper_distance_mile |
| 7 | proper_distance_middle |
| 8 | proper_distance_long |
| 9 | proper_running_style_nige |
| 10 | proper_running_style_senko |
| 11 | proper_running_style_sashi |
| 12 | proper_running_style_oikomi |
| 13 | proper_ground_turf |
| 14 | proper_ground_dirt |
| 15 | rarity |
| 16 | talent_level |
| 17 | register_time |
| 18 | factor_info_array |
| 19 | factor_extend_array |
| 20 | skill_count |

读类型：int64, int32, nested

## UserTrophyInfo

`Gallop.MsgPack.Formatters.UserTrophyInfoFormatter$Deserialize @0x3eb0560` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trophy_id |
| 1 | create_time |
| 2 | race_instance_info_array |

读类型：int32, nested

## ValentineIndexRequest

`Gallop.MsgPack.Formatters.ValentineIndexRequestFormatter$Deserialize @0x3eb5610` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |

读类型：int32, nested, int64

## ValentineIndexResponse

`Gallop.MsgPack.Formatters.ValentineIndexResponseFormatter$Deserialize @0x3eb6898` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ValentineIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.ValentineIndexResponse_CommonResponseFormatter$Deserialize @0x3eb7034` | 模式：Map | key 数：0

读类型：nested

## ValentineIndexTask

`Gallop.ValentineIndexTask$Deserialize @0x3eb7c4c` | 模式：? | key 数：2

读类型：nested

## ValentineReceiveHistoryData

`Gallop.MsgPack.Formatters.ValentineReceiveHistoryDataFormatter$Deserialize @0x3eb82ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | received_time |

读类型：int32, nested

## ValentineReceiveHistoryRequest

`Gallop.MsgPack.Formatters.ValentineReceiveHistoryRequestFormatter$Deserialize @0x3eb9e58` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ValentineReceiveHistoryResponse

`Gallop.MsgPack.Formatters.ValentineReceiveHistoryResponseFormatter$Deserialize @0x3ebb098` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## ValentineReceiveHistoryResponse_CommonResponse

`Gallop.MsgPack.Formatters.ValentineReceiveHistoryResponse_CommonResponseFormatter$Deserialize @0x3ebb978` | 模式：? | key 数：0

## ValentineReceiveHistoryTask

`Gallop.ValentineReceiveHistoryTask$Deserialize @0x3ebc644` | 模式：? | key 数：0

## ValentineReceivedData

`Gallop.MsgPack.Formatters.ValentineReceivedDataFormatter$Deserialize @0x3ebce94` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | last_received_time |
| 1 | card_id_list |
| 2 | received_card_id_history |

## ValentineSpecialReceivedData

`Gallop.MsgPack.Formatters.ValentineSpecialReceivedDataFormatter$Deserialize @0x3ebd91c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | last_received_time |
| 1 | card_id_list |
| 2 | special_item_unconditional_receive_flag |

## ValentineSpecialRequest

`Gallop.MsgPack.Formatters.ValentineSpecialRequestFormatter$Deserialize @0x3ebf658` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |

读类型：int32, nested, int64

## ValentineSpecialResponse

`Gallop.MsgPack.Formatters.ValentineSpecialResponseFormatter$Deserialize @0x3ec08e0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ValentineSpecialResponse_CommonResponse

`Gallop.MsgPack.Formatters.ValentineSpecialResponse_CommonResponseFormatter$Deserialize @0x3ec107c` | 模式：Map | key 数：0

读类型：nested

## ValentineSpecialTask

`Gallop.ValentineSpecialTask$Deserialize @0x3ec1c94` | 模式：? | key 数：0

## NoReceivePresentNum

`Gallop.MsgPack.Formatters.NoReceivePresentNumFormatter$Deserialize @0x3f7fd90` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | no_time_limit_present_num |
| 1 | time_limit_present_num |

读类型：int32

## SupportCardStrengthenResponse_CommonResponse

`Gallop.MsgPack.Formatters.SupportCardStrengthenResponse_CommonResponseFormatter$Deserialize @0x3f85304` | 模式：Map | key 数：0

读类型：nested

## SupportCardStrengthenTask

`Gallop.SupportCardStrengthenTask$Deserialize @0x3f86090` | 模式：? | key 数：10

## TalkData

`Gallop.MsgPack.Formatters.TalkDataFormatter$Deserialize @0x3f8cfdc` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | story_id |
| 1 | is_open |

## TalkGalleryIndexRequest

`Gallop.MsgPack.Formatters.TalkGalleryIndexRequestFormatter$Deserialize @0x3f92878` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TalkGalleryIndexResponse

`Gallop.MsgPack.Formatters.TalkGalleryIndexResponseFormatter$Deserialize @0x3f93ab8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TalkGalleryIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.TalkGalleryIndexResponse_CommonResponseFormatter$Deserialize @0x3f940a8` | 模式：Map | key 数：0

## TalkGalleryIndexTask

`Gallop.TalkGalleryIndexTask$Deserialize @0x3f94bd0` | 模式：? | key 数：2

## TalkGalleryList

`Gallop.MsgPack.Formatters.TalkGalleryListFormatter$Deserialize @0x3f95180` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | home_story_trigger_id |
| 1 | new_flag |

读类型：int32

## SingleModeRaceStartRequest

`Gallop.MsgPack.Formatters.SingleModeRaceStartRequestFormatter$Deserialize @0x3fc0cec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_short |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeRaceStartResponse

`Gallop.MsgPack.Formatters.SingleModeRaceStartResponseFormatter$Deserialize @0x3fc1fa4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeRaceStartResponse_CommonResponseFormatter$Deserialize @0x3fc28a4` | 模式：Map | key 数：0

读类型：nested

## SingleModeRaceStartTask

`Gallop.SingleModeRaceStartTask$Deserialize @0x3fc3588` | 模式：? | key 数：2

## SingleModeRentalSuccessionChara

`Gallop.MsgPack.Formatters.SingleModeRentalSuccessionCharaFormatter$Deserialize @0x3fc3cb0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | trained_chara_id |
| 2 | is_circle_member |
| 3 | is_event_rental |

读类型：int64, int32, bool

## SingleModeReservedRaceDeck

`Gallop.MsgPack.Formatters.SingleModeReservedRaceDeckFormatter$Deserialize @0x3fc48bc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | deck_num |
| 1 | deck_name |
| 2 | race_array |

读类型：int32, nested

## SingleModeReservedRace

`Gallop.MsgPack.Formatters.SingleModeReservedRaceFormatter$Deserialize @0x3fc50ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | year |
| 1 | program_id |

读类型：int32

## SingleModeReservedRaceInfo

`Gallop.MsgPack.Formatters.SingleModeReservedRaceInfoFormatter$Deserialize @0x3fc58ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | default_deck_num |
| 1 | needs_default_confirm |
| 2 | reserved_race_array |

读类型：int32, nested

## SingleModeResultBonusEffect

`Gallop.MsgPack.Formatters.SingleModeResultBonusEffectFormatter$Deserialize @0x3fc6018` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_type |
| 1 | effect_value |

读类型：int32

## HeroesStage1HonorSelectCharaListRequest

`Gallop.MsgPack.Formatters.HeroesStage1HonorSelectCharaListRequestFormatter$Deserialize @0x3fe8fa0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## HeroesStage1HonorSelectCharaListResponse

`Gallop.MsgPack.Formatters.HeroesStage1HonorSelectCharaListResponseFormatter$Deserialize @0x3fea1e0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesStage1HonorSelectCharaListResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1HonorSelectCharaListResponse_CommonResponseFormatter$Deserialize @0x3feab80` | 模式：Map | key 数：0

读类型：nested, int32

## HeroesStage1HonorSelectCharaListTask

`Gallop.HeroesStage1HonorSelectCharaListTask$Deserialize @0x3feb89c` | 模式：? | key 数：0

## HeroesStage1HonorSelectCharaRequest

`Gallop.MsgPack.Formatters.HeroesStage1HonorSelectCharaRequestFormatter$Deserialize @0x3fed390` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |

读类型：int32, nested, int64

## HeroesStage1HonorSelectCharaResponse

`Gallop.MsgPack.Formatters.HeroesStage1HonorSelectCharaResponseFormatter$Deserialize @0x3fee618` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesStage1HonorSelectCharaResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1HonorSelectCharaResponse_CommonResponseFormatter$Deserialize @0x3feed04` | 模式：Map | key 数：0

读类型：int32

## HeroesStage1HonorSelectCharaTask

`Gallop.HeroesStage1HonorSelectCharaTask$Deserialize @0x3fef888` | 模式：? | key 数：0

## HeroesStage1ResumeRequest

`Gallop.MsgPack.Formatters.HeroesStage1ResumeRequestFormatter$Deserialize @0x40155e4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## HeroesStage1ResumeResponse

`Gallop.MsgPack.Formatters.HeroesStage1ResumeResponseFormatter$Deserialize @0x4016824` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesStage1ResumeResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1ResumeResponse_CommonResponseFormatter$Deserialize @0x40173fc` | 模式：Map | key 数：0

读类型：int32, nested

## HeroesStage1ResumeTask

`Gallop.HeroesStage1ResumeTask$Deserialize @0x4018244` | 模式：? | key 数：0

## HeroesStage1SetOptionRequest

`Gallop.MsgPack.Formatters.HeroesStage1SetOptionRequestFormatter$Deserialize @0x4019d38` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | option_deny_final_stage_flag |

读类型：int32, nested, int64

## HeroesStage1SetOptionResponse

`Gallop.MsgPack.Formatters.HeroesStage1SetOptionResponseFormatter$Deserialize @0x401afc0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## HeroesStage1SetOptionResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1SetOptionResponse_CommonResponseFormatter$Deserialize @0x401b5b0` | 模式：? | key 数：0

## HeroesStage1SetOptionTask

`Gallop.HeroesStage1SetOptionTask$Deserialize @0x401c0d8` | 模式：? | key 数：0

## HeroesStage1StartSetRequest

`Gallop.MsgPack.Formatters.HeroesStage1StartSetRequestFormatter$Deserialize @0x401dc6c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id_array |

## HeroesStage1StartSetResponse

`Gallop.MsgPack.Formatters.HeroesStage1StartSetResponseFormatter$Deserialize @0x401efb0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## HeroesStage1StartSetResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1StartSetResponse_CommonResponseFormatter$Deserialize @0x401f74c` | 模式：Map | key 数：0

读类型：nested

## HeroesStage1StartSetTask

`Gallop.HeroesStage1StartSetTask$Deserialize @0x4020364` | 模式：? | key 数：0

## HeroesTeamInfo

`Gallop.MsgPack.Formatters.HeroesTeamInfoFormatter$Deserialize @0x4027164` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_id |
| 1 | viewer_id |
| 2 | user_name |
| 3 | honor_data |
| 4 | team_name |
| 5 | league_score |
| 6 | member_array |
| 7 | chara_race_stats_array |

读类型：int32, nested, int64

## BUMA_GetServerListRequest

`Gallop.MsgPack.Formatters.BUMA_GetServerListRequestFormatter$Deserialize @0x40629d8` | 模式：Map | key 数：0

读类型：int64, nested, int32

## BUMA_GetServerListResponse

`Gallop.MsgPack.Formatters.BUMA_GetServerListResponseFormatter$Deserialize @0x4063c18` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## BUMA_GetServerListResponse_CommonResponse

`Gallop.MsgPack.Formatters.BUMA_GetServerListResponse_CommonResponseFormatter$Deserialize @0x40644f8` | 模式：Map | key 数：0

读类型：nested

## BUMA_GetServerListTask

`Gallop.BUMA_GetServerListTask$Deserialize @0x40651c4` | 模式：? | key 数：0

## BUMA_UploadClickPointDataRequest

`Gallop.MsgPack.Formatters.BUMA_UploadClickPointDataRequestFormatter$Deserialize @0x4066e4c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | type |
| 1 | act_type |
| 2 | target_id |

读类型：int32, nested, int64

## BUMA_UploadClickPointDataResponse

`Gallop.MsgPack.Formatters.BUMA_UploadClickPointDataResponseFormatter$Deserialize @0x4068194` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## BUMA_UploadClickPointDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.BUMA_UploadClickPointDataResponse_CommonResponseFormatter$Deserialize @0x40689f4` | 模式：Map | key 数：0

读类型：int32, nested

## BUMA_UploadClickPointDataTask

`Gallop.BUMA_UploadClickPointDataTask$Deserialize @0x4069650` | 模式：? | key 数：0

## BadConditionGuardInfo

`Gallop.MsgPack.Formatters.BadConditionGuardInfoFormatter$Deserialize @0x406b95c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_effect_id |
| 1 | target_chara_effect_id |

读类型：int32

## BannerUrlRequest

`Gallop.MsgPack.Formatters.BannerUrlRequestFormatter$Deserialize @0x4070d7c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | banner_id |

读类型：int32, nested, int64

## BannerUrlResponse

`Gallop.MsgPack.Formatters.BannerUrlResponseFormatter$Deserialize @0x4072004` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## BannerUrlResponse_CommonResponse

`Gallop.MsgPack.Formatters.BannerUrlResponse_CommonResponseFormatter$Deserialize @0x40727a0` | 模式：Map | key 数：0

读类型：nested

## BannerUrlTask

`Gallop.BannerUrlTask$Deserialize @0x40733b8` | 模式：? | key 数：0

## BestRankInfo

`Gallop.MsgPack.Formatters.BestRankInfoFormatter$Deserialize @0x4073c88` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_instance_id |
| 1 | best_rank |

读类型：int32

## TutorialRequest

`Gallop.MsgPack.Formatters.TutorialRequestFormatter$Deserialize @0x407d388` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | step |

读类型：int32, nested, int64

## TutorialResponse

`Gallop.MsgPack.Formatters.TutorialResponseFormatter$Deserialize @0x407e610` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TutorialResponse_CommonResponse

`Gallop.MsgPack.Formatters.TutorialResponse_CommonResponseFormatter$Deserialize @0x407ec00` | 模式：Map | key 数：0

## TutorialSingleModeFinishRequest

`Gallop.MsgPack.Formatters.TutorialSingleModeFinishRequestFormatter$Deserialize @0x4087f04` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TutorialSingleModeFinishResponse

`Gallop.MsgPack.Formatters.TutorialSingleModeFinishResponseFormatter$Deserialize @0x4089144` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TutorialSingleModeFinishResponse_CommonResponse

`Gallop.MsgPack.Formatters.TutorialSingleModeFinishResponse_CommonResponseFormatter$Deserialize @0x408a3ec` | 模式：Map | key 数：0

读类型：nested, int32

## TutorialSingleModeFinishTask

`Gallop.TutorialSingleModeFinishTask$Deserialize @0x408b628` | 模式：? | key 数：0

## TutorialSkipRequest

`Gallop.MsgPack.Formatters.TutorialSkipRequestFormatter$Deserialize @0x408e740` | 模式：? | key 数：0

## TutorialSkipResponse

`Gallop.MsgPack.Formatters.TutorialSkipResponseFormatter$Deserialize @0x408f980` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TutorialSkipResponse_CommonResponse

`Gallop.MsgPack.Formatters.TutorialSkipResponse_CommonResponseFormatter$Deserialize @0x409006c` | 模式：Map | key 数：0

读类型：int32

## TutorialSkipTask

`Gallop.TutorialSkipTask$Deserialize @0x4090bf0` | 模式：? | key 数：2

## TutorialTask

`Gallop.TutorialTask$Deserialize @0x40916dc` | 模式：? | key 数：0

## SingleModeSportUseItemRequest

`Gallop.MsgPack.Formatters.SingleModeSportUseItemRequestFormatter$Deserialize @0x40d55ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |
| 1 | select_id_1 |
| 2 | select_id_2 |
| 3 | select_id_3 |
| 4 | current_num |
| 5 | current_turn |

读类型：int32, nested, int64

## SingleModeSportUseItemResponse

`Gallop.MsgPack.Formatters.SingleModeSportUseItemResponseFormatter$Deserialize @0x40d69b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportUseItemResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportUseItemResponse_CommonResponseFormatter$Deserialize @0x40d7418` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportUseItemTask

`Gallop.SingleModeSportUseItemTask$Deserialize @0x40d81d4` | 模式：? | key 数：2

## SingleModeStartChara

`Gallop.MsgPack.Formatters.SingleModeStartCharaFormatter$Deserialize @0x40d938c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | support_card_ids |
| 2 | friend_support_card_info |
| 3 | succession_trained_chara_id_1 |
| 4 | succession_trained_chara_id_2 |
| 5 | rental_succession_trained_chara |
| 6 | scenario_id |
| 7 | selected_difficulty_info |
| 8 | select_deck_id |
| 9 | boost_story_event_id |
| 10 | boost_factor_research_event_id |
| 11 | training_challenge_mode |
| 12 | campaign_rental_support_card_id_array |
| 13 | running_style |

读类型：int32, nested

## SingleModeStartCommon

`Gallop.MsgPack.Formatters.SingleModeStartCommonFormatter$Deserialize @0x40db06c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_info |
| 1 | race_condition_array |
| 2 | home_info |
| 3 | unchecked_event_array |
| 4 | tp_info |
| 5 | user_item_array |
| 6 | add_trained_chara_array |
| 7 | reserved_race_array |
| 8 | mission_list |
| 9 | story_event_mission_list |
| 10 | story_event_chara_bonus_list |
| 11 | race_random_program_array |

## SingleModeStartDressInfo

`Gallop.MsgPack.Formatters.SingleModeStartDressInfoFormatter$Deserialize @0x40dc074` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | single_mode_chara_dress_id |
| 1 | succession_info |

## SingleModeStartRequestCommon

`Gallop.MsgPack.Formatters.SingleModeStartRequestCommonFormatter$Deserialize @0x40dd240` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | start_chara |
| 1 | tp_info |
| 2 | current_money |
| 3 | use_tp |
| 4 | current_succession_rank_point |

## SingleModeStartRequest

`Gallop.MsgPack.Formatters.SingleModeStartRequestFormatter$Deserialize @0x40df2a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | start_chara |
| 1 | tp_info |
| 2 | use_tp |
| 3 | current_money |
| 4 | current_succession_rank_point |

读类型：nested, int32

## SingleModeStartResponse

`Gallop.MsgPack.Formatters.SingleModeStartResponseFormatter$Deserialize @0x40e0734` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeStartResponse_CommonResponseFormatter$Deserialize @0x40e1034` | 模式：Map | key 数：0

读类型：nested

## ExchangeItemInfoExParam

`Gallop.MsgPack.Formatters.ExchangeItemInfoExParamFormatter$Deserialize @0x4131c28` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | open_count |

读类型：int32

## ExchangeItemInfo

`Gallop.MsgPack.Formatters.ExchangeItemInfoFormatter$Deserialize @0x41323d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | exchange_id |
| 1 | count |
| 2 | ex_param |

读类型：int32, nested

## ExtraStoryData

`Gallop.MsgPack.Formatters.ExtraStoryDataFormatter$Deserialize @0x413a6c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | story_event |
| 1 | story_event_shiori_data |
| 2 | story_extra |

读类型：nested

## ExtraStoryFirstClearRequest

`Gallop.MsgPack.Formatters.ExtraStoryFirstClearRequestFormatter$Deserialize @0x413c48c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |

## ExtraStoryFirstClearResponse

`Gallop.MsgPack.Formatters.ExtraStoryFirstClearResponseFormatter$Deserialize @0x413d714` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## ExtraStoryFirstClearResponse_CommonResponse

`Gallop.MsgPack.Formatters.ExtraStoryFirstClearResponse_CommonResponseFormatter$Deserialize @0x413e2cc` | 模式：? | key 数：0

## ExtraStoryFirstClearTask

`Gallop.ExtraStoryFirstClearTask$Deserialize @0x413f148` | 模式：? | key 数：6

## StartDashExchange

`Gallop.MsgPack.Formatters.StartDashExchangeFormatter$Deserialize @0x4147c30` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |
| 1 | lineup_time |

读类型：int32, nested

## StartDashExchangePayment

`Gallop.MsgPack.Formatters.StartDashExchangePaymentFormatter$Deserialize @0x4148408` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | product_master_id |
| 1 | lineup_time |

读类型：int32, nested

## StartTrainedChara

`Gallop.MsgPack.Formatters.StartTrainedCharaFormatter$Deserialize @0x4148b30` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | count |

读类型：int32

## StoryDirectEventReward

`Gallop.MsgPack.Formatters.StoryDirectEventRewardFormatter$Deserialize @0x4158f6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |
| 1 | gain_id |
| 2 | gain_type |
| 3 | gain_value_1 |
| 4 | gain_value_2 |
| 5 | gain_value_3 |
| 6 | gain_value_4 |

读类型：int32

## StoryDirectSkillSet

`Gallop.MsgPack.Formatters.StoryDirectSkillSetFormatter$Deserialize @0x41598d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |
| 1 | skill_set |
| 2 | skill_id |
| 3 | add_skill_discount |

读类型：int32

## StoryEventAddPointSummary

`Gallop.MsgPack.Formatters.StoryEventAddPointSummaryFormatter$Deserialize @0x415a4c0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | total |
| 1 | rank_score |
| 2 | nickname_bonus |
| 3 | card_bonus |
| 4 | support_card_bonus |
| 5 | win_num_bonus |

读类型：int32

## HomeStoryDataForDisplay

`Gallop.MsgPack.Formatters.HomeStoryDataForDisplayFormatter$Deserialize @0x419fb54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## HomeStoryDataForRegist

`Gallop.MsgPack.Formatters.HomeStoryDataForRegistFormatter$Deserialize @0x41a00e8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## CollectRaidStoryClearRequest

`Gallop.MsgPack.Formatters.CollectRaidStoryClearRequestFormatter$Deserialize @0x41cb5bc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |

## CollectRaidStoryClearResponse

`Gallop.MsgPack.Formatters.CollectRaidStoryClearResponseFormatter$Deserialize @0x41cc844` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## CollectRaidStoryClearResponse_CommonResponse

`Gallop.MsgPack.Formatters.CollectRaidStoryClearResponse_CommonResponseFormatter$Deserialize @0x41cce34` | 模式：? | key 数：0

## CollectRaidStoryClearTask

`Gallop.CollectRaidStoryClearTask$Deserialize @0x41cd95c` | 模式：? | key 数：0

## CollectedPlushie

`Gallop.MsgPack.Formatters.CollectedPlushieFormatter$Deserialize @0x41d700c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | dress_id |
| 2 | appearance |
| 3 | count |
| 4 | first_acquired_time |

读类型：int32

## GachaExecResponse_CommonResponse

`Gallop.MsgPack.Formatters.GachaExecResponse_CommonResponseFormatter$Deserialize @0x41f5f5c` | 模式：Map | key 数：0

读类型：nested

## GachaExecTask

`Gallop.GachaExecTask$Deserialize @0x41f7010` | 模式：? | key 数：3

## GachaGetHistoryRequest

`Gallop.MsgPack.Formatters.GachaGetHistoryRequestFormatter$Deserialize @0x42006e8` | 模式：Map | key 数：0

读类型：int64, nested, int32

## GachaGetHistoryResponse

`Gallop.MsgPack.Formatters.GachaGetHistoryResponseFormatter$Deserialize @0x4201928` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## GachaGetHistoryResponse_CommonResponse

`Gallop.MsgPack.Formatters.GachaGetHistoryResponse_CommonResponseFormatter$Deserialize @0x4202228` | 模式：Map | key 数：0

读类型：nested

## GachaGetHistoryTask

`Gallop.GachaGetHistoryTask$Deserialize @0x4202f0c` | 模式：? | key 数：0

## GachaGetPrizeHistoryRequest

`Gallop.MsgPack.Formatters.GachaGetPrizeHistoryRequestFormatter$Deserialize @0x4204a00` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gacha_id |

读类型：int32, nested, int64

## GachaGetPrizeHistoryResponse

`Gallop.MsgPack.Formatters.GachaGetPrizeHistoryResponseFormatter$Deserialize @0x4205c88` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## GachaGetPrizeHistoryResponse_CommonResponse

`Gallop.MsgPack.Formatters.GachaGetPrizeHistoryResponse_CommonResponseFormatter$Deserialize @0x4206424` | 模式：Map | key 数：0

读类型：nested

## GachaGetPrizeHistoryTask

`Gallop.GachaGetPrizeHistoryTask$Deserialize @0x420703c` | 模式：? | key 数：2

## GachaGroupInfo

`Gallop.MsgPack.Formatters.GachaGroupInfoFormatter$Deserialize @0x42075ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | group_id |
| 1 | remain_draw_num |

读类型：int32

## GalleryEventContentsInfo

`Gallop.MsgPack.Formatters.GalleryEventContentsInfoFormatter$Deserialize @0x4218a14` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |
| 1 | choice_array |
| 2 | month |
| 3 | race_id |

读类型：int32, nested

## GalleryPlayEventRequest

`Gallop.MsgPack.Formatters.GalleryPlayEventRequestFormatter$Deserialize @0x421d228` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | story_id |

## GalleryPlayEventResponse

`Gallop.MsgPack.Formatters.GalleryPlayEventResponseFormatter$Deserialize @0x421e4b0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## GalleryPlayEventResponse_CommonResponse

`Gallop.MsgPack.Formatters.GalleryPlayEventResponse_CommonResponseFormatter$Deserialize @0x421ee78` | 模式：? | key 数：0

## GalleryPlayEventTask

`Gallop.GalleryPlayEventTask$Deserialize @0x421fb70` | 模式：? | key 数：0

## GallerySaveGalleryDataRequest

`Gallop.MsgPack.Formatters.GallerySaveGalleryDataRequestFormatter$Deserialize @0x42215a4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## GallerySaveGalleryDataResponse

`Gallop.MsgPack.Formatters.GallerySaveGalleryDataResponseFormatter$Deserialize @0x42227e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## GallerySaveGalleryDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.GallerySaveGalleryDataResponse_CommonResponseFormatter$Deserialize @0x4222dd4` | 模式：Map | key 数：0

## GallerySaveGalleryDataTask

`Gallop.GallerySaveGalleryDataTask$Deserialize @0x42238fc` | 模式：? | key 数：0

## TitleOpVersionUpdateRequest

`Gallop.MsgPack.Formatters.TitleOpVersionUpdateRequestFormatter$Deserialize @0x42955a4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TitleOpVersionUpdateResponse

`Gallop.MsgPack.Formatters.TitleOpVersionUpdateResponseFormatter$Deserialize @0x42967e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TitleOpVersionUpdateResponse_CommonResponse

`Gallop.MsgPack.Formatters.TitleOpVersionUpdateResponse_CommonResponseFormatter$Deserialize @0x4296ed0` | 模式：Map | key 数：0

读类型：int32

## TitleOpVersionUpdateTask

`Gallop.TitleOpVersionUpdateTask$Deserialize @0x4297a54` | 模式：? | key 数：2

读类型：nested

## TeamStadiumDecideFrameOrderResponse

`Gallop.MsgPack.Formatters.TeamStadiumDecideFrameOrderResponseFormatter$Deserialize @0x4298164` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamStadiumDecideFrameOrderResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamStadiumDecideFrameOrderResponse_CommonResponseFormatter$Deserialize @0x4298f14` | 模式：Map | key 数：0

读类型：nested, int32

## TeamStadiumDecideFrameOrderTask

`Gallop.TeamStadiumDecideFrameOrderTask$Deserialize @0x4299f4c` | 模式：? | key 数：0

## TeamStadiumFrameOrder

`Gallop.MsgPack.Formatters.TeamStadiumFrameOrderFormatter$Deserialize @0x42a5e58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | distance_type |
| 1 | race_order |
| 2 | random_info_array |

读类型：int32, nested

## TrainingChallengeExamSelectResponse

`Gallop.MsgPack.Formatters.TrainingChallengeExamSelectResponseFormatter$Deserialize @0x42f00ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TrainingChallengeExamSelectResponse_CommonResponse

`Gallop.MsgPack.Formatters.TrainingChallengeExamSelectResponse_CommonResponseFormatter$Deserialize @0x42f069c` | 模式：Map | key 数：0

## TrainingChallengeExamSelectTask

`Gallop.TrainingChallengeExamSelectTask$Deserialize @0x42f126c` | 模式：? | key 数：0

## TrainingChallengeGetRankingRequest

`Gallop.MsgPack.Formatters.TrainingChallengeGetRankingRequestFormatter$Deserialize @0x42f2ca0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TrainingChallengeGetRankingResponse

`Gallop.MsgPack.Formatters.TrainingChallengeGetRankingResponseFormatter$Deserialize @0x42f3ee0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TrainingChallengeGetRankingResponse_CommonResponse

`Gallop.MsgPack.Formatters.TrainingChallengeGetRankingResponse_CommonResponseFormatter$Deserialize @0x42f467c` | 模式：Map | key 数：0

读类型：nested

## TrainingChallengeGetRankingTask

`Gallop.TrainingChallengeGetRankingTask$Deserialize @0x42f5294` | 模式：? | key 数：0

## TrainingChallengeIndexRequest

`Gallop.MsgPack.Formatters.TrainingChallengeIndexRequestFormatter$Deserialize @0x42f71f0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TrainingChallengeIndexResponse

`Gallop.MsgPack.Formatters.TrainingChallengeIndexResponseFormatter$Deserialize @0x42f8430` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TrainingChallengeIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.TrainingChallengeIndexResponse_CommonResponseFormatter$Deserialize @0x42f9020` | 模式：Map | key 数：0

读类型：int32, nested, bool

## TrainingChallengeIndexTask

`Gallop.TrainingChallengeIndexTask$Deserialize @0x42f9e7c` | 模式：? | key 数：0

## TrainingChallengeRankUser

`Gallop.MsgPack.Formatters.TrainingChallengeRankUserFormatter$Deserialize @0x42fd5ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | name |
| 2 | score |
| 3 | exam_id |
| 4 | trained_chara |

读类型：int64, nested, int32

## TrainingChallengeResult

`Gallop.MsgPack.Formatters.TrainingChallengeResultFormatter$Deserialize @0x42ff2c0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | exam_id |
| 2 | next_exam_id |
| 3 | score_summary |
| 4 | reward_summary_info |
| 5 | reward_list |
| 6 | event_user_info |
| 7 | training_challenge_mode |
| 8 | exam_infos |

读类型：int32, nested

## TeamBuildingScoutResponse

`Gallop.MsgPack.Formatters.TeamBuildingScoutResponseFormatter$Deserialize @0x43a1f10` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingScoutResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingScoutResponse_CommonResponseFormatter$Deserialize @0x43a2ae8` | 模式：Map | key 数：0

读类型：nested, int32

## TeamBuildingScoutTask

`Gallop.TeamBuildingScoutTask$Deserialize @0x43a39d8` | 模式：? | key 数：0

## TeamBuildingSpecialBuff

`Gallop.MsgPack.Formatters.TeamBuildingSpecialBuffFormatter$Deserialize @0x43a7e04` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | speed |
| 1 | stamina |
| 2 | power |
| 3 | guts |
| 4 | wiz |

读类型：int32

## TeamBuildingSpecialRaceInfo

`Gallop.MsgPack.Formatters.TeamBuildingSpecialRaceInfoFormatter$Deserialize @0x43a86f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | state |
| 1 | watch_state |
| 2 | fixed_count |
| 3 | schedule_id |

读类型：int32

## TeamBuildingTeamInfoSpecial

`Gallop.MsgPack.Formatters.TeamBuildingTeamInfoSpecialFormatter$Deserialize @0x43ac900` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | team_id |
| 1 | viewer_id |
| 2 | user_name |
| 3 | honor_data |
| 4 | team_name |
| 5 | team_score |
| 6 | entry_chara_special_array |

## TeamBuildingUseRecoveryItemRequest

`Gallop.MsgPack.Formatters.TeamBuildingUseRecoveryItemRequestFormatter$Deserialize @0x43b4928` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |
| 1 | client_own_num |
| 2 | item_num |

读类型：int32, nested, int64

## TeamBuildingUseRecoveryItemResponse

`Gallop.MsgPack.Formatters.TeamBuildingUseRecoveryItemResponseFormatter$Deserialize @0x43b5c70` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingUseRecoveryItemResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingUseRecoveryItemResponse_CommonResponseFormatter$Deserialize @0x43b6630` | 模式：Map | key 数：0

读类型：nested, int32

## TeamBuildingUseRecoveryItemTask

`Gallop.TeamBuildingUseRecoveryItemTask$Deserialize @0x43b7364` | 模式：? | key 数：0

## PieceData

`Gallop.MsgPack.Formatters.PieceDataFormatter$Deserialize @0x43f0c80` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | Id |
| 1 | ItemPlaceId |
| 2 | StartDate |
| 3 | EndDate |

读类型：int32

## PlushieCollectionRequest

`Gallop.MsgPack.Formatters.PlushieCollectionRequestFormatter$Deserialize @0x43f7960` | 模式：Map | key 数：0

读类型：int64, nested, int32

## LiveEvaluationInfo

`Gallop.MsgPack.Formatters.LiveEvaluationInfoFormatter$Deserialize @0x4416818` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_id |
| 1 | chara_id |
| 2 | member_state |

读类型：int32

## LiveLiveStartRequest

`Gallop.MsgPack.Formatters.LiveLiveStartRequestFormatter$Deserialize @0x441d8dc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | music_id |
| 1 | member_info_array |
| 2 | live_theater_setting_info |
| 3 | live_theater_vocal_chara_id_array |

## LiveLiveStartResponse

`Gallop.MsgPack.Formatters.LiveLiveStartResponseFormatter$Deserialize @0x441ee00` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## LiveLiveStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.LiveLiveStartResponse_CommonResponseFormatter$Deserialize @0x441f3f0` | 模式：Map | key 数：0

## LiveLiveStartTask

`Gallop.LiveLiveStartTask$Deserialize @0x441ff18` | 模式：? | key 数：0

## RaceHorseData

`Gallop.MsgPack.Formatters.RaceHorseDataFormatter$Deserialize @0x4491ac8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | owner_viewer_id |
| 2 | trainer_name |
| 3 | owner_trainer_name |
| 4 | single_mode_chara_id |
| 5 | trained_chara_id |
| 6 | nickname_id |
| 7 | card_id |
| 8 | chara_id |
| 9 | rarity |
| 10 | talent_level |
| 11 | frame_order |
| 12 | skill_array |
| 13 | stamina |
| 14 | speed |
| 15 | pow |
| 16 | guts |
| 17 | wiz |
| 18 | running_style |
| 19 | race_dress_id |
| 20 | chara_color_type |
| 21 | npc_type |
| 22 | final_grade |
| 23 | popularity |
| 24 | popularity_mark_rank_array |
| 25 | proper_distance_short |
| 26 | proper_distance_mile |
| 27 | proper_distance_middle |
| 28 | proper_distance_long |
| 29 | proper_running_style_nige |
| 30 | proper_running_style_senko |
| 31 | proper_running_style_sashi |
| 32 | proper_running_style_oikomi |
| 33 | proper_ground_turf |
| 34 | proper_ground_dirt |
| 35 | motivation |
| 36 | mob_id |
| 37 | win_saddle_id_array |
| 38 | race_result_array |
| 39 | team_id |
| 40 | team_member_id |
| 41 | item_id_array |
| 42 | motivation_change_flag |
| 43 | frame_order_change_flag |
| 44 | team_rank |
| 45 | single_mode_win_count |
| 46 | fan_count |
| 47 | scenario_data_array |

读类型：int64, int32, nested

## PaymentCancelRequest

`Gallop.MsgPack.Formatters.PaymentCancelRequestFormatter$Deserialize @0x44bc098` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | payment |

## PaymentCancelResponse

`Gallop.MsgPack.Formatters.PaymentCancelResponseFormatter$Deserialize @0x44bd3dc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## PaymentCancelResponse_CommonResponse

`Gallop.MsgPack.Formatters.PaymentCancelResponse_CommonResponseFormatter$Deserialize @0x44bd9cc` | 模式：? | key 数：0

## PaymentCancelTask

`Gallop.PaymentCancelTask$Deserialize @0x44be4f4` | 模式：? | key 数：0

## PaymentCoinBreakDownInfo

`Gallop.MsgPack.Formatters.PaymentCoinBreakDownInfoFormatter$Deserialize @0x44bee1c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | user_coin_id |
| 1 | product_master_id |
| 2 | coin |
| 3 | payment_money |
| 4 | currency_code |

## RaffleActivateRequest

`Gallop.MsgPack.Formatters.RaffleActivateRequestFormatter$Deserialize @0x44f3f00` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RaffleActivateResponse

`Gallop.MsgPack.Formatters.RaffleActivateResponseFormatter$Deserialize @0x44f5140` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RaffleActivateResponse_CommonResponse

`Gallop.MsgPack.Formatters.RaffleActivateResponse_CommonResponseFormatter$Deserialize @0x44f5a40` | 模式：Map | key 数：0

读类型：nested

## RaffleActivateTask

`Gallop.RaffleActivateTask$Deserialize @0x44f6724` | 模式：? | key 数：2

## RaffleCampaignResponseData

`Gallop.MsgPack.Formatters.RaffleCampaignResponseDataFormatter$Deserialize @0x44f6d94` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | campaign_id |
| 1 | state |
| 2 | campaign_story_condition_value |

读类型：int32

## RaffleIndexRequest

`Gallop.MsgPack.Formatters.RaffleIndexRequestFormatter$Deserialize @0x44f8900` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RaffleIndexResponse

`Gallop.MsgPack.Formatters.RaffleIndexResponseFormatter$Deserialize @0x44f9b40` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RaffleIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.RaffleIndexResponse_CommonResponseFormatter$Deserialize @0x44fa2dc` | 模式：Map | key 数：0

读类型：nested

## RaffleIndexTask

`Gallop.RaffleIndexTask$Deserialize @0x44faef4` | 模式：? | key 数：0

## RatingRaceCheckRaceRequest

`Gallop.MsgPack.Formatters.RatingRaceCheckRaceRequestFormatter$Deserialize @0x44fe920` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RatingRaceCheckRaceResponse

`Gallop.MsgPack.Formatters.RatingRaceCheckRaceResponseFormatter$Deserialize @0x44ffb60` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RatingRaceCheckRaceResponse_CommonResponse

`Gallop.MsgPack.Formatters.RatingRaceCheckRaceResponse_CommonResponseFormatter$Deserialize @0x4500150` | 模式：Map | key 数：0

## RatingRaceCheckRaceTask

`Gallop.RatingRaceCheckRaceTask$Deserialize @0x4500c78` | 模式：Map | key 数：0

## RatingRaceEntryChara

`Gallop.MsgPack.Formatters.RatingRaceEntryCharaFormatter$Deserialize @0x4501174` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | running_style |

读类型：int32

## RatingRaceFirstAccessFlags

`Gallop.MsgPack.Formatters.RatingRaceFirstAccessFlagsFormatter$Deserialize @0x4503da4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | first_event_flag |
| 1 | phase_flag |
| 2 | phase_change_flag |
| 3 | race_update_flag |

读类型：int32, bool

## RatingRaceGetOpponentPlayerRequest

`Gallop.MsgPack.Formatters.RatingRaceGetOpponentPlayerRequestFormatter$Deserialize @0x4505b30` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | category |
| 1 | trained_chara_id |

读类型：int32, nested, int64

## LogStoryView

`Gallop.MsgPack.Formatters.LogStoryViewFormatter$Deserialize @0x4527bdc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | story_type |
| 1 | episode_id |
| 2 | is_skipped |
| 3 | is_first_time |
| 4 | finish_viewing_time |

读类型：int32, int64

## LoginBonusData

`Gallop.MsgPack.Formatters.LoginBonusDataFormatter$Deserialize @0x4528348` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | Id |
| 1 | Type |
| 2 | CountNum |
| 3 | DispOrder |
| 4 | StampId |
| 5 | BgId |
| 6 | GroupId |
| 7 | Step |
| 8 | GiftMessageId |
| 9 | AnimeFileId |
| 10 | AnimeFileLabel |
| 11 | NewStartDate |
| 12 | StartDate |
| 13 | EndDate |

读类型：int32

## LoginRequest

`Gallop.MsgPack.Formatters.LoginRequestFormatter$Deserialize @0x452c2d8` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | buma_onetime_token |
| 1 | buma_boot_from_share |

## LoginResponse

`Gallop.MsgPack.Formatters.LoginResponseFormatter$Deserialize @0x452d6a4` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | data |

## LoginResponse_CommonResponse

`Gallop.MsgPack.Formatters.LoginResponse_CommonResponseFormatter$Deserialize @0x4537090` | 模式：? | key 数：0

## NotificationInfo

`Gallop.MsgPack.Formatters.NotificationInfoFormatter$Deserialize @0x453ef14` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | mission |
| 1 | event_mission |
| 2 | legend_race_mission |
| 3 | champions_mission |
| 4 | training_challenge_mission |
| 5 | collect_raid_mission |
| 6 | add_present_num |
| 7 | unread_information_exists |
| 8 | unchecked_new_follower_count |
| 9 | trophy_badge_flag |
| 10 | circle_action_flag |
| 11 | circle_request_latest_time |
| 12 | team_stadium_reward_flag |
| 13 | directory_guide_flag |
| 14 | new_honor_data_array |
| 15 | room_match_race_result_num |
| 16 | fan_raid_unchecked_dialog_exists |
| 17 | collect_raid_individual_reward_id_array |
| 18 | collect_raid_unchecked_dialog_exists |
| 19 | app_announce |
| 20 | training_report_receivable_reward_flag |

## OptionChangeOptionRequest

`Gallop.MsgPack.Formatters.OptionChangeOptionRequestFormatter$Deserialize @0x454d4c0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | option_info_array |

## OptionChangeOptionResponse

`Gallop.MsgPack.Formatters.OptionChangeOptionResponseFormatter$Deserialize @0x454e804` | 模式：? | key 数：4

| key | 字段名 |
|---|---|
| 0 | data |

## OptionChangeOptionResponse_CommonResponse

`Gallop.MsgPack.Formatters.OptionChangeOptionResponse_CommonResponseFormatter$Deserialize @0x454efa0` | 模式：? | key 数：0

## OptionChangeOptionTask

`Gallop.OptionChangeOptionTask$Deserialize @0x454fbb8` | 模式：? | key 数：2

## OptionInfo

`Gallop.MsgPack.Formatters.OptionInfoFormatter$Deserialize @0x4550168` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | type |
| 1 | value |

读类型：int32

## OptionSupportCardFavoriteFlag

`Gallop.MsgPack.Formatters.OptionSupportCardFavoriteFlagFormatter$Deserialize @0x45516b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | rarity |
| 1 | status |

读类型：int32

## CharacterStoryData

`Gallop.MsgPack.Formatters.CharacterStoryDataFormatter$Deserialize @0x45745b0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |
| 1 | state |

读类型：int32

## CharacterStoryFirstClearRequest

`Gallop.MsgPack.Formatters.CharacterStoryFirstClearRequestFormatter$Deserialize @0x4576184` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |

读类型：int32, nested, int64

## CharacterStoryFirstClearResponse

`Gallop.MsgPack.Formatters.CharacterStoryFirstClearResponseFormatter$Deserialize @0x457740c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CharacterStoryFirstClearResponse_CommonResponse

`Gallop.MsgPack.Formatters.CharacterStoryFirstClearResponse_CommonResponseFormatter$Deserialize @0x4577f24` | 模式：Map | key 数：0

读类型：nested, int32

## CharacterStoryFirstClearTask

`Gallop.CharacterStoryFirstClearTask$Deserialize @0x4578d34` | 模式：? | key 数：0

## ChoiceArray

`Gallop.MsgPack.Formatters.ChoiceArrayFormatter$Deserialize @0x457c994` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | select_index |
| 1 | receive_item_id |
| 2 | target_race_id |
| 3 | gain_select_id_index |
| 4 | select_icon |

读类型：int32

## SingleRaceHistory

`Gallop.MsgPack.Formatters.SingleRaceHistoryFormatter$Deserialize @0x45a376c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | turn |
| 1 | program_id |
| 2 | weather |
| 3 | ground_condition |
| 4 | running_style |
| 5 | result_rank |
| 6 | frame_order |
| 7 | npc_count |

读类型：int32

## SingleRaceStartInfo

`Gallop.MsgPack.Formatters.SingleRaceStartInfoFormatter$Deserialize @0x45a4f58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | random_seed |
| 2 | weather |
| 3 | ground_condition |
| 4 | race_horse_data |
| 5 | continue_num |
| 6 | is_force_running_style |

读类型：int32, nested

## SkillData

`Gallop.MsgPack.Formatters.SkillDataFormatter$Deserialize @0x45a7348` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | Id |
| 1 | Rarity |
| 2 | GroupId |
| 3 | GroupRate |
| 4 | FilterSwitch |
| 5 | GradeValue |
| 6 | SkillCategory |
| 7 | TagId |
| 8 | UniqueSkillId1 |
| 9 | UniqueSkillId2 |
| 10 | ExpType |
| 11 | PotentialPerDefault |
| 12 | ActivateLot |
| 13 | Priority |
| 14 | Precondition1 |
| 15 | Condition1 |
| 16 | FloatAbilityTime1 |
| 17 | AbilityTimeUsage1 |
| 18 | FloatCooldownTime1 |
| 19 | AbilityType11 |
| 20 | AbilityValueUsage11 |
| 21 | AdditionalActivateType11 |
| 22 | AbilityValueLevelUsage11 |
| 23 | FloatAbilityValue11 |
| 24 | TargetType11 |
| 25 | TargetValue11 |
| 26 | AbilityType12 |
| 27 | AbilityValueUsage12 |
| 28 | AdditionalActivateType12 |
| 29 | AbilityValueLevelUsage12 |
| 30 | FloatAbilityValue12 |
| 31 | TargetType12 |
| 32 | TargetValue12 |
| 33 | AbilityType13 |
| 34 | AbilityValueUsage13 |
| 35 | AdditionalActivateType13 |
| 36 | AbilityValueLevelUsage13 |
| 37 | FloatAbilityValue13 |
| 38 | TargetType13 |
| 39 | TargetValue13 |
| 40 | Precondition2 |
| 41 | Condition2 |
| 42 | FloatAbilityTime2 |
| 43 | AbilityTimeUsage2 |
| 44 | FloatCooldownTime2 |
| 45 | AbilityType21 |
| 46 | AbilityValueUsage21 |
| 47 | AdditionalActivateType21 |
| 48 | AbilityValueLevelUsage21 |
| 49 | FloatAbilityValue21 |
| 50 | TargetType21 |
| 51 | TargetValue21 |
| 52 | AbilityType22 |
| 53 | AbilityValueUsage22 |
| 54 | AdditionalActivateType22 |
| 55 | AbilityValueLevelUsage22 |
| 56 | FloatAbilityValue22 |
| 57 | TargetType22 |
| 58 | TargetValue22 |
| 59 | AbilityType23 |
| 60 | AbilityValueUsage23 |
| 61 | AdditionalActivateType23 |
| 62 | AbilityValueLevelUsage23 |
| 63 | FloatAbilityValue23 |
| 64 | TargetType23 |
| 65 | TargetValue23 |
| 66 | PopularityAddParam1 |
| 67 | PopularityAddValue1 |
| 68 | PopularityAddParam2 |
| 69 | PopularityAddValue2 |
| 70 | DispOrder |
| 71 | IconId |
| 72 | PlateType |
| 73 | DisableSinglemode |
| 74 | DisableCountCondition |
| 75 | IsGeneralSkill |
| 76 | StartDate |
| 77 | EndDate |

读类型：int32

## SkillTips

`Gallop.MsgPack.Formatters.SkillTipsFormatter$Deserialize @0x45b020c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | group_id |
| 1 | rarity |
| 2 | level |

读类型：int32

## MemoryData

`Gallop.MsgPack.Formatters.MemoryDataFormatter$Deserialize @0x460cf04` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | memory_id |
| 1 | memory_num |

## MenuBadgeInfo

`Gallop.MsgPack.Formatters.MenuBadgeInfoFormatter$Deserialize @0x460dcfc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | present_num |
| 1 | mission_num |
| 2 | view_limited_mission_num |
| 3 | legend_mission_num |
| 4 | champions_mission_array |
| 5 | training_challenge_mission_num |
| 6 | challenge_match_mission_num |
| 7 | team_building_mission_num |
| 8 | collect_raid_mission_flag |
| 9 | new_gacha_flag |
| 10 | can_receive_tap_reward |

## RoomMatchGetSavedRaceResultResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchGetSavedRaceResultResponse_CommonResponseFormatter$Deserialize @0x46769bc` | 模式：Map | key 数：0

读类型：nested, int32

## RoomMatchGetSavedRaceResultTask

`Gallop.RoomMatchGetSavedRaceResultTask$Deserialize @0x46779b0` | 模式：? | key 数：0

## RoomMatchIndexRequest

`Gallop.MsgPack.Formatters.RoomMatchIndexRequestFormatter$Deserialize @0x467e2bc` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RoomMatchIndexResponse

`Gallop.MsgPack.Formatters.RoomMatchIndexResponseFormatter$Deserialize @0x467f4fc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchIndexResponse_CommonResponseFormatter$Deserialize @0x467fbe8` | 模式：Map | key 数：0

读类型：int32

## RoomMatchIndexTask

`Gallop.RoomMatchIndexTask$Deserialize @0x468076c` | 模式：? | key 数：0

## RoomMatchLeaveRoomRequest

`Gallop.MsgPack.Formatters.RoomMatchLeaveRoomRequestFormatter$Deserialize @0x4682260` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |

读类型：int32, nested, int64

## RoomMatchLeaveRoomResponse

`Gallop.MsgPack.Formatters.RoomMatchLeaveRoomResponseFormatter$Deserialize @0x46834e8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchLeaveRoomResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchLeaveRoomResponse_CommonResponseFormatter$Deserialize @0x4683ad8` | 模式：Map | key 数：0

## RoomMatchLeaveRoomTask

`Gallop.RoomMatchLeaveRoomTask$Deserialize @0x4684600` | 模式：? | key 数：0

## RoomMatchLeaveWatchingRequest

`Gallop.MsgPack.Formatters.RoomMatchLeaveWatchingRequestFormatter$Deserialize @0x46860f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |

读类型：int32, nested, int64

## RoomMatchLeaveWatchingResponse

`Gallop.MsgPack.Formatters.RoomMatchLeaveWatchingResponseFormatter$Deserialize @0x468737c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchLeaveWatchingResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchLeaveWatchingResponse_CommonResponseFormatter$Deserialize @0x468796c` | 模式：Map | key 数：0

## RoomMatchLeaveWatchingTask

`Gallop.RoomMatchLeaveWatchingTask$Deserialize @0x4688494` | 模式：? | key 数：0

## SeasonPackSubscriptionInfo

`Gallop.MsgPack.Formatters.SeasonPackSubscriptionInfoFormatter$Deserialize @0x46c2654` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | product_master_id |
| 1 | season_end_time |
| 2 | repurchase_time |
| 3 | notice_status |
| 4 | daily_race_ticket_max_num |
| 5 | daily_race_ticket_cur_num |

读类型：int32

## SelectSuccessionRequestCommon

`Gallop.MsgPack.Formatters.SelectSuccessionRequestCommonFormatter$Deserialize @0x46c4e8c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |
| 1 | selected_lottery_id |
| 2 | exec_auto_play_plan_id |

读类型：int32

## SelectSupportCardList

`Gallop.MsgPack.Formatters.SelectSupportCardListFormatter$Deserialize @0x46c56ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | partner_id |
| 1 | card_id |
| 2 | level |
| 3 | limit_break_count |

读类型：int32

## SellSupportCardInfo

`Gallop.MsgPack.Formatters.SellSupportCardInfoFormatter$Deserialize @0x46c5ee4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |
| 1 | stock |
| 2 | client_own_stock |

读类型：int32

## SerialCodeRegisterRequest

`Gallop.MsgPack.Formatters.SerialCodeRegisterRequestFormatter$Deserialize @0x46c8824` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | serial_code |

读类型：nested, int64, int32

## SerialCodeRegisterResponse

`Gallop.MsgPack.Formatters.SerialCodeRegisterResponseFormatter$Deserialize @0x46c9b50` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SerialCodeRegisterResponse_CommonResponse

`Gallop.MsgPack.Formatters.SerialCodeRegisterResponse_CommonResponseFormatter$Deserialize @0x46ca450` | 模式：Map | key 数：0

读类型：nested

## SerialCodeRegisterTask

`Gallop.SerialCodeRegisterTask$Deserialize @0x46cb134` | 模式：? | key 数：0

## ServerList

`Gallop.MsgPack.Formatters.ServerListFormatter$Deserialize @0x46d6b0c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | resource_server |
| 1 | resource_server_cf |
| 2 | resource_server_login |
| 3 | resource_server_ingame |
| 4 | buma_api_servers |
| 5 | buma_resource_servers |

读类型：nested

## ChampionsNewsCharaInfo

`Gallop.MsgPack.Formatters.ChampionsNewsCharaInfoFormatter$Deserialize @0x4708034` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | team_id |
| 2 | team_member_id |
| 3 | news_chara_id_array |
| 4 | news_chara_comment_id |

读类型：int64, int32, nested

## ChampionsNewsCharaRaceHistory

`Gallop.MsgPack.Formatters.ChampionsNewsCharaRaceHistoryFormatter$Deserialize @0x4708c94` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | round_id |
| 1 | set_num |
| 2 | race_num |
| 3 | rank |
| 4 | finish_time |
| 5 | frame_order |
| 6 | popularity |
| 7 | race_horse_num |

读类型：int32

## ChampionsNewsCharaResultInfo

`Gallop.MsgPack.Formatters.ChampionsNewsCharaResultInfoFormatter$Deserialize @0x4709a9c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | team_id |
| 2 | team_member_id |
| 3 | rank_count_1 |
| 4 | rank_count_2 |
| 5 | rank_count_3 |
| 6 | rank_count_unplaced |
| 7 | race_win_5 |
| 8 | news_chara_race_history_array |

读类型：int64, int32, nested

## ChampionsNewsRankCountInfo

`Gallop.MsgPack.Formatters.ChampionsNewsRankCountInfoFormatter$Deserialize @0x470a5c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | rank_count_1 |
| 2 | rank_count_2 |
| 3 | rank_count_3 |
| 4 | rank_count_unplaced |

读类型：int32

## ChampionsNewsTrainerInfo

`Gallop.MsgPack.Formatters.ChampionsNewsTrainerInfoFormatter$Deserialize @0x470b028` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | total_win |
| 2 | total_race_count |
| 3 | race_win_5 |
| 4 | news_trainer_id_array |

## ChampionsNewsWinInfo

`Gallop.MsgPack.Formatters.ChampionsNewsWinInfoFormatter$Deserialize @0x470b990` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | news_win_title_id |
| 1 | news_win_comment_id |
| 2 | news_win_id_array |

## ChampionsPaddockIndexRequest

`Gallop.MsgPack.Formatters.ChampionsPaddockIndexRequestFormatter$Deserialize @0x470e59c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |

## ChampionsPaddockIndexResponse

`Gallop.MsgPack.Formatters.ChampionsPaddockIndexResponseFormatter$Deserialize @0x470f824` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsPaddockIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsPaddockIndexResponse_CommonResponseFormatter$Deserialize @0x470ff10` | 模式：Map | key 数：0

读类型：int32

## ChampionsPaddockIndexTask

`Gallop.ChampionsPaddockIndexTask$Deserialize @0x4710a94` | 模式：? | key 数：0

## ChampionsPollRequest

`Gallop.MsgPack.Formatters.ChampionsPollRequestFormatter$Deserialize @0x4715664` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id_array |

读类型：nested, int64, int32

## ChampionsPollResponse

`Gallop.MsgPack.Formatters.ChampionsPollResponseFormatter$Deserialize @0x47169a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsPollResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsPollResponse_CommonResponseFormatter$Deserialize @0x4717208` | 模式：Map | key 数：0

读类型：int32, nested

## ChampionsPollTask

`Gallop.ChampionsPollTask$Deserialize @0x4717e64` | 模式：? | key 数：0

## ChampionsRaceEndRequest

`Gallop.MsgPack.Formatters.ChampionsRaceEndRequestFormatter$Deserialize @0x47197f4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RoomMatchUserDetail

`Gallop.MsgPack.Formatters.RoomMatchUserDetailFormatter$Deserialize @0x473023c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | name |
| 2 | leader_chara_id |
| 3 | leader_chara_dress_id |
| 4 | honor_data |
| 5 | user_friend_state |
| 6 | trained_chara_array |
| 7 | join_type |
| 8 | register_time |

读类型：int64, nested, int32

## RoomMatchUser

`Gallop.MsgPack.Formatters.RoomMatchUserFormatter$Deserialize @0x47311e0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | room_id |
| 2 | name |
| 3 | leader_chara_id |
| 4 | leader_chara_dress_id |
| 5 | honor_data |
| 6 | join_type |

读类型：int64, int32, nested

## RoomMatchWatchRoomRequest

`Gallop.MsgPack.Formatters.RoomMatchWatchRoomRequestFormatter$Deserialize @0x4735704` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |

读类型：int32, nested, int64

## RoomMatchWatchRoomResponse

`Gallop.MsgPack.Formatters.RoomMatchWatchRoomResponseFormatter$Deserialize @0x473698c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchWatchRoomResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchWatchRoomResponse_CommonResponseFormatter$Deserialize @0x4737128` | 模式：Map | key 数：0

读类型：nested

## RoomMatchWatchRoomTask

`Gallop.RoomMatchWatchRoomTask$Deserialize @0x4737d40` | 模式：? | key 数：0

## ChampionsGetRewardArrayRequest

`Gallop.MsgPack.Formatters.ChampionsGetRewardArrayRequestFormatter$Deserialize @0x475c3d0` | 模式：? | key 数：0

## ChampionsGetRewardArrayResponse

`Gallop.MsgPack.Formatters.ChampionsGetRewardArrayResponseFormatter$Deserialize @0x475d610` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## ChampionsGetRewardArrayResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsGetRewardArrayResponse_CommonResponseFormatter$Deserialize @0x475ddac` | 模式：? | key 数：0

## ChampionsGetRewardArrayTask

`Gallop.ChampionsGetRewardArrayTask$Deserialize @0x475e9c4` | 模式：? | key 数：0

## ChampionsIndexRequest

`Gallop.MsgPack.Formatters.ChampionsIndexRequestFormatter$Deserialize @0x47603f8` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ChampionsIndexResponse

`Gallop.MsgPack.Formatters.ChampionsIndexResponseFormatter$Deserialize @0x4761638` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsIndexResponse_CommonResponseFormatter$Deserialize @0x47628e0` | 模式：Map | key 数：0

读类型：nested, int32

## ChampionsIndexTask

`Gallop.ChampionsIndexTask$Deserialize @0x4763b28` | 模式：? | key 数：2

## ChampionsInfo

`Gallop.MsgPack.Formatters.ChampionsInfoFormatter$Deserialize @0x47645f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | champions_id |
| 1 | league_type |
| 2 | entry_times |
| 3 | free_entry_times |
| 4 | round_id |
| 5 | next_tier |
| 6 | state |
| 7 | entry_trained_chara_id_array |

读类型：int32, nested

## ChampionsLobbyRequest

`Gallop.MsgPack.Formatters.ChampionsLobbyRequestFormatter$Deserialize @0x4768bb4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ChampionsLobbyResponse

`Gallop.MsgPack.Formatters.ChampionsLobbyResponseFormatter$Deserialize @0x4769df4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsLobbyResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsLobbyResponse_CommonResponseFormatter$Deserialize @0x476a590` | 模式：Map | key 数：0

读类型：nested

## ChampionsLobbyTask

`Gallop.ChampionsLobbyTask$Deserialize @0x476b364` | 模式：? | key 数：0

## RaceSkipReward

`Gallop.MsgPack.Formatters.RaceSkipRewardFormatter$Deserialize @0x47a87c0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | rank |
| 1 | normal_reward_array |
| 2 | rare_reward_array |
| 3 | bonus_reward_array |
| 4 | reward_summary_info |

读类型：int32, nested

## FriendSearchResponse_CommonResponse

`Gallop.MsgPack.Formatters.FriendSearchResponse_CommonResponseFormatter$Deserialize @0x47d00c0` | 模式：Map | key 数：0

读类型：nested, int32

## FriendSearchTask

`Gallop.FriendSearchTask$Deserialize @0x47d1488` | 模式：? | key 数：0

## FriendSimpleSearchRequest

`Gallop.MsgPack.Formatters.FriendSimpleSearchRequestFormatter$Deserialize @0x47d2f7c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | friend_viewer_id |

读类型：int64, nested, int32

## FriendSimpleSearchResponse

`Gallop.MsgPack.Formatters.FriendSimpleSearchResponseFormatter$Deserialize @0x47d4234` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## FriendSimpleSearchResponse_CommonResponse

`Gallop.MsgPack.Formatters.FriendSimpleSearchResponse_CommonResponseFormatter$Deserialize @0x47d49d0` | 模式：Map | key 数：0

读类型：nested

## FriendSimpleSearchTask

`Gallop.FriendSimpleSearchTask$Deserialize @0x47d55e8` | 模式：? | key 数：0

## FriendUnFollowRequest

`Gallop.MsgPack.Formatters.FriendUnFollowRequestFormatter$Deserialize @0x47d70dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | friend_viewer_id |

读类型：int64, nested, int32

## FriendUnFollowResponse

`Gallop.MsgPack.Formatters.FriendUnFollowResponseFormatter$Deserialize @0x47d8394` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## FriendUnFollowResponse_CommonResponse

`Gallop.MsgPack.Formatters.FriendUnFollowResponse_CommonResponseFormatter$Deserialize @0x47d8b30` | 模式：Map | key 数：0

读类型：nested

## FriendUnFollowTask

`Gallop.FriendUnFollowTask$Deserialize @0x47d9748` | 模式：? | key 数：0

## FriendUnFollowerRequest

`Gallop.MsgPack.Formatters.FriendUnFollowerRequestFormatter$Deserialize @0x47db23c` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | friend_viewer_id |

## FriendUnFollowerResponse

`Gallop.MsgPack.Formatters.FriendUnFollowerResponseFormatter$Deserialize @0x47dc4f4` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## FriendUnFollowerResponse_CommonResponse

`Gallop.MsgPack.Formatters.FriendUnFollowerResponse_CommonResponseFormatter$Deserialize @0x47dcc90` | 模式：? | key 数：2

## FriendUnFollowerTask

`Gallop.FriendUnFollowerTask$Deserialize @0x47dd8a8` | 模式：? | key 数：0

## CampaignFactorReLotteryInfo

`Gallop.MsgPack.Formatters.CampaignFactorReLotteryInfoFormatter$Deserialize @0x47ebb0c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | use_type |
| 1 | use_count |

读类型：int32

## CampaignWalkingCheckResultRequest

`Gallop.MsgPack.Formatters.CampaignWalkingCheckResultRequestFormatter$Deserialize @0x47f3e08` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CampaignWalkingCheckResultResponse

`Gallop.MsgPack.Formatters.CampaignWalkingCheckResultResponseFormatter$Deserialize @0x47f5048` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CampaignWalkingCheckResultResponse_CommonResponse

`Gallop.MsgPack.Formatters.CampaignWalkingCheckResultResponse_CommonResponseFormatter$Deserialize @0x47f5948` | 模式：Map | key 数：0

读类型：nested

## CampaignWalkingCheckResultTask

`Gallop.CampaignWalkingCheckResultTask$Deserialize @0x47f662c` | 模式：? | key 数：2

## CampaignWalkingDataForRegist

`Gallop.MsgPack.Formatters.CampaignWalkingDataForRegistFormatter$Deserialize @0x47f6bdc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |
| 1 | last_checked_time |

读类型：int64, int32

## CampaignWalkingGaugeInfo

`Gallop.MsgPack.Formatters.CampaignWalkingGaugeInfoFormatter$Deserialize @0x47f7270` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | before_gauge |
| 1 | after_gauge |

读类型：int32

## CampaignWalkingGoWalkingRequest

`Gallop.MsgPack.Formatters.CampaignWalkingGoWalkingRequestFormatter$Deserialize @0x47f8fd8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | location_id |
| 2 | reward_id |

读类型：int32, nested, int64

## CampaignWalkingGoWalkingResponse

`Gallop.MsgPack.Formatters.CampaignWalkingGoWalkingResponseFormatter$Deserialize @0x47fa320` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CampaignWalkingGoWalkingResponse_CommonResponse

`Gallop.MsgPack.Formatters.CampaignWalkingGoWalkingResponse_CommonResponseFormatter$Deserialize @0x47faa0c` | 模式：Map | key 数：0

读类型：int32

## CampaignWalkingGoWalkingTask

`Gallop.CampaignWalkingGoWalkingTask$Deserialize @0x47fb590` | 模式：? | key 数：0

## CampaignWalkingIndexRequest

`Gallop.MsgPack.Formatters.CampaignWalkingIndexRequestFormatter$Deserialize @0x47fcfc4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CampaignWalkingIndexResponse

`Gallop.MsgPack.Formatters.CampaignWalkingIndexResponseFormatter$Deserialize @0x47fe204` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CampaignWalkingIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.CampaignWalkingIndexResponse_CommonResponseFormatter$Deserialize @0x47fec7c` | 模式：Map | key 数：0

读类型：int32, nested

## CampaignWalkingIndexTask

`Gallop.CampaignWalkingIndexTask$Deserialize @0x47ff9f4` | 模式：? | key 数：2

## CampaignWalkingLoadInfo

`Gallop.MsgPack.Formatters.CampaignWalkingLoadInfoFormatter$Deserialize @0x4800354` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | walking_gauge |
| 1 | today_walking_num |
| 2 | show_login_bonus |
| 3 | show_tips |
| 4 | resume_state |
| 5 | resume_chara_id |
| 6 | resume_location_id |

读类型：int32, bool

## CampaignWalkingResult

`Gallop.MsgPack.Formatters.CampaignWalkingResultFormatter$Deserialize @0x48010b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | love_point_info |
| 2 | reward_list |
| 3 | new_walking_act |
| 4 | new_chara_profile_array |

读类型：int32, nested

## CampaignWalkingReward

`Gallop.MsgPack.Formatters.CampaignWalkingRewardFormatter$Deserialize @0x4801a54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | reward_id |
| 1 | exchange_count |

读类型：int32

## DirectoryCard

`Gallop.MsgPack.Formatters.DirectoryCardFormatter$Deserialize @0x4805928` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | directory_ranking |
| 2 | trained_chara |

读类型：int32, nested

## DirectoryCategoryScoreSummary

`Gallop.MsgPack.Formatters.DirectoryCategoryScoreSummaryFormatter$Deserialize @0x4806a7c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | score |
| 1 | number |

读类型：int32

## DirectoryScoreSummary

`Gallop.MsgPack.Formatters.DirectoryScoreSummaryFormatter$Deserialize @0x4807924` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | directory_card |
| 1 | album |
| 2 | story |
| 3 | act |
| 4 | voice |
| 5 | nickname |
| 6 | gallery |

读类型：int32, nested

## DisplayRewardInfo

`Gallop.MsgPack.Formatters.DisplayRewardInfoFormatter$Deserialize @0x480a2e0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_type |
| 1 | item_id |
| 2 | item_num |

读类型：int32

## TrainingReportIndexRequest

`Gallop.MsgPack.Formatters.TrainingReportIndexRequestFormatter$Deserialize @0x481abcc` | 模式：Map | key 数：0

读类型：int64, nested

## TrainingReportIndexResponse

`Gallop.MsgPack.Formatters.TrainingReportIndexResponseFormatter$Deserialize @0x481be0c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## TrainingReportIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.TrainingReportIndexResponse_CommonResponseFormatter$Deserialize @0x481c924` | 模式：? | key 数：2

## TrainingReportIndexTask

`Gallop.TrainingReportIndexTask$Deserialize @0x481d784` | 模式：? | key 数：2

## TrainingReportInfo

`Gallop.MsgPack.Formatters.TrainingReportInfoFormatter$Deserialize @0x481ddf4` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | season_id |
| 1 | point |
| 2 | is_payment |

## TransferDetailRequest

`Gallop.MsgPack.Formatters.TransferDetailRequestFormatter$Deserialize @0x4823968` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | transfer_event_id |
| 1 | transfer_detail_id |

读类型：int32, nested, int64

## TransferDetailResponse

`Gallop.MsgPack.Formatters.TransferDetailResponseFormatter$Deserialize @0x4824c20` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TransferDetailResponse_CommonResponse

`Gallop.MsgPack.Formatters.TransferDetailResponse_CommonResponseFormatter$Deserialize @0x4825520` | 模式：Map | key 数：0

读类型：nested

## TransferDetailTask

`Gallop.TransferDetailTask$Deserialize @0x4826204` | 模式：? | key 数：0

## TransferEventDetailInfo

`Gallop.MsgPack.Formatters.TransferEventDetailInfoFormatter$Deserialize @0x482a680` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | transfer_detail_id |
| 1 | exists_trained_chara |
| 2 | remaining_num |

读类型：bool, int32

## TransferEventInfo

`Gallop.MsgPack.Formatters.TransferEventInfoFormatter$Deserialize @0x482ae70` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | transfer_event_id |
| 1 | transfer_event_home_detail_info |

## TransferEventRewardInfo

`Gallop.MsgPack.Formatters.TransferEventRewardInfoFormatter$Deserialize @0x482b658` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | reward_array |
| 1 | trained_chara_id |

## TransferExecMultiRequest

`Gallop.MsgPack.Formatters.TransferExecMultiRequestFormatter$Deserialize @0x4830f28` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | transfer_event_id |
| 1 | transfer_detail_id |
| 2 | trained_chara_ids |

读类型：int32, nested, int64

## RaceConditionInfo

`Gallop.MsgPack.Formatters.RaceConditionInfoFormatter$Deserialize @0x4871f38` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | order |
| 1 | race_instance_id |
| 2 | season |
| 3 | weather |
| 4 | ground_condition |

读类型：int32

## RatingRaceReflectItemTask

`Gallop.RatingRaceReflectItemTask$Deserialize @0x4881480` | 模式：? | key 数：2

读类型：nested

## RatingRaceResponseGetOpponentPlayer

`Gallop.MsgPack.Formatters.RatingRaceResponseGetOpponentPlayerFormatter$Deserialize @0x4881b90` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | opponent_player_info_array |
| 1 | race_info |

读类型：nested

## RatingRaceResponseGetResult

`Gallop.MsgPack.Formatters.RatingRaceResponseGetResultFormatter$Deserialize @0x4882f70` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | before_rating_score |
| 1 | after_rating_score |
| 2 | detail_score_array |
| 3 | before_rating_rank |
| 4 | after_rating_rank |
| 5 | before_weekend_score |
| 6 | after_weekend_score |
| 7 | drop_reward_array |
| 8 | drop_reward_summary_info |
| 9 | rating_rank_reward_array |
| 10 | rating_rank_reward_summary_info |
| 11 | weekend_reward_array |
| 12 | weekend_reward_summary_info |

读类型：int32, nested

## RatingRaceResponseReflectItem

`Gallop.MsgPack.Formatters.RatingRaceResponseReflectItemFormatter$Deserialize @0x4883fd4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_info |
| 1 | item_info_array |
| 2 | rp_info |
| 3 | free_rp |

读类型：nested, int32

## RatingRaceResponseStartRace

`Gallop.MsgPack.Formatters.RatingRaceResponseStartRaceFormatter$Deserialize @0x48848a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_result_info |

读类型：nested

## RatingRaceResumeRequest

`Gallop.MsgPack.Formatters.RatingRaceResumeRequestFormatter$Deserialize @0x4886404` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RatingRaceResumeResponse

`Gallop.MsgPack.Formatters.RatingRaceResumeResponseFormatter$Deserialize @0x4887644` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RatingRaceResumeResponse_CommonResponse

`Gallop.MsgPack.Formatters.RatingRaceResumeResponse_CommonResponseFormatter$Deserialize @0x488858c` | 模式：Map | key 数：0

读类型：int32, nested

## RatingRaceResumeTask

`Gallop.RatingRaceResumeTask$Deserialize @0x4889594` | 模式：? | key 数：0

## RatingRaceStartRaceRequest

`Gallop.MsgPack.Formatters.RatingRaceStartRaceRequestFormatter$Deserialize @0x488c29c` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | running_style |
| 1 | is_short |

## RatingRaceStartRaceResponse

`Gallop.MsgPack.Formatters.RatingRaceStartRaceResponseFormatter$Deserialize @0x488d554` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## RatingRaceStartRaceResponse_CommonResponse

`Gallop.MsgPack.Formatters.RatingRaceStartRaceResponse_CommonResponseFormatter$Deserialize @0x488dcf0` | 模式：? | key 数：2

## RatingRaceStartRaceTask

`Gallop.RatingRaceStartRaceTask$Deserialize @0x488e908` | 模式：? | key 数：0

## ReadInfoRequest

`Gallop.MsgPack.Formatters.ReadInfoRequestFormatter$Deserialize @0x489a00c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | add_home_story_data_array |
| 1 | add_short_episode_data_array |
| 2 | add_home_poster_data_array |
| 3 | add_tutorial_guide_data_array |
| 4 | add_released_episode_data_array |
| 5 | add_home_banner_data_array |
| 6 | add_campaign_walking_data |
| 7 | add_viewed_story_array |
| 8 | product_open_data_array |

读类型：nested, int64

## UltimateRaceClearedHistoryRequest

`Gallop.MsgPack.Formatters.UltimateRaceClearedHistoryRequestFormatter$Deserialize @0x48d5144` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |

读类型：int32, nested, int64

## UltimateRaceClearedHistoryResponse

`Gallop.MsgPack.Formatters.UltimateRaceClearedHistoryResponseFormatter$Deserialize @0x48d63cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UltimateRaceClearedHistoryResponse_CommonResponse

`Gallop.MsgPack.Formatters.UltimateRaceClearedHistoryResponse_CommonResponseFormatter$Deserialize @0x48d6b68` | 模式：Map | key 数：0

读类型：nested

## UltimateRaceClearedHistoryTask

`Gallop.UltimateRaceClearedHistoryTask$Deserialize @0x48d7780` | 模式：? | key 数：2

## UltimateRaceData

`Gallop.MsgPack.Formatters.UltimateRaceDataFormatter$Deserialize @0x48d8220` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | Id |
| 1 | BgId |
| 2 | BgSubId |
| 3 | NoticeDate |
| 4 | StartDate |
| 5 | EndDate |

读类型：int32, nested

## UltimateRaceIndexRequest

`Gallop.MsgPack.Formatters.UltimateRaceIndexRequestFormatter$Deserialize @0x48d9f54` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeMultiRaceReserveDeck

`Gallop.MsgPack.Formatters.SingleModeMultiRaceReserveDeckFormatter$Deserialize @0x48e2154` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | deck_num |
| 1 | deck_name |
| 2 | add_race_array |
| 3 | cancel_race_array |
| 4 | is_default |

读类型：int32, nested

## SingleModeMultiRaceReserveRequestCommon

`Gallop.MsgPack.Formatters.SingleModeMultiRaceReserveRequestCommonFormatter$Deserialize @0x48e2bf8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | multi_race_reserve_deck |

读类型：nested

## SingleModeMultiRaceReserveRequest

`Gallop.MsgPack.Formatters.SingleModeMultiRaceReserveRequestFormatter$Deserialize @0x48e4704` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | single_mode_multi_race_reserve_request_common |

读类型：nested, int64, int32

## SingleModeMultiRaceReserveResponse

`Gallop.MsgPack.Formatters.SingleModeMultiRaceReserveResponseFormatter$Deserialize @0x48e5a48` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeMultiRaceReserveResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeMultiRaceReserveResponse_CommonResponseFormatter$Deserialize @0x48e61e4` | 模式：Map | key 数：0

读类型：nested

## SingleModeMultiRaceReserveTask

`Gallop.SingleModeMultiRaceReserveTask$Deserialize @0x48e6dfc` | 模式：? | key 数：2

## SingleModeNpcResult

`Gallop.MsgPack.Formatters.SingleModeNpcResultFormatter$Deserialize @0x48e73ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | npc_id |
| 1 | result_rank |

读类型：int32

## SingleModeNpcTeamData

`Gallop.MsgPack.Formatters.SingleModeNpcTeamDataFormatter$Deserialize @0x48e7c74` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | distance_type |
| 1 | member_id |
| 2 | base_npc_id |
| 3 | npc_id |
| 4 | running_style |

读类型：int32

## SingleModeParamsIncDecInfo

`Gallop.MsgPack.Formatters.SingleModeParamsIncDecInfoFormatter$Deserialize @0x48e9e28` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_type |
| 1 | value |

读类型：int32

## SingleModePostResultRequest

`Gallop.MsgPack.Formatters.SingleModePostResultRequestFormatter$Deserialize @0x48eb93c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModePostResultResponse

`Gallop.MsgPack.Formatters.SingleModePostResultResponseFormatter$Deserialize @0x48ecb7c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModePostResultResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModePostResultResponse_CommonResponseFormatter$Deserialize @0x48ed16c` | 模式：Map | key 数：0

## SingleModePostResultTask

`Gallop.SingleModePostResultTask$Deserialize @0x48edc94` | 模式：? | key 数：0

## SingleModeRaceAddRewardInfo

`Gallop.MsgPack.Formatters.SingleModeRaceAddRewardInfoFormatter$Deserialize @0x48ee744` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | campaign_id |
| 1 | program_id |
| 2 | reward_date |
| 3 | reward_count |

读类型：int32

## SingleModeRaceCondition

`Gallop.MsgPack.Formatters.SingleModeRaceConditionFormatter$Deserialize @0x48eef34` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | weather |
| 2 | ground_condition |

## SingleModeRaceEndRequest

`Gallop.MsgPack.Formatters.SingleModeRaceEndRequestFormatter$Deserialize @0x48f0e64` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeRaceEndResponse

`Gallop.MsgPack.Formatters.SingleModeRaceEndResponseFormatter$Deserialize @0x48f20ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeRaceEndResponse_CommonResponseFormatter$Deserialize @0x48f3794` | 模式：Map | key 数：0

读类型：nested

## SingleModeLoadRequest

`Gallop.MsgPack.Formatters.SingleModeLoadRequestFormatter$Deserialize @0x48f6b88` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeLoadResponse

`Gallop.MsgPack.Formatters.SingleModeLoadResponseFormatter$Deserialize @0x48f7dc8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLoadResponse_CommonResponseFormatter$Deserialize @0x48f86c8` | 模式：Map | key 数：0

读类型：nested

## SingleModeLoadTask

`Gallop.SingleModeLoadTask$Deserialize @0x48f93ac` | 模式：? | key 数：0

## DebugTutorialSkipRequest

`Gallop.MsgPack.Formatters.DebugTutorialSkipRequestFormatter$Deserialize @0x49091e0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## DebugTutorialSkipResponse

`Gallop.MsgPack.Formatters.DebugTutorialSkipResponseFormatter$Deserialize @0x490a420` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugTutorialSkipResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugTutorialSkipResponse_CommonResponseFormatter$Deserialize @0x490ab0c` | 模式：Map | key 数：0

读类型：int32

## DebugTutorialSkipTask

`Gallop.DebugTutorialSkipTask$Deserialize @0x490b730` | 模式：? | key 数：2

## DebugUpdateTeamRankRequest

`Gallop.MsgPack.Formatters.DebugUpdateTeamRankRequestFormatter$Deserialize @0x490d224` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | rank |

## DebugUpdateTeamRankResponse

`Gallop.MsgPack.Formatters.DebugUpdateTeamRankResponseFormatter$Deserialize @0x490e4ac` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## DebugUpdateTeamRankResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugUpdateTeamRankResponse_CommonResponseFormatter$Deserialize @0x490ea9c` | 模式：? | key 数：0

## DebugUpdateTeamRankTask

`Gallop.DebugUpdateTeamRankTask$Deserialize @0x490f5c0` | 模式：? | key 数：0

## DefaultRunningStyle

`Gallop.MsgPack.Formatters.DefaultRunningStyleFormatter$Deserialize @0x49105dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | running_style |

读类型：int32

## TeamStadiumStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamStadiumStartResponse_CommonResponseFormatter$Deserialize @0x49200d8` | 模式：Map | key 数：0

读类型：nested, int32

## TeamStadiumStartTask

`Gallop.TeamStadiumStartTask$Deserialize @0x4921614` | 模式：? | key 数：9

## TeamStadiumTeamDataAtFriend

`Gallop.MsgPack.Formatters.TeamStadiumTeamDataAtFriendFormatter$Deserialize @0x49230c4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | distance_type |
| 1 | member_id |
| 2 | running_style |
| 3 | trained_chara |

读类型：int32, nested

## TeamStadiumTeamData

`Gallop.MsgPack.Formatters.TeamStadiumTeamDataFormatter$Deserialize @0x49239f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | distance_type |
| 1 | member_id |
| 2 | trained_chara_id |
| 3 | running_style |

读类型：int32

## TeamStadiumTeamEditRequest

`Gallop.MsgPack.Formatters.TeamStadiumTeamEditRequestFormatter$Deserialize @0x49257c4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_data_array |
| 1 | team_evaluation_point |

读类型：nested, int64, int32

## TeamStadiumTeamEditResponse

`Gallop.MsgPack.Formatters.TeamStadiumTeamEditResponseFormatter$Deserialize @0x4926b54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamStadiumTeamEditResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamStadiumTeamEditResponse_CommonResponseFormatter$Deserialize @0x4927474` | 模式：Map | key 数：0

读类型：nested, int32

## TeamStadiumTeamEditTask

`Gallop.TeamStadiumTeamEditTask$Deserialize @0x492811c` | 模式：? | key 数：2

## TeamStadiumTotalScoreInfo

`Gallop.MsgPack.Formatters.TeamStadiumTotalScoreInfoFormatter$Deserialize @0x49286cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | final_total_score |
| 1 | all_race_result_score_bonus |

读类型：int32

## TeamStadiumUserDetailRequest

`Gallop.MsgPack.Formatters.TeamStadiumUserDetailRequestFormatter$Deserialize @0x492a820` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_viewer_id |

读类型：int64, nested, int32

## TeamStadiumUserDetailResponse

`Gallop.MsgPack.Formatters.TeamStadiumUserDetailResponseFormatter$Deserialize @0x492bad8` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## TeamStadiumUserDetailResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamStadiumUserDetailResponse_CommonResponseFormatter$Deserialize @0x492c3d8` | 模式：? | key 数：0

## TeamStadiumUserDetailTask

`Gallop.TeamStadiumUserDetailTask$Deserialize @0x492d0bc` | 模式：? | key 数：0

## TeamStadiumUser

`Gallop.MsgPack.Formatters.TeamStadiumUserFormatter$Deserialize @0x492d724` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_class |
| 1 | best_team_class |
| 2 | best_point |

## TeamStadiumWinningRewardContent

`Gallop.MsgPack.Formatters.TeamStadiumWinningRewardContentFormatter$Deserialize @0x4934950` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | round |
| 1 | item_category |
| 2 | item_id |
| 3 | item_num |
| 4 | box_color_type |

读类型：int32

## TeamStadiumWinningRewardInfo

`Gallop.MsgPack.Formatters.TeamStadiumWinningRewardInfoFormatter$Deserialize @0x49350c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | round |
| 1 | box_color_type |

读类型：int32

## MinigameResultDetail

`Gallop.MsgPack.Formatters.MinigameResultDetailFormatter$Deserialize @0x4986f6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | get_id |
| 1 | chara_id |
| 2 | dress_id |
| 3 | motion |
| 4 | face |

读类型：int32, nested

## MinigameResult

`Gallop.MsgPack.Formatters.MinigameResultFormatter$Deserialize @0x498793c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | result_state |
| 1 | result_value |
| 2 | result_detail_array |

读类型：int32, nested

## MissionLoadRequest

`Gallop.MsgPack.Formatters.MissionLoadRequestFormatter$Deserialize @0x498c8b0` | 模式：? | key 数：0

## MissionLoadResponse

`Gallop.MsgPack.Formatters.MissionLoadResponseFormatter$Deserialize @0x498daf0` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## MissionLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.MissionLoadResponse_CommonResponseFormatter$Deserialize @0x498e28c` | 模式：? | key 数：2

## MissionLoadTask

`Gallop.MissionLoadTask$Deserialize @0x498eea4` | 模式：? | key 数：0

## MissionReceiveRequest

`Gallop.MsgPack.Formatters.MissionReceiveRequestFormatter$Deserialize @0x4990a38` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | mission_id_array |

读类型：nested, int64, int32

## MissionReceiveResponse

`Gallop.MsgPack.Formatters.MissionReceiveResponseFormatter$Deserialize @0x4991d7c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## MissionReceiveResponse_CommonResponse

`Gallop.MsgPack.Formatters.MissionReceiveResponse_CommonResponseFormatter$Deserialize @0x499267c` | 模式：Map | key 数：0

读类型：nested

## MissionReceiveTask

`Gallop.MissionReceiveTask$Deserialize @0x4993360` | 模式：? | key 数：0

## SingleModeArcSpecialMatchInfo

`Gallop.MsgPack.Formatters.SingleModeArcSpecialMatchInfoFormatter$Deserialize @0x49aaaf0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_special_match |
| 1 | params_inc_dec_info_array |

读类型：int32, nested

## SingleModeArcStartRequest

`Gallop.MsgPack.Formatters.SingleModeArcStartRequestFormatter$Deserialize @0x49acbb0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | start_chara |
| 1 | tp_info |
| 2 | current_money |
| 3 | use_tp |
| 4 | current_succession_rank_point |

## SingleModeArcStartResponse

`Gallop.MsgPack.Formatters.SingleModeArcStartResponseFormatter$Deserialize @0x49ae040` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeArcStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcStartResponse_CommonResponseFormatter$Deserialize @0x49ae940` | 模式：? | key 数：0

## SingleModeArcStartTask

`Gallop.SingleModeArcStartTask$Deserialize @0x49af624` | 模式：? | key 数：0

## SingleModeBonusEffect

`Gallop.MsgPack.Formatters.SingleModeBonusEffectFormatter$Deserialize @0x49c26b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_type |
| 1 | min |
| 2 | max |

读类型：int32

## SingleModeChangeRunningStyleRequest

`Gallop.MsgPack.Formatters.SingleModeChangeRunningStyleRequestFormatter$Deserialize @0x49c43d4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | running_style |
| 2 | current_turn |

读类型：int32, nested, int64

## HeroesLoadInfo

`Gallop.MsgPack.Formatters.HeroesLoadInfoFormatter$Deserialize @0x49c807c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | heroes_id |
| 1 | stage |
| 2 | stage_step |
| 3 | resume_state |
| 4 | team_trained_chara_id_array |
| 5 | entry_trained_chara_id_array |
| 6 | league_score |
| 7 | final_load_index_info |

读类型：int32, nested

## HeroesMember

`Gallop.MsgPack.Formatters.HeroesMemberFormatter$Deserialize @0x49c8af0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara |
| 1 | team_member_id |

读类型：int32, nested

## HeroesPastResult

`Gallop.MsgPack.Formatters.HeroesPastResultFormatter$Deserialize @0x49ccd10` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | heroes_id |
| 1 | league_rank |
| 2 | league_score |
| 3 | is_finalist |

## HeroesRankingChara

`Gallop.MsgPack.Formatters.HeroesRankingCharaFormatter$Deserialize @0x49d0d60` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_member_id |
| 1 | trained_chara_id |
| 2 | card_id |
| 3 | final_grade |
| 4 | rarity |
| 5 | talent_level |
| 6 | race_cloth_id |
| 7 | running_style |

读类型：int32

## HeroesRankingRecord

`Gallop.MsgPack.Formatters.HeroesRankingRecordFormatter$Deserialize @0x49d25c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | rank |
| 1 | league_score |
| 2 | viewer_id |
| 3 | snapshot_id |
| 4 | team_name |
| 5 | honor_data |
| 6 | team_member_array |
| 7 | leader_chara_id |
| 8 | leader_chara_dress_id |

读类型：int32, nested, int64

## HeroesResponseStage1FinishSet

`Gallop.MsgPack.Formatters.HeroesResponseStage1FinishSetFormatter$Deserialize @0x49d32b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | reward_array |
| 1 | reward_summary_info |
| 2 | hero_gauge |
| 3 | hero_skill_id |

读类型：nested, int32

## HeroesResponseStage1GetOpponentTeamInfo

`Gallop.MsgPack.Formatters.HeroesResponseStage1GetOpponentTeamInfoFormatter$Deserialize @0x49d3db0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | set_info |
| 1 | round_info_array |
| 2 | race_item_info_array |

读类型：nested

## HeroesResponseStage1GrandResult

`Gallop.MsgPack.Formatters.HeroesResponseStage1GrandResultFormatter$Deserialize @0x49d4a80` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | before_league_score |
| 1 | after_league_score |
| 2 | reward_summary_info |
| 3 | before_hero_gauge |
| 4 | after_hero_gauge |
| 5 | own_chara_race_stats_array |

读类型：int32, nested

## HeroesResponseStage1StartSet

`Gallop.MsgPack.Formatters.HeroesResponseStage1StartSetFormatter$Deserialize @0x49d5610` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | set_info |
| 1 | round_result_array |
| 2 | item_info_array |

读类型：nested

## HeroesRoundInfo

`Gallop.MsgPack.Formatters.HeroesRoundInfoFormatter$Deserialize @0x49d60b0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | round |
| 1 | race_horse_data_array |
| 2 | opponent_team_info |

读类型：int32, nested

## HeroesRoundResult

`Gallop.MsgPack.Formatters.HeroesRoundResultFormatter$Deserialize @0x49d6c40` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | round_info |
| 1 | race_scenario |
| 2 | random_seed |
| 3 | gained_league_score |
| 4 | gained_hero_gauge |

读类型：nested, int32

## HeroesSetInfo

`Gallop.MsgPack.Formatters.HeroesSetInfoFormatter$Deserialize @0x49d7830` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | season |
| 1 | weather |
| 2 | ground_condition |
| 3 | race_instance_id |

读类型：int32

## HeroesStage1CheckHeroSkillRequest

`Gallop.MsgPack.Formatters.HeroesStage1CheckHeroSkillRequestFormatter$Deserialize @0x49d93e4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## HeroesStage1CheckHeroSkillResponse

`Gallop.MsgPack.Formatters.HeroesStage1CheckHeroSkillResponseFormatter$Deserialize @0x49da624` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesStage1CheckHeroSkillResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1CheckHeroSkillResponse_CommonResponseFormatter$Deserialize @0x49dac14` | 模式：Map | key 数：0

## HeroesStage1CheckHeroSkillTask

`Gallop.HeroesStage1CheckHeroSkillTask$Deserialize @0x49db73c` | 模式：? | key 数：0

## HeroesStage1CheckOpponentTeamsRequest

`Gallop.MsgPack.Formatters.HeroesStage1CheckOpponentTeamsRequestFormatter$Deserialize @0x49dd0cc` | 模式：? | key 数：0

## GachaBannerInfo

`Gallop.MsgPack.Formatters.GachaBannerInfoFormatter$Deserialize @0x49df0f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## GachaCampaignInfo

`Gallop.MsgPack.Formatters.GachaCampaignInfoFormatter$Deserialize @0x49df800` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |
| 1 | is_campaign_draw_enable_single |
| 2 | is_campaign_draw_enable_multi |

读类型：int32

## GachaExecHistory

`Gallop.MsgPack.Formatters.GachaExecHistoryFormatter$Deserialize @0x49ee21c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | exec_history_id |
| 1 | gacha_id |
| 2 | gacha_card_type |
| 3 | draw_type |
| 4 | draw_num |
| 5 | cost_id |
| 6 | cost_count |
| 7 | create_time |

读类型：int32, nested

## GachaExecRequest

`Gallop.MsgPack.Formatters.GachaExecRequestFormatter$Deserialize @0x49f0408` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gacha_id |
| 1 | draw_type |
| 2 | draw_num |
| 3 | current_num |
| 4 | current_stock_num |
| 5 | item_id |
| 6 | draw_guarantee_card_id |

读类型：int32, nested, int64

## GachaExecResponse

`Gallop.MsgPack.Formatters.GachaExecResponseFormatter$Deserialize @0x49f1820` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeRaceEndTask

`Gallop.SingleModeRaceEndTask$Deserialize @0x49f35ac` | 模式：? | key 数：0

## SingleModeRaceEntryRequest

`Gallop.MsgPack.Formatters.SingleModeRaceEntryRequestFormatter$Deserialize @0x49f5160` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeRaceEntryResponse

`Gallop.MsgPack.Formatters.SingleModeRaceEntryResponseFormatter$Deserialize @0x49f6418` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeRaceEntryResponse_CommonResponseFormatter$Deserialize @0x49f7130` | 模式：Map | key 数：0

读类型：nested

## SingleModeRaceEntryTask

`Gallop.SingleModeRaceEntryTask$Deserialize @0x49f8084` | 模式：? | key 数：0

## SingleModeRaceOutRequest

`Gallop.MsgPack.Formatters.SingleModeRaceOutRequestFormatter$Deserialize @0x4a04f34` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeRaceOutResponse

`Gallop.MsgPack.Formatters.SingleModeRaceOutResponseFormatter$Deserialize @0x4a061bc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeRaceOutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeRaceOutResponse_CommonResponseFormatter$Deserialize @0x4a06d74` | 模式：Map | key 数：0

读类型：nested

## SingleModeRaceOutTask

`Gallop.SingleModeRaceOutTask$Deserialize @0x4a07bf0` | 模式：? | key 数：0

## SingleModeRaceRandomProgram

`Gallop.MsgPack.Formatters.SingleModeRaceRandomProgramFormatter$Deserialize @0x4a09144` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | turn |
| 1 | program_id |

读类型：int32

## GachaInfoList

`Gallop.MsgPack.Formatters.GachaInfoListFormatter$Deserialize @0x4a0c1b8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |
| 1 | is_daily_draw_end |
| 2 | prize_selected_card_type |
| 3 | prize_selected_card_id |
| 4 | is_campaign_draw_enable_single |
| 5 | is_campaign_draw_enable_multi |
| 6 | remain_stock_num_single |
| 7 | remain_stock_num_multi |
| 8 | web_text |
| 9 | remain_paid_draw_num |
| 10 | buma_remaining_draw_count |
| 11 | buma_max_draw_count |

## GachaLimitExchangeRequest

`Gallop.MsgPack.Formatters.GachaLimitExchangeRequestFormatter$Deserialize @0x4a0e530` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | gacha_id |
| 1 | card_type |
| 2 | card_id |
| 3 | current_num |

## GachaLimitExchangeResponse

`Gallop.MsgPack.Formatters.GachaLimitExchangeResponseFormatter$Deserialize @0x4a0f8a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## GachaLimitExchangeResponse_CommonResponse

`Gallop.MsgPack.Formatters.GachaLimitExchangeResponse_CommonResponseFormatter$Deserialize @0x4a10304` | 模式：Map | key 数：0

读类型：nested

## GachaLimitExchangeTask

`Gallop.GachaLimitExchangeTask$Deserialize @0x4a110c0` | 模式：? | key 数：2

读类型：nested

## GachaLimitInfo

`Gallop.MsgPack.Formatters.GachaLimitInfoFormatter$Deserialize @0x4a11910` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | limit_item_list |
| 1 | expired_limit_item_list |
| 2 | reward_summary_info |

读类型：nested

## GachaLimitItemInfo

`Gallop.MsgPack.Formatters.GachaLimitItemInfoFormatter$Deserialize @0x4a12238` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gacha_id |
| 1 | num |
| 2 | converted_item_num |

读类型：int32

## GachaLoadRequest

`Gallop.MsgPack.Formatters.GachaLoadRequestFormatter$Deserialize @0x4a155d4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## GachaLoadResponse

`Gallop.MsgPack.Formatters.GachaLoadResponseFormatter$Deserialize @0x4a16814` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## GachaLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.GachaLoadResponse_CommonResponseFormatter$Deserialize @0x4a1752c` | 模式：Map | key 数：0

读类型：nested

## GachaLoadTask

`Gallop.GachaLoadTask$Deserialize @0x4a18480` | 模式：? | key 数：0

## GachaPrizeHistory

`Gallop.MsgPack.Formatters.GachaPrizeHistoryFormatter$Deserialize @0x4a1d700` | 模式：? | key 数：7

| key | 字段名 |
|---|---|
| 0 | result_info_array |
| 1 | exec_time |

## GachaPrizeResultInfo

`Gallop.MsgPack.Formatters.GachaPrizeResultInfoFormatter$Deserialize @0x4a1e0a4` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | place |
| 1 | num |

## GachaResultData

`Gallop.MsgPack.Formatters.GachaResultDataFormatter$Deserialize @0x4a2168c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_type |
| 1 | card_id |
| 2 | piece_id |
| 3 | common_item_category |
| 4 | common_item_id |
| 5 | convert_piece_num |
| 6 | convert_common_item_num |
| 7 | additional_piece_num |
| 8 | new_flag |
| 9 | win_prize |

读类型：int32

## GroupOutingInfo

`Gallop.MsgPack.Formatters.GroupOutingInfoFormatter$Deserialize @0x4a333d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | CharaId |
| 1 | IsOuting |
| 2 | StoryStep |

读类型：int32

## GuestOutingInfo

`Gallop.MsgPack.Formatters.GuestOutingInfoFormatter$Deserialize @0x4a33c38` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | SupportCardId |
| 1 | StoryStep |
| 2 | GroupOutingInfoList |

读类型：int32, nested

## StoryEventAnnounceRequest

`Gallop.MsgPack.Formatters.StoryEventAnnounceRequestFormatter$Deserialize @0x4a37ea0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## StoryEventAnnounceResponse

`Gallop.MsgPack.Formatters.StoryEventAnnounceResponseFormatter$Deserialize @0x4a390e0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## StoryEventAnnounceResponse_CommonResponse

`Gallop.MsgPack.Formatters.StoryEventAnnounceResponse_CommonResponseFormatter$Deserialize @0x4a3987c` | 模式：Map | key 数：0

读类型：nested

## StoryEventAnnounceTask

`Gallop.StoryEventAnnounceTask$Deserialize @0x4a3a494` | 模式：? | key 数：2

## StoryEventBingoData

`Gallop.MsgPack.Formatters.StoryEventBingoDataFormatter$Deserialize @0x4a3aa44` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | sheet_num |
| 1 | line_num |

读类型：int32

## StoryEventCharaBonus

`Gallop.MsgPack.Formatters.StoryEventCharaBonusFormatter$Deserialize @0x4a3b30c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | card_type |
| 2 | card_id |
| 3 | bonus |
| 4 | is_rental |

## StoryEventGetSupportCardData

`Gallop.MsgPack.Formatters.StoryEventGetSupportCardDataFormatter$Deserialize @0x4a3ed5c` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | support_card_id |

## StoryEventIndexRequest

`Gallop.MsgPack.Formatters.StoryEventIndexRequestFormatter$Deserialize @0x4a40bbc` | 模式：Map | key 数：0

读类型：int64, nested, int32

## StoryEventIndexResponse

`Gallop.MsgPack.Formatters.StoryEventIndexResponseFormatter$Deserialize @0x4a41dfc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## StoryEventIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.StoryEventIndexResponse_CommonResponseFormatter$Deserialize @0x4a42b2c` | 模式：Map | key 数：0

读类型：int32, nested, bool

## StoryEventIndexTask

`Gallop.StoryEventIndexTask$Deserialize @0x4a43a8c` | 模式：? | key 数：0

## StoryEventReceiveMissionRequest

`Gallop.MsgPack.Formatters.StoryEventReceiveMissionRequestFormatter$Deserialize @0x4a48f84` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | mission_id_array |

读类型：nested, int64, int32

## StoryEventReceiveMissionResponse

`Gallop.MsgPack.Formatters.StoryEventReceiveMissionResponseFormatter$Deserialize @0x4a4a2c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## StoryEventReceiveMissionResponse_CommonResponse

`Gallop.MsgPack.Formatters.StoryEventReceiveMissionResponse_CommonResponseFormatter$Deserialize @0x4a4af58` | 模式：? | key 数：0

## StoryEventReceiveMissionTask

`Gallop.StoryEventReceiveMissionTask$Deserialize @0x4a4be38` | 模式：? | key 数：0

## StoryEventReceiveMusicRequest

`Gallop.MsgPack.Formatters.StoryEventReceiveMusicRequestFormatter$Deserialize @0x4a4d888` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |

## CardGetCardEventSkillRequest

`Gallop.MsgPack.Formatters.CardGetCardEventSkillRequestFormatter$Deserialize @0x4a55480` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |

读类型：int32, nested, int64

## CardGetCardEventSkillResponse

`Gallop.MsgPack.Formatters.CardGetCardEventSkillResponseFormatter$Deserialize @0x4a56708` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CardGetCardEventSkillResponse_CommonResponse

`Gallop.MsgPack.Formatters.CardGetCardEventSkillResponse_CommonResponseFormatter$Deserialize @0x4a56ea4` | 模式：Map | key 数：0

读类型：nested

## CardGetCardEventSkillTask

`Gallop.CardGetCardEventSkillTask$Deserialize @0x4a57abc` | 模式：? | key 数：0

## CardGetReleaseCardRequest

`Gallop.MsgPack.Formatters.CardGetReleaseCardRequestFormatter$Deserialize @0x4a594f0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CardGetReleaseCardResponse

`Gallop.MsgPack.Formatters.CardGetReleaseCardResponseFormatter$Deserialize @0x4a5a730` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CardGetReleaseCardResponse_CommonResponse

`Gallop.MsgPack.Formatters.CardGetReleaseCardResponse_CommonResponseFormatter$Deserialize @0x4a5aecc` | 模式：? | key 数：0

## CardGetReleaseCardTask

`Gallop.CardGetReleaseCardTask$Deserialize @0x4a5bae4` | 模式：? | key 数：0

## CardRarityUpgradeRequest

`Gallop.MsgPack.Formatters.CardRarityUpgradeRequestFormatter$Deserialize @0x4a5faf4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | new_rarity |
| 2 | now_rarity |

读类型：int32, nested, int64

## CardRarityUpgradeResponse

`Gallop.MsgPack.Formatters.CardRarityUpgradeResponseFormatter$Deserialize @0x4a60e3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CardRarityUpgradeResponse_CommonResponse

`Gallop.MsgPack.Formatters.CardRarityUpgradeResponse_CommonResponseFormatter$Deserialize @0x4a6173c` | 模式：Map | key 数：0

读类型：nested

## CardRarityUpgradeTask

`Gallop.CardRarityUpgradeTask$Deserialize @0x4a62420` | 模式：? | key 数：0

## CardSellPieceRequest

`Gallop.MsgPack.Formatters.CardSellPieceRequestFormatter$Deserialize @0x4a63fb4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | sell_piece_data_array |

读类型：nested, int64, int32

## CardSellPieceResponse

`Gallop.MsgPack.Formatters.CardSellPieceResponseFormatter$Deserialize @0x4a652f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CardSellPieceResponse_CommonResponse

`Gallop.MsgPack.Formatters.CardSellPieceResponse_CommonResponseFormatter$Deserialize @0x4a65bf8` | 模式：Map | key 数：0

读类型：nested

## CardSellPieceTask

`Gallop.CardSellPieceTask$Deserialize @0x4a668dc` | 模式：? | key 数：0

## CardSkillUpgradeRequest

`Gallop.MsgPack.Formatters.CardSkillUpgradeRequestFormatter$Deserialize @0x4a68580` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | skill_id |
| 2 | skill_level |
| 3 | new_skill_level |

读类型：int32, nested, int64

## FanRaidFansInfo

`Gallop.MsgPack.Formatters.FanRaidFansInfoFormatter$Deserialize @0x4aa82cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | all_gained_fans |
| 1 | individual_gained_fans |

读类型：int32, int64

## FanRaidIndexRequest

`Gallop.MsgPack.Formatters.FanRaidIndexRequestFormatter$Deserialize @0x4aa9de4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## FanRaidIndexResponse

`Gallop.MsgPack.Formatters.FanRaidIndexResponseFormatter$Deserialize @0x4aab024` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## FanRaidIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.FanRaidIndexResponse_CommonResponseFormatter$Deserialize @0x4aaba9c` | 模式：? | key 数：0

## FanRaidIndexTask

`Gallop.FanRaidIndexTask$Deserialize @0x4aac814` | 模式：? | key 数：0

## FanRaidPollingRequest

`Gallop.MsgPack.Formatters.FanRaidPollingRequestFormatter$Deserialize @0x4aae4d4` | 模式：? | key 数：0

## FanRaidPollingResponse

`Gallop.MsgPack.Formatters.FanRaidPollingResponseFormatter$Deserialize @0x4aaf714` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## FanRaidPollingResponse_CommonResponse

`Gallop.MsgPack.Formatters.FanRaidPollingResponse_CommonResponseFormatter$Deserialize @0x4aafeb4` | 模式：Map | key 数：0

读类型：int32, int64

## FanRaidPollingTask

`Gallop.FanRaidPollingTask$Deserialize @0x4ab0a84` | 模式：? | key 数：0

## FanRaidSingleModeResult

`Gallop.MsgPack.Formatters.FanRaidSingleModeResultFormatter$Deserialize @0x4ab2094` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | fan_raid_id |
| 1 | gain_fans |
| 2 | bonus_gain_fans |
| 3 | total_gain_fans |
| 4 | fan_raid_fans_info |
| 5 | get_all_individual_reward |
| 6 | individual_reward_summary_info |
| 7 | individual_reward_list |
| 8 | individual_reward_id_list |

读类型：int32, nested, bool

## changePracticePartnerResponse

`Gallop.MsgPack.Formatters.changePracticePartnerResponseFormatter$Deserialize @0x4abc974` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## changePracticePartnerResponse_CommonResponse

`Gallop.MsgPack.Formatters.changePracticePartnerResponse_CommonResponseFormatter$Deserialize @0x4abd110` | 模式：? | key 数：0

## changePracticePartnerTask

`Gallop.changePracticePartnerTask$Deserialize @0x4abddd0` | 模式：? | key 数：2

## FactorResearchDisplayReward

`Gallop.MsgPack.Formatters.FactorResearchDisplayRewardFormatter$Deserialize @0x4ada3a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | box_id |
| 1 | reward_array |

读类型：int32, nested

## FactorResearchFactorUpdateIndexRequest

`Gallop.MsgPack.Formatters.FactorResearchFactorUpdateIndexRequestFormatter$Deserialize @0x4adcab8` | 模式：? | key 数：0

## FactorResearchFactorUpdateIndexResponse

`Gallop.MsgPack.Formatters.FactorResearchFactorUpdateIndexResponseFormatter$Deserialize @0x4addcf8` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## FactorResearchFactorUpdateIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.FactorResearchFactorUpdateIndexResponse_CommonResponseFormatter$Deserialize @0x4ade2e8` | 模式：? | key 数：2

## FactorResearchFactorUpdateIndexTask

`Gallop.FactorResearchFactorUpdateIndexTask$Deserialize @0x4adee10` | 模式：? | key 数：0

## FactorResearchFactorUpdateRequest

`Gallop.MsgPack.Formatters.FactorResearchFactorUpdateRequestFormatter$Deserialize @0x4ae0a4c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | before_factor_id |
| 2 | after_factor_id |

读类型：int32, nested, int64

## FactorResearchFactorUpdateResponse

`Gallop.MsgPack.Formatters.FactorResearchFactorUpdateResponseFormatter$Deserialize @0x4ae1d94` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## FactorResearchFactorUpdateResponse_CommonResponse

`Gallop.MsgPack.Formatters.FactorResearchFactorUpdateResponse_CommonResponseFormatter$Deserialize @0x4ae2694` | 模式：Map | key 数：0

读类型：nested

## FactorResearchFactorUpdateTask

`Gallop.FactorResearchFactorUpdateTask$Deserialize @0x4ae3378` | 模式：? | key 数：2

## FactorResearchGaugeInfo

`Gallop.MsgPack.Formatters.FactorResearchGaugeInfoFormatter$Deserialize @0x4ae3b60` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | before_gauge |
| 1 | after_gauge |
| 2 | before_gauge_stock_num |
| 3 | after_gauge_stock_num |
| 4 | is_gauge_stock_limit |

读类型：int32

## FactorResearchIndexRequest

`Gallop.MsgPack.Formatters.FactorResearchIndexRequestFormatter$Deserialize @0x4ae5880` | 模式：Map | key 数：0

读类型：int64, nested, int32

## FactorResearchIndexResponse

`Gallop.MsgPack.Formatters.FactorResearchIndexResponseFormatter$Deserialize @0x4ae6ac0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## FactorResearchIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.FactorResearchIndexResponse_CommonResponseFormatter$Deserialize @0x4ae7a08` | 模式：Map | key 数：0

读类型：int32, nested

## FactorResearchIndexTask

`Gallop.FactorResearchIndexTask$Deserialize @0x4ae8a18` | 模式：? | key 数：2

## FactorResearchLoadInfo

`Gallop.MsgPack.Formatters.FactorResearchLoadInfoFormatter$Deserialize @0x4ae91f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | factor_research_event_id |
| 1 | factor_research_event_first_flag |
| 2 | factor_research_report_usable_flag |
| 3 | factor_research_gauge_info |

读类型：int32, nested, bool

## FactorSelectInfo

`Gallop.MsgPack.Formatters.FactorSelectInfoFormatter$Deserialize @0x4aebdf8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_id |
| 1 | factor_info_array |

读类型：int32, nested

## PhotoLibraryRequest

`Gallop.MsgPack.Formatters.PhotoLibraryRequestFormatter$Deserialize @0x4b37904` | 模式：Map | key 数：0

读类型：int64, nested, int32

## PhotoLibraryResponse

`Gallop.MsgPack.Formatters.PhotoLibraryResponseFormatter$Deserialize @0x4b38b44` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PhotoLibraryResponse_CommonResponse

`Gallop.MsgPack.Formatters.PhotoLibraryResponse_CommonResponseFormatter$Deserialize @0x4b39424` | 模式：Map | key 数：0

读类型：nested

## PhotoLibraryTask

`Gallop.PhotoLibraryTask$Deserialize @0x4b3a0f0` | 模式：? | key 数：0

## PhotoSetActivityRequest

`Gallop.MsgPack.Formatters.PhotoSetActivityRequestFormatter$Deserialize @0x4b3f2e8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | action_type |

读类型：int32, nested, int64

## PhotoSetActivityResponse

`Gallop.MsgPack.Formatters.PhotoSetActivityResponseFormatter$Deserialize @0x4b40570` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PhotoSetActivityResponse_CommonResponse

`Gallop.MsgPack.Formatters.PhotoSetActivityResponse_CommonResponseFormatter$Deserialize @0x4b40b60` | 模式：Map | key 数：0

## PhotoSetActivityTask

`Gallop.PhotoSetActivityTask$Deserialize @0x4b41688` | 模式：? | key 数：0

## BumaPaymentFinishRequest

`Gallop.MsgPack.Formatters.BumaPaymentFinishRequestFormatter$Deserialize @0x4b70ee8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | order_no |
| 1 | sdk_order_no |

读类型：nested, int64, int32

## IdleSingleModeCheckProgressLogRequest

`Gallop.MsgPack.Formatters.IdleSingleModeCheckProgressLogRequestFormatter$Deserialize @0x4b8db50` | 模式：? | key 数：0

## IdleSingleModeCheckProgressLogResponse

`Gallop.MsgPack.Formatters.IdleSingleModeCheckProgressLogResponseFormatter$Deserialize @0x4b8ed90` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## IdleSingleModeCheckProgressLogResponse_CommonResponse

`Gallop.MsgPack.Formatters.IdleSingleModeCheckProgressLogResponse_CommonResponseFormatter$Deserialize @0x4b8f380` | 模式：Map | key 数：0

## IdleSingleModeCheckProgressLogTask

`Gallop.IdleSingleModeCheckProgressLogTask$Deserialize @0x4b8fea8` | 模式：? | key 数：0

## IdleSingleModeEndInfo

`Gallop.MsgPack.Formatters.IdleSingleModeEndInfoFormatter$Deserialize @0x4b92a18` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_info |
| 1 | race_condition_array |
| 2 | unchecked_event_array |
| 3 | home_info |
| 4 | win_saddle_id_array |
| 5 | effected_factor_array |
| 6 | race_start_info |
| 7 | race_scenario |
| 8 | add_trophy_info |
| 9 | trophy_reward_info |
| 10 | prev_chara_grade |
| 11 | race_add_reward_info |
| 12 | reserved_race_info |
| 13 | mission_list |
| 14 | story_event_mission_list |
| 15 | start_dress_info |
| 16 | story_event_chara_bonus_list |
| 17 | resume_factor_select |
| 18 | race_random_program_array |
| 19 | race_reward_limit_more_list |
| 20 | skill_filter_setting_array |
| 21 | is_umaplan |
| 22 | reward_summary_info |

读类型：nested

## IdleSingleModeEndRequest

`Gallop.MsgPack.Formatters.IdleSingleModeEndRequestFormatter$Deserialize @0x4b955d4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## IdleSingleModeEndResponse

`Gallop.MsgPack.Formatters.IdleSingleModeEndResponseFormatter$Deserialize @0x4b96814` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## IdleSingleModeEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.IdleSingleModeEndResponse_CommonResponseFormatter$Deserialize @0x4b97114` | 模式：Map | key 数：0

读类型：nested

## IdleSingleModeEndTask

`Gallop.IdleSingleModeEndTask$Deserialize @0x4b97df8` | 模式：? | key 数：0

## IdleSingleModeGainInfo

`Gallop.MsgPack.Formatters.IdleSingleModeGainInfoFormatter$Deserialize @0x4b99978` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | speed |
| 1 | stamina |
| 2 | power |
| 3 | wiz |
| 4 | guts |
| 5 | max_speed |
| 6 | max_stamina |
| 7 | max_power |
| 8 | max_wiz |
| 9 | max_guts |
| 10 | proper_distance_short |
| 11 | proper_distance_mile |
| 12 | proper_distance_middle |
| 13 | proper_distance_long |
| 14 | proper_running_style_nige |
| 15 | proper_running_style_senko |
| 16 | proper_running_style_sashi |
| 17 | proper_running_style_oikomi |
| 18 | proper_ground_turf |
| 19 | proper_ground_dirt |
| 20 | skill_point |
| 21 | skill_tips_array |

读类型：nested, int32

## IdleSingleModeLoadInfo

`Gallop.MsgPack.Formatters.IdleSingleModeLoadInfoFormatter$Deserialize @0x4b9b4b8` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | single_mode_chara_light |
| 1 | playing_state |
| 2 | start_time |
| 3 | end_time |

## IdleSingleModeMultiRaceReserveDeckRequest

`Gallop.MsgPack.Formatters.IdleSingleModeMultiRaceReserveDeckRequestFormatter$Deserialize @0x4b9d418` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | scenario_id |
| 1 | multi_race_reserve_deck |

## IdleSingleModeMultiRaceReserveDeckResponse

`Gallop.MsgPack.Formatters.IdleSingleModeMultiRaceReserveDeckResponseFormatter$Deserialize @0x4b9e76c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## IdleSingleModeMultiRaceReserveDeckResponse_CommonResponse

`Gallop.MsgPack.Formatters.IdleSingleModeMultiRaceReserveDeckResponse_CommonResponseFormatter$Deserialize @0x4b9ef08` | 模式：? | key 数：0

## IdleSingleModeMultiRaceReserveDeckTask

`Gallop.IdleSingleModeMultiRaceReserveDeckTask$Deserialize @0x4b9fb20` | 模式：? | key 数：0

## HonorChangeHonorRequest

`Gallop.MsgPack.Formatters.HonorChangeHonorRequestFormatter$Deserialize @0x4ba6e6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | honor_id |

读类型：int32, nested, int64

## HonorChangeHonorResponse

`Gallop.MsgPack.Formatters.HonorChangeHonorResponseFormatter$Deserialize @0x4ba80f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HonorChangeHonorResponse_CommonResponse

`Gallop.MsgPack.Formatters.HonorChangeHonorResponse_CommonResponseFormatter$Deserialize @0x4ba86e4` | 模式：Map | key 数：0

## HonorChangeHonorTask

`Gallop.HonorChangeHonorTask$Deserialize @0x4ba920c` | 模式：? | key 数：2

读类型：nested

## HonorData

`Gallop.MsgPack.Formatters.HonorDataFormatter$Deserialize @0x4ba992c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | Id |
| 1 | Rank |
| 2 | Category |
| 3 | StartDate |
| 4 | EndDate |
| 5 | ConditionType |
| 6 | ConditionValue |
| 7 | ConditionValue2 |
| 8 | StepGroupId |
| 9 | StepOrder |

读类型：int32, nested

## HonorInfo

`Gallop.MsgPack.Formatters.HonorInfoFormatter$Deserialize @0x4baa158` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | honor_list |
| 1 | last_checked_time |

读类型：int64, nested

## HonorListRequest

`Gallop.MsgPack.Formatters.HonorListRequestFormatter$Deserialize @0x4babcf8` | 模式：? | key 数：1

## HonorListResponse

`Gallop.MsgPack.Formatters.HonorListResponseFormatter$Deserialize @0x4bacf38` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## HonorListResponse_CommonResponse

`Gallop.MsgPack.Formatters.HonorListResponse_CommonResponseFormatter$Deserialize @0x4bada30` | 模式：? | key 数：0

## HonorListTask

`Gallop.HonorListTask$Deserialize @0x4bae820` | 模式：? | key 数：2

## TrainedCharaLoadRequest

`Gallop.MsgPack.Formatters.TrainedCharaLoadRequestFormatter$Deserialize @0x4bbb7a8` | 模式：? | key 数：2

## TrainedCharaLoadResponse

`Gallop.MsgPack.Formatters.TrainedCharaLoadResponseFormatter$Deserialize @0x4bbc9e8` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## TrainedCharaLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.TrainedCharaLoadResponse_CommonResponseFormatter$Deserialize @0x4bbd448` | 模式：? | key 数：2

## TrainedCharaLoadTask

`Gallop.TrainedCharaLoadTask$Deserialize @0x4bbe204` | 模式：? | key 数：0

## TrainedCharaParam

`Gallop.MsgPack.Formatters.TrainedCharaParamFormatter$Deserialize @0x4bbeb64` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | skill |
| 1 | stamina |
| 2 | speed |
| 3 | power |
| 4 | guts |
| 5 | wiz |

## TrainedCharaRaceResult

`Gallop.MsgPack.Formatters.TrainedCharaRaceResultFormatter$Deserialize @0x4bbf688` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | turn |
| 1 | program_id |
| 2 | weather |
| 3 | ground_condition |
| 4 | running_style |
| 5 | result_rank |

读类型：int32

## TrainedCharaRemoveRequest

`Gallop.MsgPack.Formatters.TrainedCharaRemoveRequestFormatter$Deserialize @0x4bc1418` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id_array |

读类型：nested, int64, int32

## TrainedCharaRemoveResponse

`Gallop.MsgPack.Formatters.TrainedCharaRemoveResponseFormatter$Deserialize @0x4bc275c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TrainedCharaRemoveResponse_CommonResponse

`Gallop.MsgPack.Formatters.TrainedCharaRemoveResponse_CommonResponseFormatter$Deserialize @0x4bc3314` | 模式：Map | key 数：0

读类型：nested

## TrainedCharaRemoveTask

`Gallop.TrainedCharaRemoveTask$Deserialize @0x4bc4190` | 模式：? | key 数：2

## TrainedCharaSupportCardList

`Gallop.MsgPack.Formatters.TrainedCharaSupportCardListFormatter$Deserialize @0x4bc4978` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | position |
| 1 | support_card_id |
| 2 | exp |
| 3 | limit_break_count |
| 4 | is_rental |

读类型：int32

## TrainingChallengeExamInfo

`Gallop.MsgPack.Formatters.TrainingChallengeExamInfoFormatter$Deserialize @0x4bcb674` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | exam_id |
| 1 | high_score_value |
| 2 | result_type |
| 3 | high_score_trained_chara |
| 4 | is_challenged |

## TrainingChallengeExamSelectRequest

`Gallop.MsgPack.Formatters.TrainingChallengeExamSelectRequestFormatter$Deserialize @0x4bcf8a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | exam_id |

读类型：int32, nested, int64

## MapEventIndexResponse

`Gallop.MsgPack.Formatters.MapEventIndexResponseFormatter$Deserialize @0x4bd1b30` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## MapEventIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.MapEventIndexResponse_CommonResponseFormatter$Deserialize @0x4bd2b18` | 模式：Map | key 数：0

读类型：int32, nested

## MapEventIndexTask

`Gallop.MapEventIndexTask$Deserialize @0x4bd3bb0` | 模式：? | key 数：2

## MapEventLoadInfo

`Gallop.MsgPack.Formatters.MapEventLoadInfoFormatter$Deserialize @0x4bd4808` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | gauge |
| 2 | arrival_map_point_id |
| 3 | current_area_id |
| 4 | read_next_episode_id_array |
| 5 | is_area_open |
| 6 | first_access_flag |
| 7 | login_update_flag |
| 8 | map_point_exec_flag |
| 9 | ending_read_type |

读类型：int32, nested

## MapEventMovieTrailerDialogReadRequest

`Gallop.MsgPack.Formatters.MapEventMovieTrailerDialogReadRequestFormatter$Deserialize @0x4bda1e8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | next_episode_id |

读类型：int32, nested, int64

## MapEventMovieTrailerDialogReadResponse

`Gallop.MsgPack.Formatters.MapEventMovieTrailerDialogReadResponseFormatter$Deserialize @0x4bdb470` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## MapEventMovieTrailerDialogReadResponse_CommonResponse

`Gallop.MsgPack.Formatters.MapEventMovieTrailerDialogReadResponse_CommonResponseFormatter$Deserialize @0x4bdba60` | 模式：? | key 数：1

## MapEventMovieTrailerDialogReadTask

`Gallop.MapEventMovieTrailerDialogReadTask$Deserialize @0x4bdc588` | 模式：? | key 数：0

## MapEventPointExecRequest

`Gallop.MsgPack.Formatters.MapEventPointExecRequestFormatter$Deserialize @0x4bde81c` | 模式：? | key 数：10

| key | 字段名 |
|---|---|
| 0 | map_point_id |

## MapEventPointExecResponse

`Gallop.MsgPack.Formatters.MapEventPointExecResponseFormatter$Deserialize @0x4bdfaa4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## MapEventPointExecResponse_CommonResponse

`Gallop.MsgPack.Formatters.MapEventPointExecResponse_CommonResponseFormatter$Deserialize @0x4be071c` | 模式：Map | key 数：0

读类型：nested, int32

## MapEventPointExecTask

`Gallop.MapEventPointExecTask$Deserialize @0x4be15f4` | 模式：? | key 数：6

## SingleModeChangeRunningStyleResponse

`Gallop.MsgPack.Formatters.SingleModeChangeRunningStyleResponseFormatter$Deserialize @0x4bea790` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeChangeRunningStyleResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeChangeRunningStyleResponse_CommonResponseFormatter$Deserialize @0x4bead80` | 模式：Map | key 数：0

## SingleModeChangeRunningStyleTask

`Gallop.SingleModeChangeRunningStyleTask$Deserialize @0x4beb950` | 模式：? | key 数：0

## SingleModeChangeShortCutRequest

`Gallop.MsgPack.Formatters.SingleModeChangeShortCutRequestFormatter$Deserialize @0x4bed5d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | short_cut_state |
| 1 | current_turn |
| 2 | is_non_short_cut_unchecked_event |

读类型：int32, nested, int64

## SingleModeChangeShortCutResponse

`Gallop.MsgPack.Formatters.SingleModeChangeShortCutResponseFormatter$Deserialize @0x4bee920` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeChangeShortCutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeChangeShortCutResponse_CommonResponseFormatter$Deserialize @0x4bef380` | 模式：Map | key 数：0

读类型：nested

## SingleModeChangeShortCutTask

`Gallop.SingleModeChangeShortCutTask$Deserialize @0x4bf013c` | 模式：? | key 数：0

## SingleModeCharaEdit

`Gallop.MsgPack.Formatters.SingleModeCharaEditFormatter$Deserialize @0x4bf8110` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | selected_skill_ids |

读类型：int32, nested

## SingleModeChara

`Gallop.MsgPack.Formatters.SingleModeCharaFormatter$Deserialize @0x4bfbb08` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | single_mode_chara_id |
| 1 | card_id |
| 2 | chara_grade |
| 3 | speed |
| 4 | stamina |
| 5 | power |
| 6 | wiz |
| 7 | guts |
| 8 | vital |
| 9 | max_speed |
| 10 | max_stamina |
| 11 | max_power |
| 12 | max_wiz |
| 13 | max_guts |
| 14 | default_max_speed |
| 15 | default_max_stamina |
| 16 | default_max_power |
| 17 | default_max_wiz |
| 18 | default_max_guts |
| 19 | max_vital |
| 20 | motivation |
| 21 | fans |
| 22 | rarity |
| 23 | race_program_id |
| 24 | reserve_race_program_id |
| 25 | race_running_style |
| 26 | is_short_race |
| 27 | talent_level |
| 28 | skill_array |
| 29 | disable_skill_id_array |
| 30 | skill_tips_array |
| 31 | support_card_array |
| 32 | succession_trained_chara_id_1 |
| 33 | succession_trained_chara_id_2 |
| 34 | proper_distance_short |
| 35 | proper_distance_mile |
| 36 | proper_distance_middle |
| 37 | proper_distance_long |
| 38 | proper_running_style_nige |
| 39 | proper_running_style_senko |
| 40 | proper_running_style_sashi |
| 41 | proper_running_style_oikomi |
| 42 | proper_ground_turf |
| 43 | proper_ground_dirt |
| 44 | turn |
| 45 | skill_point |
| 46 | short_cut_state |
| 47 | state |
| 48 | playing_state |
| 49 | scenario_id |
| 50 | route_id |
| 51 | start_time |
| 52 | evaluation_info_array |
| 53 | training_level_info_array |
| 54 | nickname_id_array |
| 55 | chara_effect_id_array |
| 56 | route_race_id_array |
| 57 | guest_outing_info_array |
| 58 | skill_upgrade_info_array |
| 59 | is_non_short_cut_unchecked_event |

读类型：int32, nested

## SingleModeCharaInfo

`Gallop.MsgPack.Formatters.SingleModeCharaInfoFormatter$Deserialize @0x4bfd9d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | program_id |
| 2 | sense_bonus_ids |
| 3 | exec_commands |

读类型：int32, nested

## SingleModeCharaLight

`Gallop.MsgPack.Formatters.SingleModeCharaLightFormatter$Deserialize @0x4c00010` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | single_mode_chara_id |
| 1 | card_id |
| 2 | chara_grade |
| 3 | speed |
| 4 | stamina |
| 5 | power |
| 6 | wiz |
| 7 | guts |
| 8 | vital |
| 9 | max_vital |
| 10 | motivation |
| 11 | fans |
| 12 | rarity |
| 13 | race_program_id |
| 14 | reserve_race_turn |
| 15 | reserve_race_program_id |
| 16 | race_running_style |
| 17 | talent_level |
| 18 | proper_distance_short |
| 19 | proper_distance_mile |
| 20 | proper_distance_middle |
| 21 | proper_distance_long |
| 22 | proper_running_style_nige |
| 23 | proper_running_style_senko |
| 24 | proper_running_style_sashi |
| 25 | proper_running_style_oikomi |
| 26 | proper_ground_turf |
| 27 | proper_ground_dirt |
| 28 | turn |
| 29 | skill_point |
| 30 | short_cut_state |
| 31 | state |
| 32 | playing_state |
| 33 | scenario_id |
| 34 | route_id |
| 35 | succession_trained_chara_id_1 |
| 36 | succession_trained_chara_id_2 |
| 37 | route_race_id_array |
| 38 | difficulty_id |
| 39 | difficulty |
| 40 | training_challenge_id |

读类型：int32, nested

## CircleListResponse

`Gallop.MsgPack.Formatters.CircleListResponseFormatter$Deserialize @0x4c01284` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleListResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleListResponse_CommonResponseFormatter$Deserialize @0x4c020f4` | 模式：Map | key 数：0

读类型：nested

## CircleListTask

`Gallop.CircleListTask$Deserialize @0x4c031c0` | 模式：? | key 数：0

## CircleMakeRequest

`Gallop.MsgPack.Formatters.CircleMakeRequestFormatter$Deserialize @0x4c04ff8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | name |
| 1 | comment |
| 2 | join_style |
| 3 | policy |

读类型：nested, int64, int32

## CircleMakeResponse

`Gallop.MsgPack.Formatters.CircleMakeResponseFormatter$Deserialize @0x4c06424` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleMakeResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleMakeResponse_CommonResponseFormatter$Deserialize @0x4c06d24` | 模式：Map | key 数：0

读类型：nested

## CircleMakeTask

`Gallop.CircleMakeTask$Deserialize @0x4c07a08` | 模式：? | key 数：0

## CirclePostPartner

`Gallop.MsgPack.Formatters.CirclePostPartnerFormatter$Deserialize @0x4c0b164` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | practice_partner_info |
| 1 | post_comment_id |
| 2 | post_time |

## CircleProfileCardInfo

`Gallop.MsgPack.Formatters.CircleProfileCardInfoFormatter$Deserialize @0x4c0ecd4` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | dress_id |
| 2 | bg_id |
| 3 | card_bg_id |
| 4 | theme_id |
| 5 | support_card_id |
| 6 | illustration_type |
| 7 | comment |
| 8 | is_circle_info_aligned_right |
| 9 | image_offset_x |
| 10 | image_offset_y |
| 11 | image_rotate |
| 12 | image_scale |
| 13 | image_file_hash |

## CircleRanking

`Gallop.MsgPack.Formatters.CircleRankingFormatter$Deserialize @0x4c13ff0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | circle_id |
| 1 | point |
| 2 | monthly |
| 3 | rank |

读类型：int32, uint64

## CircleRequest

`Gallop.MsgPack.Formatters.CircleRequestFormatter$Deserialize @0x4c158c4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | circle_id |
| 1 | viewer_id |
| 2 | update_time |

读类型：int32, int64, nested

## CircleRoomEnterRequest

`Gallop.MsgPack.Formatters.CircleRoomEnterRequestFormatter$Deserialize @0x4c17418` | 模式：Map | key 数：0

读类型：int64, nested, int32

## DailyLegendRaceResumeResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceResumeResponseFormatter$Deserialize @0x4c31994` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyLegendRaceResumeResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceResumeResponse_CommonResponseFormatter$Deserialize @0x4c327bc` | 模式：Map | key 数：0

读类型：nested, int32

## DailyLegendRaceResumeTask

`Gallop.DailyLegendRaceResumeTask$Deserialize @0x4c33720` | 模式：? | key 数：0

## DailyRaceData

`Gallop.MsgPack.Formatters.DailyRaceDataFormatter$Deserialize @0x4c3747c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | daily_race_id |
| 1 | is_cleared |
| 2 | is_played |

读类型：int32

## DailyRaceGetRewardListRequest

`Gallop.MsgPack.Formatters.DailyRaceGetRewardListRequestFormatter$Deserialize @0x4c390a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | daily_race_id |

读类型：int32, nested, int64

## DailyRaceGetRewardListResponse

`Gallop.MsgPack.Formatters.DailyRaceGetRewardListResponseFormatter$Deserialize @0x4c3a330` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyRaceGetRewardListResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyRaceGetRewardListResponse_CommonResponseFormatter$Deserialize @0x4c3aacc` | 模式：Map | key 数：0

读类型：nested

## DailyRaceGetRewardListTask

`Gallop.DailyRaceGetRewardListTask$Deserialize @0x4c3b6e4` | 模式：? | key 数：0

## DailyRaceIndexRequest

`Gallop.MsgPack.Formatters.DailyRaceIndexRequestFormatter$Deserialize @0x4c3d118` | 模式：? | key 数：0

## DailyRaceIndexResponse

`Gallop.MsgPack.Formatters.DailyRaceIndexResponseFormatter$Deserialize @0x4c3e358` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## DailyRaceIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyRaceIndexResponse_CommonResponseFormatter$Deserialize @0x4c3ebb8` | 模式：? | key 数：0

## DailyRaceIndexTask

`Gallop.DailyRaceIndexTask$Deserialize @0x4c3f814` | 模式：? | key 数：2

## DailyRacePlayingInfo

`Gallop.MsgPack.Formatters.DailyRacePlayingInfoFormatter$Deserialize @0x4c40de8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | state |
| 1 | trained_chara_id |
| 2 | daily_race_record_array |

读类型：int32, nested

## DailyRacePreReplayCheckRequest

`Gallop.MsgPack.Formatters.DailyRacePreReplayCheckRequestFormatter$Deserialize @0x4c429d8` | 模式：Map | key 数：0

读类型：int64, nested, int32

## DailyRacePreReplayCheckResponse

`Gallop.MsgPack.Formatters.DailyRacePreReplayCheckResponseFormatter$Deserialize @0x4c43c18` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyRacePreReplayCheckResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyRacePreReplayCheckResponse_CommonResponseFormatter$Deserialize @0x4c44304` | 模式：Map | key 数：0

读类型：int32

## DailyRacePreReplayCheckTask

`Gallop.DailyRacePreReplayCheckTask$Deserialize @0x4c44e88` | 模式：? | key 数：0

## DailyRaceRaceEntryRequest

`Gallop.MsgPack.Formatters.DailyRaceRaceEntryRequestFormatter$Deserialize @0x4c46a3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | daily_race_id |
| 1 | trained_chara_id |

读类型：int32, nested, int64

## DailyRaceRaceEntryResponse

`Gallop.MsgPack.Formatters.DailyRaceRaceEntryResponseFormatter$Deserialize @0x4c47cf4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyRaceRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyRaceRaceEntryResponse_CommonResponseFormatter$Deserialize @0x4c489bc` | 模式：Map | key 数：0

读类型：nested, int32

## DailyRaceRaceEntryTask

`Gallop.DailyRaceRaceEntryTask$Deserialize @0x4c497b0` | 模式：? | key 数：0

## DailyRaceRaceStartRequest

`Gallop.MsgPack.Formatters.DailyRaceRaceStartRequestFormatter$Deserialize @0x4c4b2c0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | running_style |
| 1 | is_short |

## changeCommentRequest

`Gallop.MsgPack.Formatters.changeCommentRequestFormatter$Deserialize @0x4c5c108` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | comment |

## changeCommentResponse

`Gallop.MsgPack.Formatters.changeCommentResponseFormatter$Deserialize @0x4c5d424` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## changeCommentResponse_CommonResponse

`Gallop.MsgPack.Formatters.changeCommentResponse_CommonResponseFormatter$Deserialize @0x4c5dbb0` | 模式：? | key 数：0

## changeCommentTask

`Gallop.changeCommentTask$Deserialize @0x4c5e798` | 模式：? | key 数：2

## changeLeaderCardRequest

`Gallop.MsgPack.Formatters.changeLeaderCardRequestFormatter$Deserialize @0x4c6032c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | dress_id |

读类型：int32, nested, int64

## changeLeaderCardResponse

`Gallop.MsgPack.Formatters.changeLeaderCardResponseFormatter$Deserialize @0x4c615d4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## changeLeaderCardResponse_CommonResponse

`Gallop.MsgPack.Formatters.changeLeaderCardResponse_CommonResponseFormatter$Deserialize @0x4c61d60` | 模式：Map | key 数：0

读类型：nested

## changeLeaderCardTask

`Gallop.changeLeaderCardTask$Deserialize @0x4c62948` | 模式：? | key 数：0

## changePracticePartnerRequest

`Gallop.MsgPack.Formatters.changePracticePartnerRequestFormatter$Deserialize @0x4c64378` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |

读类型：int32, nested, int64

## ChallengeMatchResetResponse

`Gallop.MsgPack.Formatters.ChallengeMatchResetResponseFormatter$Deserialize @0x4c7a56c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChallengeMatchResetResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChallengeMatchResetResponse_CommonResponseFormatter$Deserialize @0x4c7ac58` | 模式：Map | key 数：0

读类型：int32

## ChallengeMatchResetTask

`Gallop.ChallengeMatchResetTask$Deserialize @0x4c7b884` | 模式：? | key 数：2

## ChallengeMatchResultPoint

`Gallop.MsgPack.Formatters.ChallengeMatchResultPointFormatter$Deserialize @0x4c7bfac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | raw_point_id |
| 1 | num |
| 2 | point |
| 3 | point_bonus |

读类型：int32

## ChallengeMatchResumeRequest

`Gallop.MsgPack.Formatters.ChallengeMatchResumeRequestFormatter$Deserialize @0x4c7f308` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | challenge_match_race_id |

读类型：int32, nested, int64

## ChallengeMatchResumeResponse

`Gallop.MsgPack.Formatters.ChallengeMatchResumeResponseFormatter$Deserialize @0x4c80590` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChallengeMatchResumeResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChallengeMatchResumeResponse_CommonResponseFormatter$Deserialize @0x4c812f8` | 模式：Map | key 数：0

读类型：int32, nested

## ChallengeMatchResumeTask

`Gallop.ChallengeMatchResumeTask$Deserialize @0x4c8217c` | 模式：? | key 数：0

## ChampionsAllRaceExecRequest

`Gallop.MsgPack.Formatters.ChampionsAllRaceExecRequestFormatter$Deserialize @0x4c8b07c` | 模式：? | key 数：0

## ChampionsAllRaceExecResponse

`Gallop.MsgPack.Formatters.ChampionsAllRaceExecResponseFormatter$Deserialize @0x4c8c2bc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## ChampionsAllRaceExecResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsAllRaceExecResponse_CommonResponseFormatter$Deserialize @0x4c8c9a8` | 模式：? | key 数：0

## ChampionsAllRaceExecTask

`Gallop.ChampionsAllRaceExecTask$Deserialize @0x4c8d52c` | 模式：? | key 数：3

## ChampionsCancelRequest

`Gallop.MsgPack.Formatters.ChampionsCancelRequestFormatter$Deserialize @0x4c8f01c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id_array |

读类型：nested, int64, int32

## ChampionsCancelResponse

`Gallop.MsgPack.Formatters.ChampionsCancelResponseFormatter$Deserialize @0x4c90360` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsCancelResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsCancelResponse_CommonResponseFormatter$Deserialize @0x4c90a4c` | 模式：Map | key 数：0

读类型：int32

## PaymentSendLogRequest

`Gallop.MsgPack.Formatters.PaymentSendLogRequestFormatter$Deserialize @0x4c93710` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | log_key |
| 1 | log_message |

读类型：int32, nested, int64

## PaymentSendLogResponse

`Gallop.MsgPack.Formatters.PaymentSendLogResponseFormatter$Deserialize @0x4c94a4c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PaymentSendLogResponse_CommonResponse

`Gallop.MsgPack.Formatters.PaymentSendLogResponse_CommonResponseFormatter$Deserialize @0x4c9503c` | 模式：Map | key 数：0

## PaymentSendLogTask

`Gallop.PaymentSendLogTask$Deserialize @0x4c95b64` | 模式：? | key 数：2

读类型：nested

## PaymentStartParam

`Gallop.MsgPack.Formatters.PaymentStartParamFormatter$Deserialize @0x4c964cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | product_id |
| 1 | price |
| 2 | currency_code |
| 3 | error_message |

读类型：nested

## PaymentStartRequest

`Gallop.MsgPack.Formatters.PaymentStartRequestFormatter$Deserialize @0x4c9853c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | payment |
| 1 | isalertagree |
| 2 | isalertactive |

读类型：nested, int64, int32

## PaymentStartResponse

`Gallop.MsgPack.Formatters.PaymentStartResponseFormatter$Deserialize @0x4c998fc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PaymentStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.PaymentStartResponse_CommonResponseFormatter$Deserialize @0x4c9a09c` | 模式：Map | key 数：0

读类型：int32

## PaymentStartTask

`Gallop.PaymentStartTask$Deserialize @0x4c9ac68` | 模式：? | key 数：0

## PaymentSubscriptionInfo

`Gallop.MsgPack.Formatters.PaymentSubscriptionInfoFormatter$Deserialize @0x4c9b164` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_valid |

## PaymentTotalInfo

`Gallop.MsgPack.Formatters.PaymentTotalInfoFormatter$Deserialize @0x4c9b754` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | paymentTotal |

## PaymentUpdateBirthRequest

`Gallop.MsgPack.Formatters.PaymentUpdateBirthRequestFormatter$Deserialize @0x4c9d2e0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | user_birth |

## PaymentUpdateBirthResponse

`Gallop.MsgPack.Formatters.PaymentUpdateBirthResponseFormatter$Deserialize @0x4c9e568` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## PaymentUpdateBirthResponse_CommonResponse

`Gallop.MsgPack.Formatters.PaymentUpdateBirthResponse_CommonResponseFormatter$Deserialize @0x4c9ed04` | 模式：? | key 数：2

## PaymentUpdateBirthTask

`Gallop.PaymentUpdateBirthTask$Deserialize @0x4c9f91c` | 模式：? | key 数：0

## HeroesGetPastRaceReplayResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesGetPastRaceReplayResponse_CommonResponseFormatter$Deserialize @0x4cad408` | 模式：? | key 数：0

## HeroesGetPastRaceReplayTask

`Gallop.HeroesGetPastRaceReplayTask$Deserialize @0x4cae158` | 模式：? | key 数：0

## HeroesGetPastResultsRequest

`Gallop.MsgPack.Formatters.HeroesGetPastResultsRequestFormatter$Deserialize @0x4cafb8c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## HeroesGetPastResultsResponse

`Gallop.MsgPack.Formatters.HeroesGetPastResultsResponseFormatter$Deserialize @0x4cb0dcc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesGetPastResultsResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesGetPastResultsResponse_CommonResponseFormatter$Deserialize @0x4cb1568` | 模式：Map | key 数：0

读类型：nested

## HeroesGetPastResultsTask

`Gallop.HeroesGetPastResultsTask$Deserialize @0x4cb2180` | 模式：? | key 数：0

## HeroesGetRankingCharaInfoRequest

`Gallop.MsgPack.Formatters.HeroesGetRankingCharaInfoRequestFormatter$Deserialize @0x4cb3e08` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_snapshot_id |
| 1 | target_viewer_id |
| 2 | team_member_id |

读类型：int64, nested, int32

## HeroesGetRankingCharaInfoResponse

`Gallop.MsgPack.Formatters.HeroesGetRankingCharaInfoResponseFormatter$Deserialize @0x4cb514c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesGetRankingCharaInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesGetRankingCharaInfoResponse_CommonResponseFormatter$Deserialize @0x4cb5bac` | 模式：Map | key 数：0

读类型：nested

## HeroesGetRankingCharaInfoTask

`Gallop.HeroesGetRankingCharaInfoTask$Deserialize @0x4cb6968` | 模式：? | key 数：0

## HeroesGetRankingRequest

`Gallop.MsgPack.Formatters.HeroesGetRankingRequestFormatter$Deserialize @0x4cb839c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## HeroesGetRankingResponse

`Gallop.MsgPack.Formatters.HeroesGetRankingResponseFormatter$Deserialize @0x4cb95dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesGetRankingResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesGetRankingResponse_CommonResponseFormatter$Deserialize @0x4cb9ffc` | 模式：Map | key 数：0

读类型：nested

## HeroesGetRankingTask

`Gallop.HeroesGetRankingTask$Deserialize @0x4cbad88` | 模式：? | key 数：0

## HeroesHonorSelectCharaData

`Gallop.MsgPack.Formatters.HeroesHonorSelectCharaDataFormatter$Deserialize @0x4cbff8c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | score |

读类型：int32

## HeroesIndexRequest

`Gallop.MsgPack.Formatters.HeroesIndexRequestFormatter$Deserialize @0x4cc204c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## HeroesIndexResponse

`Gallop.MsgPack.Formatters.HeroesIndexResponseFormatter$Deserialize @0x4cc328c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesIndexResponse_CommonResponseFormatter$Deserialize @0x4cc4ad4` | 模式：Map | key 数：0

读类型：int32, nested

## HeroesIndexTask

`Gallop.HeroesIndexTask$Deserialize @0x4cc5de8` | 模式：? | key 数：2

## CircleUserSetProfileResponse

`Gallop.MsgPack.Formatters.CircleUserSetProfileResponseFormatter$Deserialize @0x4cd9eac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserSetProfileResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserSetProfileResponse_CommonResponseFormatter$Deserialize @0x4cdab3c` | 模式：Map | key 数：0

读类型：nested, int32

## CircleUserSetProfileTask

`Gallop.CircleUserSetProfileTask$Deserialize @0x4cdba74` | 模式：? | key 数：0

## CircleUserUserJoinRequestRequest

`Gallop.MsgPack.Formatters.CircleUserUserJoinRequestRequestFormatter$Deserialize @0x4cdd568` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | circle_id |

## CircleUserUserJoinRequestResponse

`Gallop.MsgPack.Formatters.CircleUserUserJoinRequestResponseFormatter$Deserialize @0x4cde7f0` | 模式：? | key 数：3

| key | 字段名 |
|---|---|
| 0 | data |

## CircleUserUserJoinRequestResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserUserJoinRequestResponse_CommonResponseFormatter$Deserialize @0x4cdef8c` | 模式：? | key 数：0

## CircleUserUserJoinRequestTask

`Gallop.CircleUserUserJoinRequestTask$Deserialize @0x4cdfba4` | 模式：? | key 数：0

## ClearedRaceInfo

`Gallop.MsgPack.Formatters.ClearedRaceInfoFormatter$Deserialize @0x4ce8df0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | ultimate_race_id |
| 1 | cleared_trained_chara_array |

读类型：int32, nested

## ClearedTrainedChara

`Gallop.MsgPack.Formatters.ClearedTrainedCharaFormatter$Deserialize @0x4ce95c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | last_win_time |

读类型：int32, nested

## CoinInfo

`Gallop.MsgPack.Formatters.CoinInfoFormatter$Deserialize @0x4ceca28` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | coin |
| 1 | fcoin |

读类型：int32

## CollectEventMapIndexRequest

`Gallop.MsgPack.Formatters.CollectEventMapIndexRequestFormatter$Deserialize @0x4cf07ec` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CollectEventMapIndexResponse

`Gallop.MsgPack.Formatters.CollectEventMapIndexResponseFormatter$Deserialize @0x4cf1a2c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CollectEventMapIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.CollectEventMapIndexResponse_CommonResponseFormatter$Deserialize @0x4cf228c` | 模式：Map | key 数：0

读类型：int32

## PracticeRaceSavePartnerRequest

`Gallop.MsgPack.Formatters.PracticeRaceSavePartnerRequestFormatter$Deserialize @0x4d08d58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_viewer_id |
| 1 | target_trained_chara_id |

读类型：int64, nested, int32

## PracticeRaceSavePartnerResponse

`Gallop.MsgPack.Formatters.PracticeRaceSavePartnerResponseFormatter$Deserialize @0x4d0a064` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceSavePartnerResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceSavePartnerResponse_CommonResponseFormatter$Deserialize @0x4d0a964` | 模式：Map | key 数：0

读类型：nested

## PracticeRaceSavePartnerTask

`Gallop.PracticeRaceSavePartnerTask$Deserialize @0x4d0b648` | 模式：? | key 数：0

## PracticeRaceSavePresetRequest

`Gallop.MsgPack.Formatters.PracticeRaceSavePresetRequestFormatter$Deserialize @0x4d0d1dc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | preset_info_array |

## PracticeRaceSavePresetResponse

`Gallop.MsgPack.Formatters.PracticeRaceSavePresetResponseFormatter$Deserialize @0x4d0e520` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | data |

## PracticeRaceSavePresetResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceSavePresetResponse_CommonResponseFormatter$Deserialize @0x4d0f038` | 模式：Map | key 数：0

读类型：nested, int32

## PracticeRaceSavePresetTask

`Gallop.PracticeRaceSavePresetTask$Deserialize @0x4d0fe48` | 模式：? | key 数：2

## PracticeRaceSavedRaceInfo

`Gallop.MsgPack.Formatters.PracticeRaceSavedRaceInfoFormatter$Deserialize @0x4d10798` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | practice_race_id |
| 1 | race_instance_id |
| 2 | entry_num |
| 3 | user_entry_num |
| 4 | is_favorite |
| 5 | save_time |

读类型：int32, nested

## PracticeRaceSearchPartnerRequest

`Gallop.MsgPack.Formatters.PracticeRaceSearchPartnerRequestFormatter$Deserialize @0x4d12564` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_first |

读类型：int32, nested, int64

## PracticeRaceSearchPartnerResponse

`Gallop.MsgPack.Formatters.PracticeRaceSearchPartnerResponseFormatter$Deserialize @0x4d137ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceSearchPartnerResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceSearchPartnerResponse_CommonResponseFormatter$Deserialize @0x4d1422c` | 模式：Map | key 数：0

读类型：nested

## PracticeRaceSearchPartnerTask

`Gallop.PracticeRaceSearchPartnerTask$Deserialize @0x4d14fd0` | 模式：? | key 数：0

## PracticeRaceUsedHistoryRequest

`Gallop.MsgPack.Formatters.PracticeRaceUsedHistoryRequestFormatter$Deserialize @0x4d19f00` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_trained_chara_id |

读类型：int32, nested, int64

## PracticeRaceUsedHistoryResponse

`Gallop.MsgPack.Formatters.PracticeRaceUsedHistoryResponseFormatter$Deserialize @0x4d1b188` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## PracticeRaceUsedHistoryResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceUsedHistoryResponse_CommonResponseFormatter$Deserialize @0x4d1b9e8` | 模式：? | key 数：0

## PracticeRaceUsedHistoryTask

`Gallop.PracticeRaceUsedHistoryTask$Deserialize @0x4d1c644` | 模式：? | key 数：0

## PreSingleModeFriendSupportCardReloadRequest

`Gallop.MsgPack.Formatters.PreSingleModeFriendSupportCardReloadRequestFormatter$Deserialize @0x4d1fabc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | exclude_viewer_id_array |

读类型：nested, int64, int32

## FactorExtend

`Gallop.MsgPack.Formatters.FactorExtendFormatter$Deserialize @0x4d2f568` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | position_id |
| 1 | base_factor_id |
| 2 | factor_id |
| 3 | register_time |

读类型：int32, nested

## FactorInfo

`Gallop.MsgPack.Formatters.FactorInfoFormatter$Deserialize @0x4d2fd24` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | factor_id |
| 1 | level |

读类型：int32

## FactorNextLotteryInfo

`Gallop.MsgPack.Formatters.FactorNextLotteryInfoFormatter$Deserialize @0x4d305ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | request_lottery_type |
| 1 | need_tp |
| 2 | need_coin |
| 3 | pass_remain_num |
| 4 | need_item |

读类型：int32

## FactorPremiumPassInfo

`Gallop.MsgPack.Formatters.FactorPremiumPassInfoFormatter$Deserialize @0x4d31214` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | pass_end_time |
| 1 | repurchase_time |
| 2 | notice_status |

读类型：int32

## FactorResearchBoxInfo

`Gallop.MsgPack.Formatters.FactorResearchBoxInfoFormatter$Deserialize @0x4d319ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | box_id |
| 1 | reward_info_array |

读类型：int32, nested

## FactorResearchBoxRewardInfo

`Gallop.MsgPack.Formatters.FactorResearchBoxRewardInfoFormatter$Deserialize @0x4d320d4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | factor_research_box_reward_id |
| 1 | remain_num |

读类型：int32

## CommonDefine

`Gallop.MsgPack.Formatters.CommonDefineFormatter$Deserialize @0x4d59730` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | buma_alternate_app_icons |
| 1 | change_date_hour |
| 2 | trained_chara_default_save_num |
| 3 | max_circle_member_num |
| 4 | max_circle_scout_num |
| 5 | item_request_expire |
| 6 | max_donate_num_total |
| 7 | max_donate_num_for_request |
| 8 | max_donate_count_day |
| 9 | max_trainer_point |
| 10 | trainer_point_recovery_time |
| 11 | trainer_point_recovery_unit_value |
| 12 | trainer_point_recovery_calc_base |
| 13 | max_race_point |
| 14 | race_point_recovery_time |
| 15 | race_point_recovery_unit_value |
| 16 | race_point_recovery_calc_base |
| 17 | single_mode_trainer_point_use_value |
| 18 | single_mode_trained_chara_rental_max_num |
| 19 | new_single_mode_trained_chara_rental_max_num |
| 20 | coefficient_money_required_strength |
| 21 | max_follow_num |
| 22 | max_follower_num |
| 23 | present_history_limit |
| 24 | team_stadium_reload_interval_ms |
| 25 | team_stadium_support_card_bonus_max |
| 26 | daily_race_ticket_max_num |
| 27 | legend_race_ticket_max_num |
| 28 | daily_legend_race_ticket_max_num |
| 29 | need_team_rank_play_daily_race |
| 30 | need_team_rank_play_circle |
| 31 | need_team_rank_play_champions |
| 32 | champions_open_league_rank_max |
| 33 | champions_entry_cost_num |
| 34 | champions_polling_interval |
| 35 | champions_entry_reset_time |
| 36 | champions_stamp_polling_interval |
| 37 | champions_stamp_max_display_num |
| 38 | champions_matching_max_retry_num |
| 39 | serial_code_restrict_release_sec |
| 40 | room_match_force_start_time_sec |
| 41 | room_match_entry_limit_time |
| 42 | room_match_max_saved_race_num |
| 43 | room_match_max_join_watch_num |
| 44 | need_team_rank_play_room_match |
| 45 | need_team_rank_play_practice_race |
| 46 | room_match_min_entry_num |
| 47 | room_match_reload_interval_ms |
| 48 | room_match_change_lock_reload_interval_ms |
| 49 | room_match_preset_num_max |
| 50 | room_match_preset_entry_num_max |
| 51 | practice_recommend_list_reload_interval_ms |
| 52 | max_practice_partner_num |
| 53 | practice_race_entry_chara_num_min |
| 54 | practice_race_entry_same_chara_num_max |
| 55 | practice_race_save_race_num_max |
| 56 | practice_race_sns_share_partner_expire_hour |
| 57 | practice_race_create_partner_id_daily_max_count |
| 58 | circle_chat_post_partner_hold_count |
| 59 | circle_chat_post_partner_daily_max_count |
| 60 | practice_race_used_history_expire_day_count |
| 61 | practice_race_used_history_list_count_max |
| 62 | practice_race_preset_num_max |
| 63 | practice_race_preset_entry_num_max |
| 64 | skill_upgrade_max_level |
| 65 | charm_add_evaluation |
| 66 | featured_stock_add_evaluation |
| 67 | story_event_max_total_bonus |
| 68 | team_building_purchase_limit_num |
| 69 | team_building_coin_pay_cost |
| 70 | team_building_free_continue_num |
| 71 | live_theater_performers_preset_max |
| 72 | single_mode_factor_use_tp_value |
| 73 | update_relation_point_open_date |
| 74 | valentine_love_rank |
| 75 | race_top_open_date |
| 76 | limited_sale_2nd_anniv_open_date |
| 77 | unlock_permanent_claw_crane_date |
| 78 | photo_studio_upd1_open_date |
| 79 | circle_profile_card_open_date |
| 80 | transfer_rotation_open_date |
| 81 | real_fanfare_open_date |
| 82 | single_mode_event_short_cut_update_date |
| 83 | single_mode_event_skip_update_date |
| 84 | single_mode_free_multi_item_use_change |
| 85 | change_single_mode_bgm_open_date |
| 86 | transfer_num_limit_open_date |
| 87 | transfer_num_max |
| 88 | tazuna_tutorial_skip_open_date |
| 89 | scenario_skill_upgrade_open_date |
| 90 | item_exchange_multi_resource_change |
| 91 | training_report_open_date |
| 92 | save_running_style_open_date |
| 93 | idle_single_mode_open_date |
| 94 | is_serialcode_disabled |
| 95 | buma_is_poster_board_disabled |
| 96 | buma_is_poster_hide |
| 97 | payment_subscription_open_date |
| 98 | factor_premium_pass_open_date |

读类型：nested, int32

## LastCheckedTime

`Gallop.MsgPack.Formatters.LastCheckedTimeFormatter$Deserialize @0x4d5fe04` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | type |
| 1 | last_checked_time |

读类型：int64, int32

## LegendRaceData

`Gallop.MsgPack.Formatters.LegendRaceDataFormatter$Deserialize @0x4d624d0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | legend_race_id |
| 1 | is_cleared |
| 2 | is_played |
| 3 | boss_data |

读类型：int32, nested

## LegendRaceGetRewardListRequest

`Gallop.MsgPack.Formatters.LegendRaceGetRewardListRequestFormatter$Deserialize @0x4d64450` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | legend_race_id |

读类型：int32, nested, int64

## LegendRaceGetRewardListResponse

`Gallop.MsgPack.Formatters.LegendRaceGetRewardListResponseFormatter$Deserialize @0x4d656d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## LegendRaceGetRewardListResponse_CommonResponse

`Gallop.MsgPack.Formatters.LegendRaceGetRewardListResponse_CommonResponseFormatter$Deserialize @0x4d65e74` | 模式：Map | key 数：0

读类型：nested

## LegendRaceGetRewardListTask

`Gallop.LegendRaceGetRewardListTask$Deserialize @0x4d66a8c` | 模式：? | key 数：0

## LegendRaceIndexRequest

`Gallop.MsgPack.Formatters.LegendRaceIndexRequestFormatter$Deserialize @0x4d684c0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## LegendRaceIndexResponse

`Gallop.MsgPack.Formatters.LegendRaceIndexResponseFormatter$Deserialize @0x4d69700` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## LegendRaceIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.LegendRaceIndexResponse_CommonResponseFormatter$Deserialize @0x4d6a178` | 模式：Map | key 数：0

读类型：nested, int32

## LegendRaceIndexTask

`Gallop.LegendRaceIndexTask$Deserialize @0x4d6aef4` | 模式：? | key 数：0

## LegendRacePlayingInfo

`Gallop.MsgPack.Formatters.LegendRacePlayingInfoFormatter$Deserialize @0x4d6d170` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | state |
| 1 | group_id |
| 2 | next_group_id |
| 3 | trained_chara_id |
| 4 | legend_race_record_array |

读类型：int32, nested

## LegendRaceRaceEntryRequest

`Gallop.MsgPack.Formatters.LegendRaceRaceEntryRequestFormatter$Deserialize @0x4d6ef78` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | legend_race_id |
| 1 | trained_chara_id |

## LegendRaceRaceEntryResponse

`Gallop.MsgPack.Formatters.LegendRaceRaceEntryResponseFormatter$Deserialize @0x4d70230` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## LegendRaceRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.LegendRaceRaceEntryResponse_CommonResponseFormatter$Deserialize @0x4d70ef8` | 模式：Map | key 数：0

读类型：nested, int32

## LegendRaceRaceEntryTask

`Gallop.LegendRaceRaceEntryTask$Deserialize @0x4d71cec` | 模式：? | key 数：0

## CollectEventMapIndexTask

`Gallop.CollectEventMapIndexTask$Deserialize @0x4d73880` | 模式：? | key 数：0

## CollectEventMapTapRewardRequest

`Gallop.MsgPack.Formatters.CollectEventMapTapRewardRequestFormatter$Deserialize @0x4d76978` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CollectEventMapTapRewardResponse

`Gallop.MsgPack.Formatters.CollectEventMapTapRewardResponseFormatter$Deserialize @0x4d77bb8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CollectEventMapTapRewardResponse_CommonResponse

`Gallop.MsgPack.Formatters.CollectEventMapTapRewardResponse_CommonResponseFormatter$Deserialize @0x4d784b8` | 模式：Map | key 数：0

读类型：nested

## CollectEventMapTapRewardTask

`Gallop.CollectEventMapTapRewardTask$Deserialize @0x4d7919c` | 模式：? | key 数：0

## CollectItemInfo

`Gallop.MsgPack.Formatters.CollectItemInfoFormatter$Deserialize @0x4d7ad94` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | all_gained_collect_item_num |
| 1 | individual_gained_collect_item_info |

## CollectRaidIndexRequest

`Gallop.MsgPack.Formatters.CollectRaidIndexRequestFormatter$Deserialize @0x4d7ceb0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CollectRaidIndexResponse

`Gallop.MsgPack.Formatters.CollectRaidIndexResponseFormatter$Deserialize @0x4d7e0f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CollectRaidIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.CollectRaidIndexResponse_CommonResponseFormatter$Deserialize @0x4d7ef58` | 模式：? | key 数：0

## CollectRaidIndexTask

`Gallop.CollectRaidIndexTask$Deserialize @0x4d7fed4` | 模式：? | key 数：2

读类型：nested

## CollectRaidInfo

`Gallop.MsgPack.Formatters.CollectRaidInfoFormatter$Deserialize @0x4d806a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | collect_raid_id |
| 1 | collect_item_info |
| 2 | add_collect_item_reward_array |

读类型：int32, nested

## CollectRaidLoginInfo

`Gallop.MsgPack.Formatters.CollectRaidLoginInfoFormatter$Deserialize @0x4d812ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | collect_raid_id |
| 1 | first_access_flag |
| 2 | complete_individual_reward_flag |
| 3 | unreceived_individual_reward_flag |
| 4 | add_collect_item_reward_array |
| 5 | episode_id_array |

读类型：int32, nested

## CollectRaidPollingRequest

`Gallop.MsgPack.Formatters.CollectRaidPollingRequestFormatter$Deserialize @0x4d85840` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CollectRaidPollingResponse

`Gallop.MsgPack.Formatters.CollectRaidPollingResponseFormatter$Deserialize @0x4d86a80` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CollectRaidPollingResponse_CommonResponse

`Gallop.MsgPack.Formatters.CollectRaidPollingResponse_CommonResponseFormatter$Deserialize @0x4d87220` | 模式：Map | key 数：0

读类型：int32, int64

## CollectRaidPollingTask

`Gallop.CollectRaidPollingTask$Deserialize @0x4d87df0` | 模式：? | key 数：0

## CollectRaidReceiveIndividualRewardRequest

`Gallop.MsgPack.Formatters.CollectRaidReceiveIndividualRewardRequestFormatter$Deserialize @0x4d89984` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | individual_reward_id_array |

读类型：nested, int64, int32

## CollectRaidReceiveIndividualRewardResponse

`Gallop.MsgPack.Formatters.CollectRaidReceiveIndividualRewardResponseFormatter$Deserialize @0x4d8acc8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CollectRaidReceiveIndividualRewardResponse_CommonResponse

`Gallop.MsgPack.Formatters.CollectRaidReceiveIndividualRewardResponse_CommonResponseFormatter$Deserialize @0x4d8b5c8` | 模式：? | key 数：0

## CollectRaidReceiveIndividualRewardTask

`Gallop.CollectRaidReceiveIndividualRewardTask$Deserialize @0x4d8c2ac` | 模式：? | key 数：1

## LiveTheaterLiveStartRequest

`Gallop.MsgPack.Formatters.LiveTheaterLiveStartRequestFormatter$Deserialize @0x4dbb518` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | live_theater_save_info |
| 1 | live_theater_setting_info |
| 2 | live_theater_vocal_chara_id_array |

## LiveTheaterLiveStartResponse

`Gallop.MsgPack.Formatters.LiveTheaterLiveStartResponseFormatter$Deserialize @0x4dbc9b0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## LiveTheaterLiveStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.LiveTheaterLiveStartResponse_CommonResponseFormatter$Deserialize @0x4dbd14c` | 模式：? | key 数：0

## LiveTheaterLiveStartTask

`Gallop.LiveTheaterLiveStartTask$Deserialize @0x4dbdd64` | 模式：? | key 数：0

## LiveTheaterMemberInfo

`Gallop.MsgPack.Formatters.LiveTheaterMemberInfoFormatter$Deserialize @0x4dbe604` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | mob_id |
| 2 | dress_id |
| 3 | color_id |
| 4 | dress_id2 |
| 5 | color_id2 |

## LiveTheaterPerformersPreset

`Gallop.MsgPack.Formatters.LiveTheaterPerformersPresetFormatter$Deserialize @0x4dc01c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | preset_id |
| 1 | preset_name |
| 2 | member_info_array |

读类型：int32, nested

## LiveTheaterPerformersPresetIndexRequest

`Gallop.MsgPack.Formatters.LiveTheaterPerformersPresetIndexRequestFormatter$Deserialize @0x4dc1e44` | 模式：Map | key 数：0

读类型：int64, nested, int32

## LiveTheaterPerformersPresetIndexResponse

`Gallop.MsgPack.Formatters.LiveTheaterPerformersPresetIndexResponseFormatter$Deserialize @0x4dc3084` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## LiveTheaterPerformersPresetIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.LiveTheaterPerformersPresetIndexResponse_CommonResponseFormatter$Deserialize @0x4dc3820` | 模式：Map | key 数：0

读类型：nested

## LiveTheaterPerformersPresetIndexTask

`Gallop.LiveTheaterPerformersPresetIndexTask$Deserialize @0x4dc4438` | 模式：? | key 数：0

## LiveTheaterPerformersPresetUpdateRequest

`Gallop.MsgPack.Formatters.LiveTheaterPerformersPresetUpdateRequestFormatter$Deserialize @0x4dc5fcc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | preset |

读类型：nested, int64, int32

## LiveTheaterPerformersPresetUpdateResponse

`Gallop.MsgPack.Formatters.LiveTheaterPerformersPresetUpdateResponseFormatter$Deserialize @0x4dc7310` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## LiveTheaterPerformersPresetUpdateResponse_CommonResponse

`Gallop.MsgPack.Formatters.LiveTheaterPerformersPresetUpdateResponse_CommonResponseFormatter$Deserialize @0x4dc7900` | 模式：Map | key 数：0

## LiveTheaterPerformersPresetUpdateTask

`Gallop.LiveTheaterPerformersPresetUpdateTask$Deserialize @0x4dc8428` | 模式：? | key 数：0

## LiveTheaterSaveInfo

`Gallop.MsgPack.Formatters.LiveTheaterSaveInfoFormatter$Deserialize @0x4dc96f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | music_id |
| 1 | member_info_array |
| 2 | is_skip_story |

读类型：int32, nested

## LiveTheaterSettingInfo

`Gallop.MsgPack.Formatters.LiveTheaterSettingInfoFormatter$Deserialize @0x4dcb984` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | sound_live_music |
| 1 | display_lyrics |
| 2 | play_se |
| 3 | portrait_mode |

## StoryEventReceiveMusicResponse

`Gallop.MsgPack.Formatters.StoryEventReceiveMusicResponseFormatter$Deserialize @0x4dcf284` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## StoryEventReceiveMusicResponse_CommonResponse

`Gallop.MsgPack.Formatters.StoryEventReceiveMusicResponse_CommonResponseFormatter$Deserialize @0x4dcfa20` | 模式：Map | key 数：0

读类型：nested

## StoryEventReceiveMusicTask

`Gallop.StoryEventReceiveMusicTask$Deserialize @0x4dd06e0` | 模式：? | key 数：0

## StoryEventRouletteChangeSheetRequest

`Gallop.MsgPack.Formatters.StoryEventRouletteChangeSheetRequestFormatter$Deserialize @0x4dd2114` | 模式：Map | key 数：0

读类型：int64, nested, int32

## StoryEventRouletteChangeSheetResponse

`Gallop.MsgPack.Formatters.StoryEventRouletteChangeSheetResponseFormatter$Deserialize @0x4dd3354` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## StoryEventRouletteChangeSheetResponse_CommonResponse

`Gallop.MsgPack.Formatters.StoryEventRouletteChangeSheetResponse_CommonResponseFormatter$Deserialize @0x4dd3ba4` | 模式：Map | key 数：0

读类型：int32, nested

## StoryEventRouletteChangeSheetTask

`Gallop.StoryEventRouletteChangeSheetTask$Deserialize @0x4dd4808` | 模式：? | key 数：0

## StoryEventRouletteExecRequest

`Gallop.MsgPack.Formatters.StoryEventRouletteExecRequestFormatter$Deserialize @0x4dd63bc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | roulette_coin_num |
| 1 | continuous_setting |

读类型：int32, nested, int64

## StoryEventRouletteExecResponse

`Gallop.MsgPack.Formatters.StoryEventRouletteExecResponseFormatter$Deserialize @0x4dd7674` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## StoryEventRouletteExecResponse_CommonResponse

`Gallop.MsgPack.Formatters.StoryEventRouletteExecResponse_CommonResponseFormatter$Deserialize @0x4dd86e4` | 模式：Map | key 数：0

读类型：nested, int32

## StoryEventRouletteExecTask

`Gallop.StoryEventRouletteExecTask$Deserialize @0x4dd9798` | 模式：? | key 数：0

## StoryEventRouletteRequest

`Gallop.MsgPack.Formatters.StoryEventRouletteRequestFormatter$Deserialize @0x4ddb1cc` | 模式：? | key 数：2

## StoryEventRouletteResponse

`Gallop.MsgPack.Formatters.StoryEventRouletteResponseFormatter$Deserialize @0x4ddc40c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## StoryEventRouletteResponse_CommonResponse

`Gallop.MsgPack.Formatters.StoryEventRouletteResponse_CommonResponseFormatter$Deserialize @0x4ddd13c` | 模式：? | key 数：0

## StoryEventRouletteReward

`Gallop.MsgPack.Formatters.StoryEventRouletteRewardFormatter$Deserialize @0x4dddcd8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | reward_order |
| 1 | item_category |
| 2 | item_id |
| 3 | item_num |

## StoryEventRouletteTask

`Gallop.StoryEventRouletteTask$Deserialize @0x4dde944` | 模式：? | key 数：2

## StoryEventShioriData

`Gallop.MsgPack.Formatters.StoryEventShioriDataFormatter$Deserialize @0x4ddf4d4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | story_event_id |
| 1 | is_usable |
| 2 | is_used |
| 3 | get_support_card_data |

读类型：int32, nested

## StoryEventSingleModeResult

`Gallop.MsgPack.Formatters.StoryEventSingleModeResultFormatter$Deserialize @0x4de0960` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | event_user_info |
| 2 | add_point_info |
| 3 | reward_summary_info |
| 4 | reward_list |
| 5 | point_reward_id_list |
| 6 | get_all_point_reward |
| 7 | training_reward_list |
| 8 | additional_training_reward_list |
| 9 | new_story_id_list |
| 10 | story_data_list |
| 11 | is_boost |

读类型：int32, nested

## StoryEventStoryClearRequest

`Gallop.MsgPack.Formatters.StoryEventStoryClearRequestFormatter$Deserialize @0x4de2c98` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |

读类型：int32, nested, int64

## StoryEventStoryClearResponse

`Gallop.MsgPack.Formatters.StoryEventStoryClearResponseFormatter$Deserialize @0x4de3f20` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## StoryEventStoryClearResponse_CommonResponse

`Gallop.MsgPack.Formatters.StoryEventStoryClearResponse_CommonResponseFormatter$Deserialize @0x4de4c38` | 模式：Map | key 数：0

读类型：nested

## StoryEventStoryClearTask

`Gallop.StoryEventStoryClearTask$Deserialize @0x4de5b8c` | 模式：? | key 数：2

## StoryEventStoryData

`Gallop.MsgPack.Formatters.StoryEventStoryDataFormatter$Deserialize @0x4de613c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | Id |
| 1 | StoryEventId |
| 2 | EpisodeIndexId |
| 3 | StoryConditionType |
| 4 | StoryType1 |
| 5 | StoryId1 |
| 6 | StoryType2 |
| 7 | StoryId2 |
| 8 | StoryType3 |
| 9 | StoryId3 |
| 10 | StoryType4 |
| 11 | StoryId4 |
| 12 | StoryType5 |
| 13 | StoryId5 |
| 14 | NeedPoint |
| 15 | AddRewardCategory1 |
| 16 | AddRewardId1 |
| 17 | AddRewardNum1 |
| 18 | AddRewardCategory2 |
| 19 | AddRewardId2 |
| 20 | AddRewardNum2 |
| 21 | StartDate |

读类型：int32

## RpInfo

`Gallop.MsgPack.Formatters.RpInfoFormatter$Deserialize @0x4e2e080` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | current_rp |
| 1 | max_rp |
| 2 | max_recovery_time |

## TeamBuildingRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingRaceStartResponse_CommonResponseFormatter$Deserialize @0x4e3ed24` | 模式：? | key 数：0

## TeamBuildingRaceStartTask

`Gallop.TeamBuildingRaceStartTask$Deserialize @0x4e3fa28` | 模式：? | key 数：0

## TeamBuildingRecoveryTicketRequest

`Gallop.MsgPack.Formatters.TeamBuildingRecoveryTicketRequestFormatter$Deserialize @0x4e415dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | count |
| 1 | client_own_num |

读类型：int32, nested, int64

## TeamBuildingRecoveryTicketResponse

`Gallop.MsgPack.Formatters.TeamBuildingRecoveryTicketResponseFormatter$Deserialize @0x4e42894` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingRecoveryTicketResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingRecoveryTicketResponse_CommonResponseFormatter$Deserialize @0x4e43254` | 模式：Map | key 数：0

读类型：nested, int32

## TeamBuildingRecoveryTicketTask

`Gallop.TeamBuildingRecoveryTicketTask$Deserialize @0x4e43f88` | 模式：? | key 数：0

## TeamBuildingResumeRequest

`Gallop.MsgPack.Formatters.TeamBuildingResumeRequestFormatter$Deserialize @0x4e459bc` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TeamBuildingResumeResponse

`Gallop.MsgPack.Formatters.TeamBuildingResumeResponseFormatter$Deserialize @0x4e46bfc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingResumeResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingResumeResponse_CommonResponseFormatter$Deserialize @0x4e477b4` | 模式：Map | key 数：0

读类型：nested, int32

## TeamBuildingResumeTask

`Gallop.TeamBuildingResumeTask$Deserialize @0x4e485e4` | 模式：? | key 数：2

## TeamBuildingRunningStyleInfo

`Gallop.MsgPack.Formatters.TeamBuildingRunningStyleInfoFormatter$Deserialize @0x4e48b94` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | member_id |
| 1 | running_style |

读类型：int32

## TeamBuildingSaveCollectionRequest

`Gallop.MsgPack.Formatters.TeamBuildingSaveCollectionRequestFormatter$Deserialize @0x4e4b2c8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | check_chara_flag |
| 1 | check_skill_flag |

## TeamBuildingSaveCollectionResponse

`Gallop.MsgPack.Formatters.TeamBuildingSaveCollectionResponseFormatter$Deserialize @0x4e4c580` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | data |

## TeamBuildingSaveCollectionResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingSaveCollectionResponse_CommonResponseFormatter$Deserialize @0x4e4cb70` | 模式：? | key 数：0

## TeamBuildingSaveCollectionTask

`Gallop.TeamBuildingSaveCollectionTask$Deserialize @0x4e4d698` | 模式：? | key 数：1

## TeamBuildingScoutPointInfo

`Gallop.MsgPack.Formatters.TeamBuildingScoutPointInfoFormatter$Deserialize @0x4e52528` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |
| 1 | basic_num |
| 2 | total_num |
| 3 | straight_win_count |

读类型：int32

## TeamBuildingScoutRankUser

`Gallop.MsgPack.Formatters.TeamBuildingScoutRankUserFormatter$Deserialize @0x4e52ff0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | name |
| 2 | rank |
| 3 | count |
| 4 | trained_chara |

读类型：int64, nested, int32

## TeamBuildingScoutRequest

`Gallop.MsgPack.Formatters.TeamBuildingScoutRequestFormatter$Deserialize @0x4e567d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | own_team_member_id |
| 1 | opponent_team_member_id |
| 2 | running_style |

读类型：int32, nested, int64

## LiveNotUpParameterInfo

`Gallop.MsgPack.Formatters.LiveNotUpParameterInfoFormatter$Deserialize @0x4e579bc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | performance_type_array |

读类型：nested

## LiveTheaterIndexRequest

`Gallop.MsgPack.Formatters.LiveTheaterIndexRequestFormatter$Deserialize @0x4e62654` | 模式：Map | key 数：0

读类型：int64, nested, int32

## LiveTheaterIndexResponse

`Gallop.MsgPack.Formatters.LiveTheaterIndexResponseFormatter$Deserialize @0x4e63894` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## LiveTheaterIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.LiveTheaterIndexResponse_CommonResponseFormatter$Deserialize @0x4e640f4` | 模式：Map | key 数：0

读类型：int64, nested

## LiveTheaterIndexTask

`Gallop.LiveTheaterIndexTask$Deserialize @0x4e64d4c` | 模式：? | key 数：0

## TutorialTeamEditRequest

`Gallop.MsgPack.Formatters.TutorialTeamEditRequestFormatter$Deserialize @0x4e98da4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_data_array |
| 1 | team_evaluation_point |

读类型：nested, int64, int32

## TutorialTeamEditResponse

`Gallop.MsgPack.Formatters.TutorialTeamEditResponseFormatter$Deserialize @0x4e9a134` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TutorialTeamEditResponse_CommonResponse

`Gallop.MsgPack.Formatters.TutorialTeamEditResponse_CommonResponseFormatter$Deserialize @0x4e9aa54` | 模式：Map | key 数：0

读类型：nested, int32

## TutorialTeamEditTask

`Gallop.TutorialTeamEditTask$Deserialize @0x4e9b6fc` | 模式：? | key 数：1

## CardSkillUpgradeResponse

`Gallop.MsgPack.Formatters.CardSkillUpgradeResponseFormatter$Deserialize @0x4eb2044` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CardSkillUpgradeResponse_CommonResponse

`Gallop.MsgPack.Formatters.CardSkillUpgradeResponse_CommonResponseFormatter$Deserialize @0x4eb2944` | 模式：Map | key 数：0

读类型：nested

## CardSkillUpgradeTask

`Gallop.CardSkillUpgradeTask$Deserialize @0x4eb36d0` | 模式：? | key 数：0

## CardTalentStrengthenRequest

`Gallop.MsgPack.Formatters.CardTalentStrengthenRequestFormatter$Deserialize @0x4eb5358` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | talent_level |
| 2 | new_talent_level |

读类型：int32, nested, int64

## CardTalentStrengthenResponse

`Gallop.MsgPack.Formatters.CardTalentStrengthenResponseFormatter$Deserialize @0x4eb66a0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CardTalentStrengthenResponse_CommonResponse

`Gallop.MsgPack.Formatters.CardTalentStrengthenResponse_CommonResponseFormatter$Deserialize @0x4eb6fa0` | 模式：Map | key 数：0

读类型：nested

## CardTalentStrengthenTask

`Gallop.CardTalentStrengthenTask$Deserialize @0x4eb7c84` | 模式：? | key 数：0

## CardUnlockRequest

`Gallop.MsgPack.Formatters.CardUnlockRequestFormatter$Deserialize @0x4eb9778` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |

读类型：int32, nested, int64

## CardUnlockResponse

`Gallop.MsgPack.Formatters.CardUnlockResponseFormatter$Deserialize @0x4ebaa00` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CardUnlockResponse_CommonResponse

`Gallop.MsgPack.Formatters.CardUnlockResponse_CommonResponseFormatter$Deserialize @0x4ebb300` | 模式：? | key 数：0

## CardUnlockTask

`Gallop.CardUnlockTask$Deserialize @0x4ebbfe4` | 模式：? | key 数：2

## ChallengeMatchIndexRequest

`Gallop.MsgPack.Formatters.ChallengeMatchIndexRequestFormatter$Deserialize @0x4ec2770` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ChallengeMatchIndexResponse

`Gallop.MsgPack.Formatters.ChallengeMatchIndexResponseFormatter$Deserialize @0x4ec39b0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChallengeMatchIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChallengeMatchIndexResponse_CommonResponseFormatter$Deserialize @0x4ec4b98` | 模式：Map | key 数：0

读类型：int32, nested

## ChallengeMatchIndexTask

`Gallop.ChallengeMatchIndexTask$Deserialize @0x4ec5b9c` | 模式：? | key 数：2

## ChallengeMatchLoadInfo

`Gallop.MsgPack.Formatters.ChallengeMatchLoadInfoFormatter$Deserialize @0x4ec62c4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | challenge_match_id |
| 1 | match_point |
| 2 | resume_state |
| 3 | resume_trained_chara_id |

读类型：int32

## ChallengeMatchRaceData

`Gallop.MsgPack.Formatters.ChallengeMatchRaceDataFormatter$Deserialize @0x4ec8758` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | challenge_match_race_id |
| 1 | is_cleared |
| 2 | boss_data |
| 3 | race_reward_limit_array |

读类型：int32, nested

## ChallengeMatchRaceEndRequest

`Gallop.MsgPack.Formatters.ChallengeMatchRaceEndRequestFormatter$Deserialize @0x4eca434` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | challenge_match_race_id |

读类型：int32, nested, int64

## SuccessionChara

`Gallop.MsgPack.Formatters.SuccessionCharaFormatter$Deserialize @0x4eed810` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | position_id |
| 1 | card_id |
| 2 | rank |
| 3 | rarity |
| 4 | talent_level |
| 5 | factor_info_array |
| 6 | win_saddle_id_array |
| 7 | scenario_data_array |
| 8 | owner_viewer_id |
| 9 | user_info_summary |
| 10 | factor_id_array |

读类型：int32, nested, int64

## SuccessionEffectedFactor

`Gallop.MsgPack.Formatters.SuccessionEffectedFactorFormatter$Deserialize @0x4eee450` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | position |
| 1 | factor_info_array |

读类型：int32, nested

## SuccessionHistory

`Gallop.MsgPack.Formatters.SuccessionHistoryFormatter$Deserialize @0x4eef120` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |
| 1 | viewer_id |
| 2 | trained_chara_id |
| 3 | history_type |
| 4 | succession_card_id |
| 5 | date |
| 6 | user_name |
| 7 | circle_name |

读类型：int64, int32, nested

## SupportCardChangeLockRequest

`Gallop.MsgPack.Formatters.SupportCardChangeLockRequestFormatter$Deserialize @0x4ef3004` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |
| 1 | lock_flag |

读类型：int32, nested, int64

## HeroesFinalGetUmaineResponse

`Gallop.MsgPack.Formatters.HeroesFinalGetUmaineResponseFormatter$Deserialize @0x4ef42b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesFinalGetUmaineResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesFinalGetUmaineResponse_CommonResponseFormatter$Deserialize @0x4ef4dac` | 模式：Map | key 数：0

读类型：nested, int32

## HeroesFinalGetUmaineTask

`Gallop.HeroesFinalGetUmaineTask$Deserialize @0x4ef5c4c` | 模式：? | key 数：2

## HeroesFinalIndexCharaInfo

`Gallop.MsgPack.Formatters.HeroesFinalIndexCharaInfoFormatter$Deserialize @0x4ef6724` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | card_id |
| 2 | rarity |
| 3 | rank |
| 4 | nickname_id |
| 5 | team_name |
| 6 | group_id |
| 7 | race_num |

读类型：int64, int32, nested

## HeroesFinalIndexInfo

`Gallop.MsgPack.Formatters.HeroesFinalIndexInfoFormatter$Deserialize @0x4ef76f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | stage1_rank |
| 1 | race_group_id |
| 2 | race_num |
| 3 | next_play_info |
| 4 | honor_data |
| 5 | team_edit_change_flag |
| 6 | index_chara_array |
| 7 | received_reward_group_array |

读类型：int32, nested

## HeroesFinalLoadIndexInfo

`Gallop.MsgPack.Formatters.HeroesFinalLoadIndexInfoFormatter$Deserialize @0x4ef85b0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | first_access_final_stage1_ranking_flag |
| 1 | next_play_info |
| 2 | received_reward_group_array |
| 3 | race_group_id |
| 4 | race_num |
| 5 | team_edit_change_flag |

读类型：int32, nested

## HeroesFinalNextPlayInfo

`Gallop.MsgPack.Formatters.HeroesFinalNextPlayInfoFormatter$Deserialize @0x4ef8e7c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | group_id |
| 1 | race_num |

读类型：int32, nested

## HeroesFinalRaceHorseInfo

`Gallop.MsgPack.Formatters.HeroesFinalRaceHorseInfoFormatter$Deserialize @0x4ef95cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_horse_data |
| 1 | stage1_rank |

读类型：int32, nested

## HeroesFinalRaceInfo

`Gallop.MsgPack.Formatters.HeroesFinalRaceInfoFormatter$Deserialize @0x4efa3dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |
| 1 | set_info |
| 2 | race_horse_info_array |
| 3 | team_info_array |
| 4 | umaine_array |
| 5 | is_played |
| 6 | chara_result_array |

读类型：int32, nested

## HeroesFinalRaceResultInfo

`Gallop.MsgPack.Formatters.HeroesFinalRaceResultInfoFormatter$Deserialize @0x4f02bd4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_info |
| 1 | race_scenario |
| 2 | random_seed |

读类型：nested, int32

## HeroesFinalSetUmaineRequest

`Gallop.MsgPack.Formatters.HeroesFinalSetUmaineRequestFormatter$Deserialize @0x4f04af8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | group_id |
| 1 | race_num |
| 2 | setting_array |

读类型：int32, nested, int64

## HeroesFinalSetUmaineResponse

`Gallop.MsgPack.Formatters.HeroesFinalSetUmaineResponseFormatter$Deserialize @0x4f05ecc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesFinalSetUmaineResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesFinalSetUmaineResponse_CommonResponseFormatter$Deserialize @0x4f067cc` | 模式：Map | key 数：0

读类型：nested

## HeroesFinalSetUmaineTask

`Gallop.HeroesFinalSetUmaineTask$Deserialize @0x4f074b0` | 模式：? | key 数：2

## HeroesFinalUmaineSetting

`Gallop.MsgPack.Formatters.HeroesFinalUmaineSettingFormatter$Deserialize @0x4f07a58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | frame_num |
| 1 | enable |

读类型：int32

## HeroesGetPastRaceReplayRequest

`Gallop.MsgPack.Formatters.HeroesGetPastRaceReplayRequestFormatter$Deserialize @0x4f09588` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | heroes_id |

读类型：int32, nested, int64

## HeroesGetPastRaceReplayResponse

`Gallop.MsgPack.Formatters.HeroesGetPastRaceReplayResponseFormatter$Deserialize @0x4f0a810` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TrainedCharaChangeLockMultiResponse

`Gallop.MsgPack.Formatters.TrainedCharaChangeLockMultiResponseFormatter$Deserialize @0x4f0b118` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## TrainedCharaChangeLockMultiResponse_CommonResponse

`Gallop.MsgPack.Formatters.TrainedCharaChangeLockMultiResponse_CommonResponseFormatter$Deserialize @0x4f0b708` | 模式：? | key 数：2

## TrainedCharaChangeLockMultiTask

`Gallop.TrainedCharaChangeLockMultiTask$Deserialize @0x4f0c2d8` | 模式：? | key 数：0

## TrainedCharaChangeMemoRequest

`Gallop.MsgPack.Formatters.TrainedCharaChangeMemoRequestFormatter$Deserialize @0x4f0df04` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | memo |

## TrainedCharaChangeMemoResponse

`Gallop.MsgPack.Formatters.TrainedCharaChangeMemoResponseFormatter$Deserialize @0x4f0f240` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TrainedCharaChangeMemoResponse_CommonResponse

`Gallop.MsgPack.Formatters.TrainedCharaChangeMemoResponse_CommonResponseFormatter$Deserialize @0x4f0f830` | 模式：Map | key 数：0

## TrainedCharaChangeMemoTask

`Gallop.TrainedCharaChangeMemoTask$Deserialize @0x4f10358` | 模式：? | key 数：0

## TrainedCharaChangeNicknameRequest

`Gallop.MsgPack.Formatters.TrainedCharaChangeNicknameRequestFormatter$Deserialize @0x4f11f0c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | nickname_id |

读类型：int32, nested, int64

## TrainedCharaChangeNicknameResponse

`Gallop.MsgPack.Formatters.TrainedCharaChangeNicknameResponseFormatter$Deserialize @0x4f131c4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TrainedCharaChangeNicknameResponse_CommonResponse

`Gallop.MsgPack.Formatters.TrainedCharaChangeNicknameResponse_CommonResponseFormatter$Deserialize @0x4f13960` | 模式：Map | key 数：0

读类型：nested

## TrainedCharaChangeNicknameTask

`Gallop.TrainedCharaChangeNicknameTask$Deserialize @0x4f14578` | 模式：? | key 数：2

## TrainedCharaFavorite

`Gallop.MsgPack.Formatters.TrainedCharaFavoriteFormatter$Deserialize @0x4f14ee8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | icon_type |
| 2 | memo |

读类型：int32, nested

## TrainedChara

`Gallop.MsgPack.Formatters.TrainedCharaFormatter$Deserialize @0x4f17d50` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | trained_chara_id |
| 2 | owner_viewer_id |
| 3 | owner_trained_chara_id |
| 4 | use_type |
| 5 | card_id |
| 6 | name |
| 7 | stamina |
| 8 | speed |
| 9 | power |
| 10 | guts |
| 11 | wiz |
| 12 | fans |
| 13 | rank_score |
| 14 | rank |
| 15 | proper_distance_short |
| 16 | proper_distance_mile |
| 17 | proper_distance_middle |
| 18 | proper_distance_long |
| 19 | proper_running_style_nige |
| 20 | proper_running_style_senko |
| 21 | proper_running_style_sashi |
| 22 | proper_running_style_oikomi |
| 23 | proper_ground_turf |
| 24 | proper_ground_dirt |
| 25 | succession_num |
| 26 | is_locked |
| 27 | rarity |
| 28 | talent_level |
| 29 | chara_grade |
| 30 | running_style |
| 31 | nickname_id |
| 32 | wins |
| 33 | skill_array |
| 34 | support_card_list |
| 35 | is_saved |
| 36 | race_result_list |
| 37 | win_saddle_id_array |
| 38 | nickname_id_array |
| 39 | factor_info_array |
| 40 | factor_extend_array |
| 41 | succession_chara_array |
| 42 | scenario_data_array |
| 43 | scenario_id |
| 44 | create_time |

读类型：int64, int32, nested

## TrainedCharaGetSuccessionHistoryArrayRequest

`Gallop.MsgPack.Formatters.TrainedCharaGetSuccessionHistoryArrayRequestFormatter$Deserialize @0x4f1ab50` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_viewer_id |
| 1 | target_trained_chara_id |

读类型：int64, nested

## TrainedCharaGetSuccessionHistoryArrayResponse

`Gallop.MsgPack.Formatters.TrainedCharaGetSuccessionHistoryArrayResponseFormatter$Deserialize @0x4f1be5c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## TrainedCharaGetSuccessionHistoryArrayResponse_CommonResponse

`Gallop.MsgPack.Formatters.TrainedCharaGetSuccessionHistoryArrayResponse_CommonResponseFormatter$Deserialize @0x4f1c5f8` | 模式：? | key 数：0

## TrainedCharaGetSuccessionHistoryArrayTask

`Gallop.TrainedCharaGetSuccessionHistoryArrayTask$Deserialize @0x4f1d210` | 模式：? | key 数：0

## UpdateForceDisplayStatusRequest

`Gallop.MsgPack.Formatters.UpdateForceDisplayStatusRequestFormatter$Deserialize @0x4f2cc38` | 模式：? | key 数：6

| key | 字段名 |
|---|---|
| 0 | event_id |

## UpdateForceDisplayStatusResponse

`Gallop.MsgPack.Formatters.UpdateForceDisplayStatusResponseFormatter$Deserialize @0x4f2dec0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## UpdateForceDisplayStatusResponse_CommonResponse

`Gallop.MsgPack.Formatters.UpdateForceDisplayStatusResponse_CommonResponseFormatter$Deserialize @0x4f2e4b0` | 模式：? | key 数：0

## UpdateForceDisplayStatusTask

`Gallop.UpdateForceDisplayStatusTask$Deserialize @0x4f2efd8` | 模式：? | key 数：0

## UraEvaluationInfo

`Gallop.MsgPack.Formatters.UraEvaluationInfoFormatter$Deserialize @0x4f2f648` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_id |
| 1 | chara_id |
| 2 | member_state |

读类型：int32

## UseItemData

`Gallop.MsgPack.Formatters.UseItemDataFormatter$Deserialize @0x4f2fd30` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |
| 1 | item_num |

读类型：int32

## UserCampaignInfo

`Gallop.MsgPack.Formatters.UserCampaignInfoFormatter$Deserialize @0x4f30470` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | campaign_id |
| 1 | end_time |

读类型：int32, nested

## UserCardDress

`Gallop.MsgPack.Formatters.UserCardDressFormatter$Deserialize @0x4f30ba0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | cloth_id |

读类型：int32

## UserCard

`Gallop.MsgPack.Formatters.UserCardFormatter$Deserialize @0x4f315c0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | rarity |
| 2 | talent_level |
| 3 | skill_data_array |
| 4 | create_time |

读类型：int32, nested

## UserChangeCardDressRequest

`Gallop.MsgPack.Formatters.UserChangeCardDressRequestFormatter$Deserialize @0x4f33444` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | dress_id |

读类型：int32, nested, int64

## UserChangeCardDressResponse

`Gallop.MsgPack.Formatters.UserChangeCardDressResponseFormatter$Deserialize @0x4f346fc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UserChangeCardDressResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserChangeCardDressResponse_CommonResponseFormatter$Deserialize @0x4f34cec` | 模式：Map | key 数：0

## UserChangeCardDressTask

`Gallop.UserChangeCardDressTask$Deserialize @0x4f35814` | 模式：? | key 数：0

## UserChangeFavoriteCharacterRequest

`Gallop.MsgPack.Formatters.UserChangeFavoriteCharacterRequestFormatter$Deserialize @0x4f373a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | set_position_info |

读类型：nested, int64, int32

## UserChangeFavoriteCharacterResponse

`Gallop.MsgPack.Formatters.UserChangeFavoriteCharacterResponseFormatter$Deserialize @0x4f386ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UserChangeFavoriteCharacterResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserChangeFavoriteCharacterResponse_CommonResponseFormatter$Deserialize @0x4f38e88` | 模式：Map | key 数：0

读类型：nested

## UserChangeFavoriteCharacterTask

`Gallop.UserChangeFavoriteCharacterTask$Deserialize @0x4f39aa0` | 模式：? | key 数：0

## UserChangeSexRequest

`Gallop.MsgPack.Formatters.UserChangeSexRequestFormatter$Deserialize @0x4f3b4f0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | sex |

## GachaRewardHistory

`Gallop.MsgPack.Formatters.GachaRewardHistoryFormatter$Deserialize @0x4f3f7dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | exec_history_id |
| 1 | disp_order |
| 2 | card_type |
| 3 | card_id |
| 4 | piece_id |
| 5 | common_item_category |
| 6 | common_item_id |
| 7 | convert_piece_num |
| 8 | convert_common_item_num |
| 9 | additional_piece_num |

读类型：int32

## GachaSelectPickUpRequest

`Gallop.MsgPack.Formatters.GachaSelectPickUpRequestFormatter$Deserialize @0x4f4208c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | select_pickup_info |

读类型：nested, int64, int32

## GachaSelectPickUpResponse

`Gallop.MsgPack.Formatters.GachaSelectPickUpResponseFormatter$Deserialize @0x4f433d0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## GachaSelectPickUpResponse_CommonResponse

`Gallop.MsgPack.Formatters.GachaSelectPickUpResponse_CommonResponseFormatter$Deserialize @0x4f43b6c` | 模式：Map | key 数：0

读类型：nested

## GachaSelectPickUpTask

`Gallop.GachaSelectPickUpTask$Deserialize @0x4f44784` | 模式：? | key 数：2

## GachaSelectPickupInfo

`Gallop.MsgPack.Formatters.GachaSelectPickupInfoFormatter$Deserialize @0x4f450e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gacha_id |
| 1 | selected_info_array |

读类型：int32, nested

## GachaSelectPickupSelectedInfo

`Gallop.MsgPack.Formatters.GachaSelectPickupSelectedInfoFormatter$Deserialize @0x4f4580c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_card_id |
| 1 | selected_card_id |

读类型：int32

## GachaSelectPrizeRequest

`Gallop.MsgPack.Formatters.GachaSelectPrizeRequestFormatter$Deserialize @0x4f47574` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gacha_id |
| 1 | card_type |
| 2 | card_id |

读类型：int32, nested, int64

## GachaSelectPrizeResponse

`Gallop.MsgPack.Formatters.GachaSelectPrizeResponseFormatter$Deserialize @0x4f488bc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## GachaSelectPrizeResponse_CommonResponse

`Gallop.MsgPack.Formatters.GachaSelectPrizeResponse_CommonResponseFormatter$Deserialize @0x4f48eac` | 模式：Map | key 数：0

## GachaSelectPrizeTask

`Gallop.GachaSelectPrizeTask$Deserialize @0x4f499d4` | 模式：? | key 数：2

## GachaSelectStepupInfo

`Gallop.MsgPack.Formatters.GachaSelectStepupInfoFormatter$Deserialize @0x4f4a334` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | stepup_id |
| 1 | selected_info_array |

读类型：int32, nested

## GachaSelectStepupRequest

`Gallop.MsgPack.Formatters.GachaSelectStepupRequestFormatter$Deserialize @0x4f4c040` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | select_stepup_info |

## GachaSelectStepupResponse

`Gallop.MsgPack.Formatters.GachaSelectStepupResponseFormatter$Deserialize @0x4f4d384` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## GachaSelectStepupResponse_CommonResponse

`Gallop.MsgPack.Formatters.GachaSelectStepupResponse_CommonResponseFormatter$Deserialize @0x4f4db20` | 模式：? | key 数：2

## GachaSelectStepupSelectedInfo

`Gallop.MsgPack.Formatters.GachaSelectStepupSelectedInfoFormatter$Deserialize @0x4f4e1fc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_card_id |
| 1 | selected_card_id |

## GachaSelectStepupTask

`Gallop.GachaSelectStepupTask$Deserialize @0x4f4edc8` | 模式：? | key 数：10

## GainSkillInfo

`Gallop.MsgPack.Formatters.GainSkillInfoFormatter$Deserialize @0x4f536a0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | skill_id |
| 1 | level |

读类型：int32

## MainStoryFirstClearResponse

`Gallop.MsgPack.Formatters.MainStoryFirstClearResponseFormatter$Deserialize @0x4f56fb0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## MainStoryFirstClearResponse_CommonResponse

`Gallop.MsgPack.Formatters.MainStoryFirstClearResponse_CommonResponseFormatter$Deserialize @0x4f57c28` | 模式：Map | key 数：0

读类型：nested, int32

## MainStoryFirstClearTask

`Gallop.MainStoryFirstClearTask$Deserialize @0x4f58ba8` | 模式：? | key 数：0

## MainStoryRaceEntryChara

`Gallop.MsgPack.Formatters.MainStoryRaceEntryCharaFormatter$Deserialize @0x4f59fc0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | frame_order |
| 1 | chara_id |
| 2 | mob_id |
| 3 | dress_id |
| 4 | rank |
| 5 | chara_color_type |
| 6 | is_player |

读类型：int32

## MainStoryRaceGetEntryListRequest

`Gallop.MsgPack.Formatters.MainStoryRaceGetEntryListRequestFormatter$Deserialize @0x4f5bcf8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |

## MainStoryRaceGetEntryListResponse

`Gallop.MsgPack.Formatters.MainStoryRaceGetEntryListResponseFormatter$Deserialize @0x4f5cf80` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## MainStoryRaceGetEntryListResponse_CommonResponse

`Gallop.MsgPack.Formatters.MainStoryRaceGetEntryListResponse_CommonResponseFormatter$Deserialize @0x4f5d71c` | 模式：? | key 数：0

## MainStoryRaceGetEntryListTask

`Gallop.MainStoryRaceGetEntryListTask$Deserialize @0x4f5e334` | 模式：? | key 数：2

## MainStoryRaceGetRaceTableRequest

`Gallop.MsgPack.Formatters.MainStoryRaceGetRaceTableRequestFormatter$Deserialize @0x4f5fee8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |
| 1 | trained_chara_id |

读类型：int32, nested, int64

## MainStoryRaceGetRaceTableResponse

`Gallop.MsgPack.Formatters.MainStoryRaceGetRaceTableResponseFormatter$Deserialize @0x4f611a0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## MainStoryRaceGetRaceTableResponse_CommonResponse

`Gallop.MsgPack.Formatters.MainStoryRaceGetRaceTableResponse_CommonResponseFormatter$Deserialize @0x4f6193c` | 模式：Map | key 数：0

读类型：nested

## MainStoryRaceGetRaceTableTask

`Gallop.MainStoryRaceGetRaceTableTask$Deserialize @0x4f62554` | 模式：? | key 数：0

## MainStoryRaceRaceEndRequest

`Gallop.MsgPack.Formatters.MainStoryRaceRaceEndRequestFormatter$Deserialize @0x4f64048` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |

读类型：int32, nested, int64

## MainStoryRaceRaceEndResponse

`Gallop.MsgPack.Formatters.MainStoryRaceRaceEndResponseFormatter$Deserialize @0x4f652d0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## MainStoryRaceRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.MainStoryRaceRaceEndResponse_CommonResponseFormatter$Deserialize @0x4f65d30` | 模式：Map | key 数：0

读类型：nested

## MainStoryRaceRaceEndTask

`Gallop.MainStoryRaceRaceEndTask$Deserialize @0x4f66aec` | 模式：? | key 数：0

## MainStoryRaceRaceStartRequest

`Gallop.MsgPack.Formatters.MainStoryRaceRaceStartRequestFormatter$Deserialize @0x4f68728` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |
| 1 | trained_chara_id |
| 2 | running_style |

读类型：int32, nested, int64

## MainStoryRaceRaceStartResponse

`Gallop.MsgPack.Formatters.MainStoryRaceRaceStartResponseFormatter$Deserialize @0x4f69a70` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## MainStoryRaceRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.MainStoryRaceRaceStartResponse_CommonResponseFormatter$Deserialize @0x4f6a390` | 模式：Map | key 数：0

读类型：nested, int32

## MainStoryRaceRaceStartTask

`Gallop.MainStoryRaceRaceStartTask$Deserialize @0x4f6b038` | 模式：? | key 数：0

## ChampionsRoundEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsRoundEndResponse_CommonResponseFormatter$Deserialize @0x4f72e48` | 模式：Map | key 数：0

读类型：nested, int32

## ChampionsRoundEndTask

`Gallop.ChampionsRoundEndTask$Deserialize @0x4f73c24` | 模式：? | key 数：0

## ChampionsSelectLeagueRequest

`Gallop.MsgPack.Formatters.ChampionsSelectLeagueRequestFormatter$Deserialize @0x4f78a94` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | league_type |

读类型：int32, nested, int64

## ChampionsSelectLeagueResponse

`Gallop.MsgPack.Formatters.ChampionsSelectLeagueResponseFormatter$Deserialize @0x4f79d1c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsSelectLeagueResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsSelectLeagueResponse_CommonResponseFormatter$Deserialize @0x4f7a794` | 模式：Map | key 数：0

读类型：int32, nested

## ChampionsSelectLeagueTask

`Gallop.ChampionsSelectLeagueTask$Deserialize @0x4f7b50c` | 模式：? | key 数：0

## ChampionsSetEntryCharaRequest

`Gallop.MsgPack.Formatters.ChampionsSetEntryCharaRequestFormatter$Deserialize @0x4f7d0a0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | entry_chara_array |

读类型：nested, int64, int32

## ChampionsSetEntryCharaResponse

`Gallop.MsgPack.Formatters.ChampionsSetEntryCharaResponseFormatter$Deserialize @0x4f7e3e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsSetEntryCharaResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsSetEntryCharaResponse_CommonResponseFormatter$Deserialize @0x4f7ead0` | 模式：Map | key 数：0

读类型：int32

## ChampionsSetEntryCharaTask

`Gallop.ChampionsSetEntryCharaTask$Deserialize @0x4f7f654` | 模式：? | key 数：2

## ChampionsStampInfo

`Gallop.MsgPack.Formatters.ChampionsStampInfoFormatter$Deserialize @0x4f7fcc4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | stamp_id |
| 2 | send_time |

读类型：int64, int32

## ChampionsStampPollRequest

`Gallop.MsgPack.Formatters.ChampionsStampPollRequestFormatter$Deserialize @0x4f819b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |
| 1 | term_id |

读类型：int32, nested, int64

## ChampionsStampPollResponse

`Gallop.MsgPack.Formatters.ChampionsStampPollResponseFormatter$Deserialize @0x4f82c6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsStampPollResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsStampPollResponse_CommonResponseFormatter$Deserialize @0x4f83408` | 模式：Map | key 数：0

读类型：nested

## ChampionsStampPollTask

`Gallop.ChampionsStampPollTask$Deserialize @0x4f84020` | 模式：? | key 数：0

## ChampionsStampSendStampRequest

`Gallop.MsgPack.Formatters.ChampionsStampSendStampRequestFormatter$Deserialize @0x4f85fa4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |
| 1 | term_id |
| 2 | stamp_id |

读类型：int32, nested, int64

## ChampionsStampSendStampResponse

`Gallop.MsgPack.Formatters.ChampionsStampSendStampResponseFormatter$Deserialize @0x4f872ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsStampSendStampResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsStampSendStampResponse_CommonResponseFormatter$Deserialize @0x4f878dc` | 模式：Map | key 数：0

## ChampionsStampSendStampTask

`Gallop.ChampionsStampSendStampTask$Deserialize @0x4f88404` | 模式：? | key 数：0

## LoginTask

`Gallop.LoginTask$Deserialize @0x4fa27bc` | 模式：? | key 数：2

读类型：nested

## LoginUserTrophyInfo

`Gallop.MsgPack.Formatters.LoginUserTrophyInfoFormatter$Deserialize @0x4fa2e1c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trophy_id |
| 1 | chara_id_array |

读类型：int32, nested

## LovePointChangeData

`Gallop.MsgPack.Formatters.LovePointChangeDataFormatter$Deserialize @0x4fa7308` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | love_point |

读类型：int32, nested

## LovePointInfo

`Gallop.MsgPack.Formatters.LovePointInfoFormatter$Deserialize @0x4fa7c68` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | love_point_before |
| 2 | love_point_after |
| 3 | love_point_pool_before |
| 4 | love_point_pool_after |

读类型：int32

## LoveStoryData

`Gallop.MsgPack.Formatters.LoveStoryDataFormatter$Deserialize @0x4fa83e0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |
| 1 | state |

读类型：int32

## MainStoryData

`Gallop.MsgPack.Formatters.MainStoryDataFormatter$Deserialize @0x4fb279c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | Id |
| 1 | PartId |
| 2 | EpisodeIndex |
| 3 | PrevEpisodeIndex |
| 4 | NextEpisodeIndex |
| 5 | StoryNumber |
| 6 | DisplayType |
| 7 | StoryType1 |
| 8 | StoryId1 |
| 9 | StoryType2 |
| 10 | StoryId2 |
| 11 | StoryType3 |
| 12 | StoryId3 |
| 13 | StoryType4 |
| 14 | StoryId4 |
| 15 | StoryType5 |
| 16 | StoryId5 |
| 17 | LockType1 |
| 18 | LockValue11 |
| 19 | LockValue12 |
| 20 | LockType2 |
| 21 | LockValue21 |
| 22 | LockValue22 |
| 23 | LockType3 |
| 24 | LockValue31 |
| 25 | LockValue32 |
| 26 | AddRewardCategory1 |
| 27 | AddRewardId1 |
| 28 | AddRewardNum1 |

读类型：int32

## MainStoryFirstClearRequest

`Gallop.MsgPack.Formatters.MainStoryFirstClearRequestFormatter$Deserialize @0x4fb42cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | episode_id |

读类型：int32, nested, int64

## ChampionsCancelTask

`Gallop.ChampionsCancelTask$Deserialize @0x4fb59d8` | 模式：? | key 数：0

## ChampionsCharaResult

`Gallop.MsgPack.Formatters.ChampionsCharaResultFormatter$Deserialize @0x4fb7908` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | team_member_id |
| 2 | rank |

读类型：int64, int32

## ChampionsEntryChara

`Gallop.MsgPack.Formatters.ChampionsEntryCharaFormatter$Deserialize @0x4fb9354` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | running_style |
| 2 | team_member_id |

读类型：int32

## ChampionsEntryRequest

`Gallop.MsgPack.Formatters.ChampionsEntryRequestFormatter$Deserialize @0x4fbb114` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | entry_type |
| 1 | client_coin_num |
| 2 | dialog_open_time |

## ChampionsEntryResponse

`Gallop.MsgPack.Formatters.ChampionsEntryResponseFormatter$Deserialize @0x4fbc450` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## ChampionsEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsEntryResponse_CommonResponseFormatter$Deserialize @0x4fbcf88` | 模式：? | key 数：0

## ChampionsEntryTask

`Gallop.ChampionsEntryTask$Deserialize @0x4fbdd44` | 模式：? | key 数：0

## ChampionsFinalLobbyRequest

`Gallop.MsgPack.Formatters.ChampionsFinalLobbyRequestFormatter$Deserialize @0x4fbf778` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ChampionsFinalLobbyResponse

`Gallop.MsgPack.Formatters.ChampionsFinalLobbyResponseFormatter$Deserialize @0x4fc09b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsFinalLobbyResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsFinalLobbyResponse_CommonResponseFormatter$Deserialize @0x4fc12b8` | 模式：Map | key 数：0

读类型：nested

## ChampionsFinalLobbyTask

`Gallop.ChampionsFinalLobbyTask$Deserialize @0x4fc1f9c` | 模式：? | key 数：0

## ChampionsFinalRaceEndRequest

`Gallop.MsgPack.Formatters.ChampionsFinalRaceEndRequestFormatter$Deserialize @0x4fc39d0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ChampionsFinalRaceEndResponse

`Gallop.MsgPack.Formatters.ChampionsFinalRaceEndResponseFormatter$Deserialize @0x4fc4c10` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsFinalRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsFinalRaceEndResponse_CommonResponseFormatter$Deserialize @0x4fc53b0` | 模式：Map | key 数：0

读类型：int32

## ChampionsFinalRaceEndTask

`Gallop.ChampionsFinalRaceEndTask$Deserialize @0x4fc5f7c` | 模式：? | key 数：0

## ChampionsFinalRaceRankingRequest

`Gallop.MsgPack.Formatters.ChampionsFinalRaceRankingRequestFormatter$Deserialize @0x4fc79b0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ChampionsFinalRaceRankingResponse

`Gallop.MsgPack.Formatters.ChampionsFinalRaceRankingResponseFormatter$Deserialize @0x4fc8bf0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsFinalRaceRankingResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsFinalRaceRankingResponse_CommonResponseFormatter$Deserialize @0x4fc9708` | 模式：Map | key 数：0

读类型：int32, nested

## ChampionsFinalRaceRankingTask

`Gallop.ChampionsFinalRaceRankingTask$Deserialize @0x4fca518` | 模式：? | key 数：0

## ChampionsFinalRaceStartRequest

`Gallop.MsgPack.Formatters.ChampionsFinalRaceStartRequestFormatter$Deserialize @0x4fcbea8` | 模式：? | key 数：0

## ChampionsFinalRaceStartResponse

`Gallop.MsgPack.Formatters.ChampionsFinalRaceStartResponseFormatter$Deserialize @0x4fcd0e8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## ChampionsFinalRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsFinalRaceStartResponse_CommonResponseFormatter$Deserialize @0x4fcde18` | 模式：? | key 数：0

## ItemExchangeMultiResourceResponse

`Gallop.MsgPack.Formatters.ItemExchangeMultiResourceResponseFormatter$Deserialize @0x4fe44d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ItemExchangeMultiResourceResponse_CommonResponse

`Gallop.MsgPack.Formatters.ItemExchangeMultiResourceResponse_CommonResponseFormatter$Deserialize @0x4fe4dd8` | 模式：Map | key 数：0

读类型：nested

## ItemExchangeMultiResourceTask

`Gallop.ItemExchangeMultiResourceTask$Deserialize @0x4fe5b64` | 模式：? | key 数：2

读类型：nested

## ItemExchangeMultiResponse

`Gallop.MsgPack.Formatters.ItemExchangeMultiResponseFormatter$Deserialize @0x4fe6274` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ItemExchangeMultiResponse_CommonResponse

`Gallop.MsgPack.Formatters.ItemExchangeMultiResponse_CommonResponseFormatter$Deserialize @0x4fe6cd4` | 模式：Map | key 数：0

读类型：nested

## ItemExchangeMultiTask

`Gallop.ItemExchangeMultiTask$Deserialize @0x4fe7b38` | 模式：? | key 数：0

## ItemExchangeRequest

`Gallop.MsgPack.Formatters.ItemExchangeRequestFormatter$Deserialize @0x4fe98f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | exchange_id |
| 1 | count |
| 2 | current_num |
| 3 | get_list_time |

读类型：int32, nested, int64

## ItemExchangeResponse

`Gallop.MsgPack.Formatters.ItemExchangeResponseFormatter$Deserialize @0x4feace8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ItemExchangeResponse_CommonResponse

`Gallop.MsgPack.Formatters.ItemExchangeResponse_CommonResponseFormatter$Deserialize @0x4feb748` | 模式：Map | key 数：0

读类型：nested

## ItemExchangeStartDashRequest

`Gallop.MsgPack.Formatters.ItemExchangeStartDashRequestFormatter$Deserialize @0x4feede0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |
| 1 | card_id |
| 2 | current_num |

## ItemExchangeStartDashResponse

`Gallop.MsgPack.Formatters.ItemExchangeStartDashResponseFormatter$Deserialize @0x4ff0128` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ItemExchangeStartDashResponse_CommonResponse

`Gallop.MsgPack.Formatters.ItemExchangeStartDashResponse_CommonResponseFormatter$Deserialize @0x4ff0a28` | 模式：Map | key 数：0

读类型：nested

## ItemExchangeStartDashTask

`Gallop.ItemExchangeStartDashTask$Deserialize @0x4ff170c` | 模式：? | key 数：2

## ItemExchangeTask

`Gallop.ItemExchangeTask$Deserialize @0x4ff21f8` | 模式：? | key 数：0

## CircleAtLoad

`Gallop.MsgPack.Formatters.CircleAtLoadFormatter$Deserialize @0x5012d54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | circle_info |
| 1 | circle_user |

读类型：nested

## CircleBreakUpRequest

`Gallop.MsgPack.Formatters.CircleBreakUpRequestFormatter$Deserialize @0x5014980` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CircleBreakUpResponse

`Gallop.MsgPack.Formatters.CircleBreakUpResponseFormatter$Deserialize @0x5015bc0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleBreakUpResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleBreakUpResponse_CommonResponseFormatter$Deserialize @0x501635c` | 模式：Map | key 数：0

读类型：nested

## CircleBreakUpTask

`Gallop.CircleBreakUpTask$Deserialize @0x5016f74` | 模式：? | key 数：0

## CircleChatInviteRoomMatchRequest

`Gallop.MsgPack.Formatters.CircleChatInviteRoomMatchRequestFormatter$Deserialize @0x501bd00` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | room_id |

## CircleChatInviteRoomMatchResponse

`Gallop.MsgPack.Formatters.CircleChatInviteRoomMatchResponseFormatter$Deserialize @0x501cf88` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## CircleChatInviteRoomMatchResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleChatInviteRoomMatchResponse_CommonResponseFormatter$Deserialize @0x501d578` | 模式：? | key 数：2

## CircleChatInviteRoomMatchTask

`Gallop.CircleChatInviteRoomMatchTask$Deserialize @0x501e0a0` | 模式：? | key 数：2

## CircleChatMessage

`Gallop.MsgPack.Formatters.CircleChatMessageFormatter$Deserialize @0x501ea80` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | post_id |
| 1 | viewer_id |
| 2 | message_type |
| 3 | message_id |
| 4 | message_data |
| 5 | create_time |

## CircleChatPollingRequest

`Gallop.MsgPack.Formatters.CircleChatPollingRequestFormatter$Deserialize @0x5020bfc` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CircleChatPollingResponse

`Gallop.MsgPack.Formatters.CircleChatPollingResponseFormatter$Deserialize @0x5021e3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleChatPollingResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleChatPollingResponse_CommonResponseFormatter$Deserialize @0x5022d6c` | 模式：Map | key 数：0

读类型：nested, int32

## CircleChatPollingTask

`Gallop.CircleChatPollingTask$Deserialize @0x5023dbc` | 模式：? | key 数：0

## CircleChatPostPartnerRequest

`Gallop.MsgPack.Formatters.CircleChatPostPartnerRequestFormatter$Deserialize @0x502599c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | comment |

读类型：int32, nested, int64

## CircleChatPostPartnerResponse

`Gallop.MsgPack.Formatters.CircleChatPostPartnerResponseFormatter$Deserialize @0x5026cd8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleChatPostPartnerResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleChatPostPartnerResponse_CommonResponseFormatter$Deserialize @0x5027c08` | 模式：Map | key 数：0

读类型：nested, int32

## CircleChatPostPartnerTask

`Gallop.CircleChatPostPartnerTask$Deserialize @0x5028c58` | 模式：? | key 数：0

## ChangeNameRequest

`Gallop.MsgPack.Formatters.ChangeNameRequestFormatter$Deserialize @0x502c528` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | name |

## ChangeNameResponse

`Gallop.MsgPack.Formatters.ChangeNameResponseFormatter$Deserialize @0x502d854` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## ChangeNameResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChangeNameResponse_CommonResponseFormatter$Deserialize @0x502dff0` | 模式：? | key 数：1

## ChangeNameTask

`Gallop.ChangeNameTask$Deserialize @0x502ec08` | 模式：? | key 数：0

## CharaEffectLog

`Gallop.MsgPack.Formatters.CharaEffectLogFormatter$Deserialize @0x503471c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_effect_id |
| 1 | is_active |

读类型：bool, int32

## PotentialLevelUpInfo

`Gallop.MsgPack.Formatters.PotentialLevelUpInfoFormatter$Deserialize @0x505b148` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | potential_id |
| 1 | level |

## PracticePartnerOwnerInfo

`Gallop.MsgPack.Formatters.PracticePartnerOwnerInfoFormatter$Deserialize @0x505bad0` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | partner_trained_chara_id |
| 1 | owner_viewer_id |
| 2 | owner_name |
| 3 | owner_trained_chara_id |
| 4 | friend_state |

## PracticePartnerUsedHistory

`Gallop.MsgPack.Formatters.PracticePartnerUsedHistoryFormatter$Deserialize @0x505c780` | 模式：? | key 数：3

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | practice_exec_viewer_id |
| 2 | name |
| 3 | history_type |
| 4 | circle_name |
| 5 | use_time |

## PracticeRaceChangeFavoriteRaceRequest

`Gallop.MsgPack.Formatters.PracticeRaceChangeFavoriteRaceRequestFormatter$Deserialize @0x5060d94` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | practice_race_id |
| 1 | is_favorite |

读类型：int32, nested, int64

## PracticeRaceChangeFavoriteRaceResponse

`Gallop.MsgPack.Formatters.PracticeRaceChangeFavoriteRaceResponseFormatter$Deserialize @0x506204c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceChangeFavoriteRaceResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceChangeFavoriteRaceResponse_CommonResponseFormatter$Deserialize @0x50627ec` | 模式：Map | key 数：0

读类型：int32

## PracticeRaceChangeFavoriteRaceTask

`Gallop.PracticeRaceChangeFavoriteRaceTask$Deserialize @0x50633b8` | 模式：? | key 数：0

## PracticeRaceChangePresetNameRequest

`Gallop.MsgPack.Formatters.PracticeRaceChangePresetNameRequestFormatter$Deserialize @0x5064f98` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | preset_id |
| 1 | name |

读类型：int32, nested, int64

## PracticeRaceChangePresetNameResponse

`Gallop.MsgPack.Formatters.PracticeRaceChangePresetNameResponseFormatter$Deserialize @0x50662d4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceChangePresetNameResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceChangePresetNameResponse_CommonResponseFormatter$Deserialize @0x5066a70` | 模式：Map | key 数：0

读类型：nested

## PracticeRaceChangePresetNameTask

`Gallop.PracticeRaceChangePresetNameTask$Deserialize @0x5067688` | 模式：? | key 数：0

## PracticeRaceCreatePartnerIdRequest

`Gallop.MsgPack.Formatters.PracticeRaceCreatePartnerIdRequestFormatter$Deserialize @0x506d6e0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_trained_chara_id |

读类型：int32, nested, int64

## PracticeRaceCreatePartnerIdResponse

`Gallop.MsgPack.Formatters.PracticeRaceCreatePartnerIdResponseFormatter$Deserialize @0x506e968` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceCreatePartnerIdResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceCreatePartnerIdResponse_CommonResponseFormatter$Deserialize @0x506f288` | 模式：Map | key 数：0

读类型：int32, nested

## PracticeRaceCreatePartnerIdTask

`Gallop.PracticeRaceCreatePartnerIdTask$Deserialize @0x506ff30` | 模式：? | key 数：0

## ParamGuardInfo

`Gallop.MsgPack.Formatters.ParamGuardInfoFormatter$Deserialize @0x508afac` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_effect_id |
| 1 | status_type |

## PartnerCharacterLoginParam

`Gallop.MsgPack.Formatters.PartnerCharacterLoginParamFormatter$Deserialize @0x508f170` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |
| 1 | level |

读类型：int32

## PlushieCollectionResponse

`Gallop.MsgPack.Formatters.PlushieCollectionResponseFormatter$Deserialize @0x509eb38` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## PlushieCollectionResponse_CommonResponse

`Gallop.MsgPack.Formatters.PlushieCollectionResponse_CommonResponseFormatter$Deserialize @0x509f398` | 模式：Map | key 数：0

读类型：int32, nested

## PlushieCollectionTask

`Gallop.PlushieCollectionTask$Deserialize @0x50a009c` | 模式：? | key 数：0

## PlushieFinishClawCraneRequest

`Gallop.MsgPack.Formatters.PlushieFinishClawCraneRequestFormatter$Deserialize @0x50a3420` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | plushies |

读类型：nested, int64, int32

## PlushieFinishClawCraneResponse

`Gallop.MsgPack.Formatters.PlushieFinishClawCraneResponseFormatter$Deserialize @0x50a4764` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PlushieFinishClawCraneResponse_CommonResponse

`Gallop.MsgPack.Formatters.PlushieFinishClawCraneResponse_CommonResponseFormatter$Deserialize @0x50a4f04` | 模式：Map | key 数：0

读类型：bool, int32

## PlushieFinishClawCraneTask

`Gallop.PlushieFinishClawCraneTask$Deserialize @0x50a5b30` | 模式：? | key 数：2

## Plushie

`Gallop.MsgPack.Formatters.PlushieFormatter$Deserialize @0x50a6508` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | get_id |
| 1 | chara_id |
| 2 | dress_id |
| 3 | appearance |
| 4 | motion |
| 5 | face |

读类型：int32, nested

## PlushieUpdateLastCheckedTimeRequest

`Gallop.MsgPack.Formatters.PlushieUpdateLastCheckedTimeRequestFormatter$Deserialize @0x50a9268` | 模式：Map | key 数：0

读类型：int64, nested, int32

## PlushieUpdateLastCheckedTimeResponse

`Gallop.MsgPack.Formatters.PlushieUpdateLastCheckedTimeResponseFormatter$Deserialize @0x50aa4a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PlushieUpdateLastCheckedTimeResponse_CommonResponse

`Gallop.MsgPack.Formatters.PlushieUpdateLastCheckedTimeResponse_CommonResponseFormatter$Deserialize @0x50aaa98` | 模式：Map | key 数：0

## PlushieUpdateLastCheckedTimeTask

`Gallop.PlushieUpdateLastCheckedTimeTask$Deserialize @0x50ab5c0` | 模式：? | key 数：1

## SupportCardChangeLockResponse

`Gallop.MsgPack.Formatters.SupportCardChangeLockResponseFormatter$Deserialize @0x50b3d88` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SupportCardChangeLockResponse_CommonResponse

`Gallop.MsgPack.Formatters.SupportCardChangeLockResponse_CommonResponseFormatter$Deserialize @0x50b4528` | 模式：Map | key 数：0

读类型：int32

## SupportCardChangeLockTask

`Gallop.SupportCardChangeLockTask$Deserialize @0x50b519c` | 模式：? | key 数：0

## SupportCardDeckChangeNameRequest

`Gallop.MsgPack.Formatters.SupportCardDeckChangeNameRequestFormatter$Deserialize @0x50b6dc8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | deck_id |
| 1 | name |

读类型：int32, nested, int64

## SupportCardDeckChangeNameResponse

`Gallop.MsgPack.Formatters.SupportCardDeckChangeNameResponseFormatter$Deserialize @0x50b8104` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SupportCardDeckChangeNameResponse_CommonResponse

`Gallop.MsgPack.Formatters.SupportCardDeckChangeNameResponse_CommonResponseFormatter$Deserialize @0x50b88a0` | 模式：Map | key 数：0

读类型：nested

## SupportCardDeckChangeNameTask

`Gallop.SupportCardDeckChangeNameTask$Deserialize @0x50b94b8` | 模式：? | key 数：0

## SupportCardDeckChangePartyRequest

`Gallop.MsgPack.Formatters.SupportCardDeckChangePartyRequestFormatter$Deserialize @0x50bb04c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_deck_array |

## SupportCardDeckChangePartyResponse

`Gallop.MsgPack.Formatters.SupportCardDeckChangePartyResponseFormatter$Deserialize @0x50bc390` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SupportCardDeckChangePartyResponse_CommonResponse

`Gallop.MsgPack.Formatters.SupportCardDeckChangePartyResponse_CommonResponseFormatter$Deserialize @0x50bcb2c` | 模式：? | key 数：0

## SupportCardDeckChangePartyTask

`Gallop.SupportCardDeckChangePartyTask$Deserialize @0x50bd744` | 模式：? | key 数：0

## SupportCardDeckIndexRequest

`Gallop.MsgPack.Formatters.SupportCardDeckIndexRequestFormatter$Deserialize @0x50bfd70` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SupportCardDeckIndexResponse

`Gallop.MsgPack.Formatters.SupportCardDeckIndexResponseFormatter$Deserialize @0x50c0fb0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SupportCardDeckIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.SupportCardDeckIndexResponse_CommonResponseFormatter$Deserialize @0x50c174c` | 模式：Map | key 数：0

读类型：nested

## SupportCardDeckIndexTask

`Gallop.SupportCardDeckIndexTask$Deserialize @0x50c2364` | 模式：? | key 数：0

## SupportCardGetSupportCardEventSkillRequest

`Gallop.MsgPack.Formatters.SupportCardGetSupportCardEventSkillRequestFormatter$Deserialize @0x50c3e58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |

读类型：int32, nested, int64

## SupportCardGetSupportCardEventSkillResponse

`Gallop.MsgPack.Formatters.SupportCardGetSupportCardEventSkillResponseFormatter$Deserialize @0x50c50e0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SupportCardGetSupportCardEventSkillResponse_CommonResponse

`Gallop.MsgPack.Formatters.SupportCardGetSupportCardEventSkillResponse_CommonResponseFormatter$Deserialize @0x50c587c` | 模式：Map | key 数：0

读类型：nested

## SupportCardGetSupportCardEventSkillTask

`Gallop.SupportCardGetSupportCardEventSkillTask$Deserialize @0x50c6494` | 模式：? | key 数：2

## SupportCardLimitBreakItemRequest

`Gallop.MsgPack.Formatters.SupportCardLimitBreakItemRequestFormatter$Deserialize @0x50cc1f8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |
| 1 | limit_break_item_id |
| 2 | limit_break_count |

## MonthlyFanInfo

`Gallop.MsgPack.Formatters.MonthlyFanInfoFormatter$Deserialize @0x510dd5c` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | ranking_year_month |
| 1 | num |

## PracticeRaceGetSavedRaceListRequest

`Gallop.MsgPack.Formatters.PracticeRaceGetSavedRaceListRequestFormatter$Deserialize @0x511cec8` | 模式：? | key 数：2

## PracticeRaceGetSavedRaceListResponse

`Gallop.MsgPack.Formatters.PracticeRaceGetSavedRaceListResponseFormatter$Deserialize @0x511e108` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## PracticeRaceGetSavedRaceListResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceGetSavedRaceListResponse_CommonResponseFormatter$Deserialize @0x511e8a4` | 模式：? | key 数：2

## PracticeRaceGetSavedRaceListTask

`Gallop.PracticeRaceGetSavedRaceListTask$Deserialize @0x511f4bc` | 模式：? | key 数：0

## PracticeRaceIndexRequest

`Gallop.MsgPack.Formatters.PracticeRaceIndexRequestFormatter$Deserialize @0x512194c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## PracticeRaceIndexResponse

`Gallop.MsgPack.Formatters.PracticeRaceIndexResponseFormatter$Deserialize @0x5122b8c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceIndexResponse_CommonResponseFormatter$Deserialize @0x512332c` | 模式：Map | key 数：0

读类型：int32

## PracticeRaceIndexTask

`Gallop.PracticeRaceIndexTask$Deserialize @0x5123ef8` | 模式：? | key 数：0

## PracticeRacePresetInfoForSave

`Gallop.MsgPack.Formatters.PracticeRacePresetInfoForSaveFormatter$Deserialize @0x5124df8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | preset_id |
| 1 | preset_chara_array |

读类型：int32, nested

## PracticeRacePresetInfo

`Gallop.MsgPack.Formatters.PracticeRacePresetInfoFormatter$Deserialize @0x5125738` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | preset_id |
| 1 | name |
| 2 | preset_chara_array |

读类型：int32, nested

## PracticeRaceRaceEndRequest

`Gallop.MsgPack.Formatters.PracticeRaceRaceEndRequestFormatter$Deserialize @0x5127534` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_save |
| 1 | overwrite_race_id |

读类型：int32, nested, int64

## PracticeRaceRaceEndResponse

`Gallop.MsgPack.Formatters.PracticeRaceRaceEndResponseFormatter$Deserialize @0x51287ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceRaceEndResponse_CommonResponseFormatter$Deserialize @0x5128ed8` | 模式：Map | key 数：0

读类型：int32

## PracticeRaceRaceEndTask

`Gallop.PracticeRaceRaceEndTask$Deserialize @0x5129a5c` | 模式：? | key 数：0

## PracticeRaceRaceReplayRequest

`Gallop.MsgPack.Formatters.PracticeRaceRaceReplayRequestFormatter$Deserialize @0x512b550` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | practice_race_id |

## PracticeRaceRaceReplayResponse

`Gallop.MsgPack.Formatters.PracticeRaceRaceReplayResponseFormatter$Deserialize @0x512c7d8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## PracticeRaceRaceReplayResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceRaceReplayResponse_CommonResponseFormatter$Deserialize @0x512d680` | 模式：? | key 数：2

## PracticeRaceRaceReplayTask

`Gallop.PracticeRaceRaceReplayTask$Deserialize @0x512e62c` | 模式：? | key 数：0

## PracticeRaceRaceStartRequest

`Gallop.MsgPack.Formatters.PracticeRaceRaceStartRequestFormatter$Deserialize @0x5130b20` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_instance_id |
| 1 | season |
| 2 | weather |
| 3 | ground_condition |
| 4 | race_time |
| 5 | motivation |
| 6 | entry_num |
| 7 | entry_chara_array |

读类型：int32, int64, nested

## PracticeRaceRaceStartResponse

`Gallop.MsgPack.Formatters.PracticeRaceRaceStartResponseFormatter$Deserialize @0x513203c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceRaceStartResponse_CommonResponseFormatter$Deserialize @0x5132d6c` | 模式：Map | key 数：0

读类型：nested, int32

## PracticeRaceRaceStartTask

`Gallop.PracticeRaceRaceStartTask$Deserialize @0x5133c78` | 模式：? | key 数：0

## CharaProfileData

`Gallop.MsgPack.Formatters.CharaProfileDataFormatter$Deserialize @0x5135a34` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | data_id |
| 2 | new_flag |

读类型：int32

## CharaRaceReward

`Gallop.MsgPack.Formatters.CharaRaceRewardFormatter$Deserialize @0x5141ab0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | result_rank |
| 1 | result_time |
| 2 | race_reward |
| 3 | race_reward_bonus |
| 4 | race_reward_plus_bonus |
| 5 | race_reward_bonus_win |
| 6 | gained_fans |
| 7 | campaign_id_array |
| 8 | subscription_effect_id_array |
| 9 | race_reward_limit |

读类型：int32, nested

## SingleModeCheckEventRequest

`Gallop.MsgPack.Formatters.SingleModeCheckEventRequestFormatter$Deserialize @0x514dc0c` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | chara_id |
| 2 | choice_number |
| 3 | current_turn |

## SingleModeCheckEventResponse

`Gallop.MsgPack.Formatters.SingleModeCheckEventResponseFormatter$Deserialize @0x514ef80` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeCheckEventResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeCheckEventResponse_CommonResponseFormatter$Deserialize @0x5150388` | 模式：Map | key 数：0

读类型：nested

## SingleModeCheckEventTask

`Gallop.SingleModeCheckEventTask$Deserialize @0x515166c` | 模式：? | key 数：3

## SingleModeCommandInfo

`Gallop.MsgPack.Formatters.SingleModeCommandInfoFormatter$Deserialize @0x515240c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | is_enable |
| 3 | training_partner_array |
| 4 | tips_event_partner_array |
| 5 | params_inc_dec_info_array |
| 6 | failure_rate |

读类型：int32, nested

## SingleModeCommandResult

`Gallop.MsgPack.Formatters.SingleModeCommandResultFormatter$Deserialize @0x5152e54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_id |
| 1 | sub_id |
| 2 | result_state |

读类型：int32

## SingleModeContinueRequest

`Gallop.MsgPack.Formatters.SingleModeContinueRequestFormatter$Deserialize @0x5156b68` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | continue_type |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeContinueResponse

`Gallop.MsgPack.Formatters.SingleModeContinueResponseFormatter$Deserialize @0x5157e20` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeContinueResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeContinueResponse_CommonResponseFormatter$Deserialize @0x5158c90` | 模式：Map | key 数：0

读类型：nested

## SingleModeContinueTask

`Gallop.SingleModeContinueTask$Deserialize @0x5159cb4` | 模式：? | key 数：0

## SingleModeCookFactorLotteryRequest

`Gallop.MsgPack.Formatters.SingleModeCookFactorLotteryRequestFormatter$Deserialize @0x515bb5c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |
| 1 | tp_info |
| 2 | use_tp |
| 3 | request_lottery_type |
| 4 | use_coin |

## SingleModeCookFactorLotteryResponse

`Gallop.MsgPack.Formatters.SingleModeCookFactorLotteryResponseFormatter$Deserialize @0x515cf7c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeCookFactorLotteryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeCookFactorLotteryResponse_CommonResponseFormatter$Deserialize @0x515d718` | 模式：? | key 数：0

## SingleModeCookFactorLotteryTask

`Gallop.SingleModeCookFactorLotteryTask$Deserialize @0x515e330` | 模式：? | key 数：0

## SingleModeCookFactorRelotteryEndRequest

`Gallop.MsgPack.Formatters.SingleModeCookFactorRelotteryEndRequestFormatter$Deserialize @0x515fd64` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeCookFactorRelotteryEndResponse

`Gallop.MsgPack.Formatters.SingleModeCookFactorRelotteryEndResponseFormatter$Deserialize @0x5160fa4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeCookFactorRelotteryEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeCookFactorRelotteryEndResponse_CommonResponseFormatter$Deserialize @0x5161594` | 模式：Map | key 数：0

## SingleModeCookFactorRelotteryEndTask

`Gallop.SingleModeCookFactorRelotteryEndTask$Deserialize @0x51620bc` | 模式：? | key 数：4

## SingleModeDifficultyBoxInfo

`Gallop.MsgPack.Formatters.SingleModeDifficultyBoxInfoFormatter$Deserialize @0x51634cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | box_id |
| 1 | reward_info_array |

读类型：int32, nested

## SingleModeDifficultyBoxRewardInfo

`Gallop.MsgPack.Formatters.SingleModeDifficultyBoxRewardInfoFormatter$Deserialize @0x5163bf4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | difficulty_box_reward_id |
| 1 | remain_num |

读类型：int32

## SingleModeDifficultyInfo

`Gallop.MsgPack.Formatters.SingleModeDifficultyInfoFormatter$Deserialize @0x51646e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | difficulty_id |
| 1 | open_difficulty_index |
| 2 | item_num |
| 3 | box_id |
| 4 | box_item_num |
| 5 | gacha_gauge |
| 6 | box_info_array |

读类型：int32, nested

## JukeboxChangePlayMusicRequest

`Gallop.MsgPack.Formatters.JukeboxChangePlayMusicRequestFormatter$Deserialize @0x51755a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | play_music_flag |

读类型：int32, nested, int64

## JukeboxChangePlayMusicResponse

`Gallop.MsgPack.Formatters.JukeboxChangePlayMusicResponseFormatter$Deserialize @0x5176830` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## JukeboxChangePlayMusicResponse_CommonResponse

`Gallop.MsgPack.Formatters.JukeboxChangePlayMusicResponse_CommonResponseFormatter$Deserialize @0x5176e20` | 模式：Map | key 数：0

## JukeboxChangePlayMusicTask

`Gallop.JukeboxChangePlayMusicTask$Deserialize @0x5177948` | 模式：? | key 数：0

## JukeboxChangeRandomRequestRequest

`Gallop.MsgPack.Formatters.JukeboxChangeRandomRequestRequestFormatter$Deserialize @0x517943c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | random_request_flag |

读类型：int32, nested, int64

## JukeboxChangeRandomRequestResponse

`Gallop.MsgPack.Formatters.JukeboxChangeRandomRequestResponseFormatter$Deserialize @0x517a6c4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## JukeboxChangeRandomRequestResponse_CommonResponse

`Gallop.MsgPack.Formatters.JukeboxChangeRandomRequestResponse_CommonResponseFormatter$Deserialize @0x517acb4` | 模式：Map | key 数：0

## JukeboxChangeRandomRequestTask

`Gallop.JukeboxChangeRandomRequestTask$Deserialize @0x517b7dc` | 模式：? | key 数：0

## JukeboxChangeUserRequestRequest

`Gallop.MsgPack.Formatters.JukeboxChangeUserRequestRequestFormatter$Deserialize @0x517d22c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | user_request_flag |

读类型：int32, nested, int64

## SupportCardLimitBreakItemResponse

`Gallop.MsgPack.Formatters.SupportCardLimitBreakItemResponseFormatter$Deserialize @0x5192e9c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SupportCardLimitBreakItemResponse_CommonResponse

`Gallop.MsgPack.Formatters.SupportCardLimitBreakItemResponse_CommonResponseFormatter$Deserialize @0x519379c` | 模式：Map | key 数：0

读类型：nested

## SupportCardLimitBreakItemTask

`Gallop.SupportCardLimitBreakItemTask$Deserialize @0x5194528` | 模式：? | key 数：0

## SupportCardLimitBreakRequest

`Gallop.MsgPack.Formatters.SupportCardLimitBreakRequestFormatter$Deserialize @0x51960dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |
| 1 | material_support_card_num |

读类型：int32, nested, int64

## SupportCardLimitBreakResponse

`Gallop.MsgPack.Formatters.SupportCardLimitBreakResponseFormatter$Deserialize @0x5197394` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SupportCardLimitBreakResponse_CommonResponse

`Gallop.MsgPack.Formatters.SupportCardLimitBreakResponse_CommonResponseFormatter$Deserialize @0x5197b30` | 模式：Map | key 数：0

读类型：nested

## SupportCardLimitBreakTask

`Gallop.SupportCardLimitBreakTask$Deserialize @0x5198748` | 模式：? | key 数：2

## SupportCardRankingGetRankingRequest

`Gallop.MsgPack.Formatters.SupportCardRankingGetRankingRequestFormatter$Deserialize @0x519db8c` | 模式：? | key 数：2

## SupportCardRankingGetRankingResponse

`Gallop.MsgPack.Formatters.SupportCardRankingGetRankingResponseFormatter$Deserialize @0x519edcc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SupportCardRankingGetRankingResponse_CommonResponse

`Gallop.MsgPack.Formatters.SupportCardRankingGetRankingResponse_CommonResponseFormatter$Deserialize @0x519f6ec` | 模式：Map | key 数：0

读类型：bool, nested, int32

## SupportCardRankingGetRankingTask

`Gallop.SupportCardRankingGetRankingTask$Deserialize @0x51a0438` | 模式：? | key 数：2

读类型：nested

## SupportCardRankingGroup

`Gallop.MsgPack.Formatters.SupportCardRankingGroupFormatter$Deserialize @0x51a0a98` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | exam_index |
| 1 | items |

读类型：int32, nested

## SupportCardRankingItem

`Gallop.MsgPack.Formatters.SupportCardRankingItemFormatter$Deserialize @0x51a1280` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |
| 1 | percentage |
| 2 | rank |

读类型：int32

## SupportCardSellRequest

`Gallop.MsgPack.Formatters.SupportCardSellRequestFormatter$Deserialize @0x51a5388` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | sell_support_card_info_array |

读类型：nested, int64, int32

## SupportCardSellResponse

`Gallop.MsgPack.Formatters.SupportCardSellResponseFormatter$Deserialize @0x51a66cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SupportCardSellResponse_CommonResponse

`Gallop.MsgPack.Formatters.SupportCardSellResponse_CommonResponseFormatter$Deserialize @0x51a6fcc` | 模式：Map | key 数：0

读类型：nested

## SupportCardSellTask

`Gallop.SupportCardSellTask$Deserialize @0x51a7cb0` | 模式：? | key 数：0

## SupportCardStrengthenRequest

`Gallop.MsgPack.Formatters.SupportCardStrengthenRequestFormatter$Deserialize @0x51a9a3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |
| 1 | use_global_exp |
| 2 | current_global_exp |
| 3 | use_money |
| 4 | current_money |

读类型：int32, nested, int64

## SupportCardStrengthenResponse

`Gallop.MsgPack.Formatters.SupportCardStrengthenResponseFormatter$Deserialize @0x51aadd8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## CircleRoomEnterResponse

`Gallop.MsgPack.Formatters.CircleRoomEnterResponseFormatter$Deserialize @0x51c1754` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleRoomEnterResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleRoomEnterResponse_CommonResponseFormatter$Deserialize @0x51c3304` | 模式：Map | key 数：0

读类型：nested, int32

## CircleRoomEnterTask

`Gallop.CircleRoomEnterTask$Deserialize @0x51c4bac` | 模式：? | key 数：0

## CircleScout

`Gallop.MsgPack.Formatters.CircleScoutFormatter$Deserialize @0x51c6c8c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | circle_id |
| 1 | viewer_id |

读类型：int64, int32

## CircleSetProfileCardInfoRequest

`Gallop.MsgPack.Formatters.CircleSetProfileCardInfoRequestFormatter$Deserialize @0x51ca2d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | profile_card_info |
| 1 | image_file |
| 2 | name |
| 3 | comment |
| 4 | join_style |
| 5 | policy |

读类型：nested, int64, int32

## CircleSetProfileCardInfoResponse

`Gallop.MsgPack.Formatters.CircleSetProfileCardInfoResponseFormatter$Deserialize @0x51cb860` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## CircleSetProfileCardInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleSetProfileCardInfoResponse_CommonResponseFormatter$Deserialize @0x51cbffc` | 模式：? | key 数：1

## CircleSetProfileCardInfoTask

`Gallop.CircleSetProfileCardInfoTask$Deserialize @0x51ccc14` | 模式：? | key 数：0

## CircleUpdateRequest

`Gallop.MsgPack.Formatters.CircleUpdateRequestFormatter$Deserialize @0x51cff2c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | name |
| 1 | comment |
| 2 | join_style |
| 3 | policy |

读类型：nested, int64, int32

## CircleUpdateResponse

`Gallop.MsgPack.Formatters.CircleUpdateResponseFormatter$Deserialize @0x51d1358` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUpdateResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUpdateResponse_CommonResponseFormatter$Deserialize @0x51d1af4` | 模式：Map | key 数：0

读类型：nested

## CircleUpdateTask

`Gallop.CircleUpdateTask$Deserialize @0x51d270c` | 模式：? | key 数：0

## CircleUserApproveJoinRequestRequest

`Gallop.MsgPack.Formatters.CircleUserApproveJoinRequestRequestFormatter$Deserialize @0x51d4208` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_viewer_id |

读类型：int64, nested, int32

## CircleUserApproveJoinRequestResponse

`Gallop.MsgPack.Formatters.CircleUserApproveJoinRequestResponseFormatter$Deserialize @0x51d54c0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserApproveJoinRequestResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserApproveJoinRequestResponse_CommonResponseFormatter$Deserialize @0x51d5c5c` | 模式：Map | key 数：0

读类型：nested

## CircleUserApproveJoinRequestTask

`Gallop.CircleUserApproveJoinRequestTask$Deserialize @0x51d6874` | 模式：? | key 数：0

## CircleUserApproveScoutRequest

`Gallop.MsgPack.Formatters.CircleUserApproveScoutRequestFormatter$Deserialize @0x51d82c4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | circle_id |

读类型：int32, nested, int64

## CircleUserApproveScoutResponse

`Gallop.MsgPack.Formatters.CircleUserApproveScoutResponseFormatter$Deserialize @0x51d954c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyRaceSkipResponse

`Gallop.MsgPack.Formatters.DailyRaceSkipResponseFormatter$Deserialize @0x51d9e54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyRaceSkipResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyRaceSkipResponse_CommonResponseFormatter$Deserialize @0x51dab6c` | 模式：Map | key 数：0

读类型：nested

## DailyRaceSkipTask

`Gallop.DailyRaceSkipTask$Deserialize @0x51dbb68` | 模式：? | key 数：0

## DataHeader

`Gallop.MsgPack.Formatters.DataHeaderFormatter$Deserialize @0x51e1fd0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | sid |
| 2 | servertime |
| 3 | result_code |
| 4 | error_message |
| 5 | notifications |
| 6 | server_list |
| 7 | store_url |
| 8 | service_preparation_message |
| 9 | resource_version |
| 10 | nonce |
| 11 | account_deletion_cancellation_period |
| 12 | buma_error_content |
| 13 | buma_error_title |
| 14 | buma_gee_verify |
| 15 | buma_maintenance_uid |
| 16 | buma_session_token |
| 17 | buma_champion_invite |

读类型：int64, nested, int32

## DataLinkChainBySocialAccountRequest

`Gallop.MsgPack.Formatters.DataLinkChainBySocialAccountRequestFormatter$Deserialize @0x51e49b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chain_type |
| 1 | openid |
| 2 | openid_type |
| 3 | authentication_token |

读类型：int32, nested, int64

## DataLinkChainBySocialAccountResponse

`Gallop.MsgPack.Formatters.DataLinkChainBySocialAccountResponseFormatter$Deserialize @0x51e5e10` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DataLinkChainBySocialAccountResponse_CommonResponse

`Gallop.MsgPack.Formatters.DataLinkChainBySocialAccountResponse_CommonResponseFormatter$Deserialize @0x51e67b0` | 模式：Map | key 数：0

读类型：nested, int32

## DataLinkChainBySocialAccountTask

`Gallop.DataLinkChainBySocialAccountTask$Deserialize @0x51e74d0` | 模式：? | key 数：0

## DataLinkChainByTransitionCodeRequest

`Gallop.MsgPack.Formatters.DataLinkChainByTransitionCodeRequestFormatter$Deserialize @0x51e90fc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | password |
| 1 | input_viewer_id |

读类型：nested, int64, int32

## DataLinkChainByTransitionCodeResponse

`Gallop.MsgPack.Formatters.DataLinkChainByTransitionCodeResponseFormatter$Deserialize @0x51ea464` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DataLinkChainByTransitionCodeResponse_CommonResponse

`Gallop.MsgPack.Formatters.DataLinkChainByTransitionCodeResponse_CommonResponseFormatter$Deserialize @0x51eae04` | 模式：Map | key 数：0

## DataLinkChainByTransitionCodeTask

`Gallop.DataLinkChainByTransitionCodeTask$Deserialize @0x51ebb1c` | 模式：? | key 数：0

## DataLinkChainByiCloudDataRequest

`Gallop.MsgPack.Formatters.DataLinkChainByiCloudDataRequestFormatter$Deserialize @0x51ed688` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | icloud_data |

读类型：nested, int64, int32

## DataLinkChainByiCloudDataResponse

`Gallop.MsgPack.Formatters.DataLinkChainByiCloudDataResponseFormatter$Deserialize @0x51ee9b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DataLinkChainByiCloudDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.DataLinkChainByiCloudDataResponse_CommonResponseFormatter$Deserialize @0x51ef354` | 模式：Map | key 数：0

读类型：int64, nested

## DataLinkChainByiCloudDataTask

`Gallop.DataLinkChainByiCloudDataTask$Deserialize @0x51f006c` | 模式：? | key 数：0

## DataLinkCreateFacebookNonceRequest

`Gallop.MsgPack.Formatters.DataLinkCreateFacebookNonceRequestFormatter$Deserialize @0x51f19fc` | 模式：Map | key 数：0

读类型：int64, nested, int32

## DataLinkCreateFacebookNonceResponse

`Gallop.MsgPack.Formatters.DataLinkCreateFacebookNonceResponseFormatter$Deserialize @0x51f2c3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamStadiumRaceResult

`Gallop.MsgPack.Formatters.TeamStadiumRaceResultFormatter$Deserialize @0x520a15c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | distance_type |
| 1 | race_scenario |
| 2 | round |
| 3 | team_score_array |
| 4 | team_total_score |
| 5 | win_type |
| 6 | current_consecutive_win_count |
| 7 | bonus_rate_by_next_win |
| 8 | chara_result_array |

读类型：int32, nested

## TeamStadiumRaceStartParams

`Gallop.MsgPack.Formatters.TeamStadiumRaceStartParamsFormatter$Deserialize @0x520c9c4` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | round |
| 1 | race_instance_id |
| 2 | season |
| 3 | weather |
| 4 | ground_condition |
| 5 | random_seed |
| 6 | race_horse_data_array |
| 7 | self_evaluate |
| 8 | opponent_evaluate |

## TeamStadiumRandomInfo

`Gallop.MsgPack.Formatters.TeamStadiumRandomInfoFormatter$Deserialize @0x520d5b4` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | member_id |
| 2 | trained_chara_id |
| 3 | running_style |
| 4 | frame_order |
| 5 | motivation |

## TeamStadiumRanking

`Gallop.MsgPack.Formatters.TeamStadiumRankingFormatter$Deserialize @0x520df9c` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | term_id |
| 1 | viewer_id |
| 2 | team_class |
| 3 | best_point |
| 4 | rank |

## TeamStadiumRankingRequest

`Gallop.MsgPack.Formatters.TeamStadiumRankingRequestFormatter$Deserialize @0x520fc5c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | ranking_type |

读类型：int32, nested, int64

## TeamStadiumRankingResponse

`Gallop.MsgPack.Formatters.TeamStadiumRankingResponseFormatter$Deserialize @0x5210ee4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamStadiumRankingResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamStadiumRankingResponse_CommonResponseFormatter$Deserialize @0x5211944` | 模式：Map | key 数：0

读类型：nested

## TeamStadiumRankingTask

`Gallop.TeamStadiumRankingTask$Deserialize @0x5212700` | 模式：? | key 数：0

## TeamStadiumReplayCheckRequest

`Gallop.MsgPack.Formatters.TeamStadiumReplayCheckRequestFormatter$Deserialize @0x5214884` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | round |

读类型：int32, nested, int64

## TeamStadiumReplayCheckResponse

`Gallop.MsgPack.Formatters.TeamStadiumReplayCheckResponseFormatter$Deserialize @0x5215b0c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamStadiumReplayCheckResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamStadiumReplayCheckResponse_CommonResponseFormatter$Deserialize @0x52161f8` | 模式：Map | key 数：0

读类型：int32

## TeamStadiumReplayCheckTask

`Gallop.TeamStadiumReplayCheckTask$Deserialize @0x5216d7c` | 模式：? | key 数：2

## TeamStadiumResultBonusData

`Gallop.MsgPack.Formatters.TeamStadiumResultBonusDataFormatter$Deserialize @0x521761c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | ScoreBonusId |
| 1 | BonusScore |

读类型：int32

## TeamStadiumResultHorseScore

`Gallop.MsgPack.Formatters.TeamStadiumResultHorseScoreFormatter$Deserialize @0x5218abc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | score_array |

读类型：nested

## TeamStadiumResultScoreData

`Gallop.MsgPack.Formatters.TeamStadiumResultScoreDataFormatter$Deserialize @0x52193c0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | RawScoreId |
| 1 | Num |
| 2 | Score |
| 3 | BonusArray |

读类型：int32, nested

## TeamStadiumResultTeam

`Gallop.MsgPack.Formatters.TeamStadiumResultTeamFormatter$Deserialize @0x5219cfc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_id |
| 1 | team_score_array |
| 2 | team_total_score |

读类型：int32, nested

## TeamStadiumScoreData

`Gallop.MsgPack.Formatters.TeamStadiumScoreDataFormatter$Deserialize @0x521b0dc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | raw_score_id |
| 1 | num |
| 2 | score |
| 3 | bonus_array |

## TeamStadiumStartRequest

`Gallop.MsgPack.Formatters.TeamStadiumStartRequestFormatter$Deserialize @0x521eba8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id_array |

## TeamStadiumStartResponse

`Gallop.MsgPack.Formatters.TeamStadiumStartResponseFormatter$Deserialize @0x521feec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## AccountChainDisconnectRequest

`Gallop.MsgPack.Formatters.AccountChainDisconnectRequestFormatter$Deserialize @0x523c214` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | openid |
| 1 | openid_type |

## AccountChainDisconnectResponse

`Gallop.MsgPack.Formatters.AccountChainDisconnectResponseFormatter$Deserialize @0x523d58c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## AccountChainDisconnectResponse_CommonResponse

`Gallop.MsgPack.Formatters.AccountChainDisconnectResponse_CommonResponseFormatter$Deserialize @0x523db7c` | 模式：? | key 数：0

## AccountChainDisconnectTask

`Gallop.AccountChainDisconnectTask$Deserialize @0x523e6a4` | 模式：? | key 数：0

## AccountDeletionCancelRequest

`Gallop.MsgPack.Formatters.AccountDeletionCancelRequestFormatter$Deserialize @0x52400d8` | 模式：Map | key 数：0

读类型：int64, nested, int32

## AccountDeletionCancelResponse

`Gallop.MsgPack.Formatters.AccountDeletionCancelResponseFormatter$Deserialize @0x5241318` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## AccountDeletionCancelResponse_CommonResponse

`Gallop.MsgPack.Formatters.AccountDeletionCancelResponse_CommonResponseFormatter$Deserialize @0x5241908` | 模式：Map | key 数：0

## AccountDeletionCancelTask

`Gallop.AccountDeletionCancelTask$Deserialize @0x5242430` | 模式：? | key 数：0

## AccountDeletionRequestRequest

`Gallop.MsgPack.Formatters.AccountDeletionRequestRequestFormatter$Deserialize @0x5243e64` | 模式：Map | key 数：0

读类型：int64, nested, int32

## AccountDeletionRequestResponse

`Gallop.MsgPack.Formatters.AccountDeletionRequestResponseFormatter$Deserialize @0x52450a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## AccountDeletionRequestResponse_CommonResponse

`Gallop.MsgPack.Formatters.AccountDeletionRequestResponse_CommonResponseFormatter$Deserialize @0x5245694` | 模式：Map | key 数：0

## AccountDeletionRequestTask

`Gallop.AccountDeletionRequestTask$Deserialize @0x52461bc` | 模式：? | key 数：0

## AddMatchPointData

`Gallop.MsgPack.Formatters.AddMatchPointDataFormatter$Deserialize @0x5247128` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | add_match_point_total |
| 1 | add_match_point_base |
| 2 | add_match_point_match_bonus_skill |
| 3 | point_detail_array |

读类型：int32, nested

## AddedGachaStockInfo

`Gallop.MsgPack.Formatters.AddedGachaStockInfoFormatter$Deserialize @0x5247a54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gacha_stock_id |
| 1 | remain_stock_count |
| 2 | expiration_time |

读类型：int32, nested

## InviteHistory

`Gallop.MsgPack.Formatters.InviteHistoryFormatter$Deserialize @0x5283708` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | circle_id |
| 1 | room_id |
| 2 | viewer_id |
| 3 | race_type |
| 4 | create_time |

读类型：int32, nested, int64

## ItemCheckAnivShopRequest

`Gallop.MsgPack.Formatters.ItemCheckAnivShopRequestFormatter$Deserialize @0x52856c4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ItemCheckAnivShopResponse

`Gallop.MsgPack.Formatters.ItemCheckAnivShopResponseFormatter$Deserialize @0x5286904` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ItemCheckAnivShopResponse_CommonResponse

`Gallop.MsgPack.Formatters.ItemCheckAnivShopResponse_CommonResponseFormatter$Deserialize @0x5286ef4` | 模式：Map | key 数：0

## ItemCheckAnivShopTask

`Gallop.ItemCheckAnivShopTask$Deserialize @0x5287a1c` | 模式：? | key 数：0

## ItemExchangeAddFrameRequest

`Gallop.MsgPack.Formatters.ItemExchangeAddFrameRequestFormatter$Deserialize @0x52899bc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | exchange_id |
| 1 | count |
| 2 | current_num |
| 3 | get_list_time |

读类型：int32, nested, int64

## ItemExchangeAddFrameResponse

`Gallop.MsgPack.Formatters.ItemExchangeAddFrameResponseFormatter$Deserialize @0x528adac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## ItemExchangeAddFrameResponse_CommonResponse

`Gallop.MsgPack.Formatters.ItemExchangeAddFrameResponse_CommonResponseFormatter$Deserialize @0x528b6ac` | 模式：? | key 数：0

## ItemExchangeAddFrameTask

`Gallop.ItemExchangeAddFrameTask$Deserialize @0x528c390` | 模式：? | key 数：1

## ItemExchangeLimit

`Gallop.MsgPack.Formatters.ItemExchangeLimitFormatter$Deserialize @0x528c940` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_exchange_id |
| 1 | exchange_count |

## ItemExchangeMultiRequest

`Gallop.MsgPack.Formatters.ItemExchangeMultiRequestFormatter$Deserialize @0x528e7bc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | exchange_item_info_array |
| 1 | use_item_info_array |
| 2 | get_list_time |

## ItemExchangeMultiResourceRequest

`Gallop.MsgPack.Formatters.ItemExchangeMultiResourceRequestFormatter$Deserialize @0x5291484` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | exchange_item_info_array |
| 1 | use_item_info_array |
| 2 | get_list_time |

读类型：nested, int64, int32

## DailyLegendRaceData

`Gallop.MsgPack.Formatters.DailyLegendRaceDataFormatter$Deserialize @0x52b86a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | daily_legend_race_id |
| 1 | is_cleared |
| 2 | is_played |
| 3 | boss_data |

读类型：int32, nested

## DailyLegendRaceGetRewardListRequest

`Gallop.MsgPack.Formatters.DailyLegendRaceGetRewardListRequestFormatter$Deserialize @0x52ba3a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | daily_legend_race_id |

读类型：int32, nested, int64

## DailyLegendRaceGetRewardListResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceGetRewardListResponseFormatter$Deserialize @0x52bb62c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## DailyLegendRaceGetRewardListResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceGetRewardListResponse_CommonResponseFormatter$Deserialize @0x52bbdc8` | 模式：? | key 数：2

## DailyLegendRaceGetRewardListTask

`Gallop.DailyLegendRaceGetRewardListTask$Deserialize @0x52bc9e0` | 模式：? | key 数：0

## DailyLegendRaceIndexRequest

`Gallop.MsgPack.Formatters.DailyLegendRaceIndexRequestFormatter$Deserialize @0x52be370` | 模式：? | key 数：0

## PresentReceiveOption

`Gallop.MsgPack.Formatters.PresentReceiveOptionFormatter$Deserialize @0x52bf44c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_favorite_flag |

读类型：nested

## PresentReceiveRequest

`Gallop.MsgPack.Formatters.PresentReceiveRequestFormatter$Deserialize @0x52c106c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | present_id |

读类型：int64, nested, int32

## PresentReceiveResponse

`Gallop.MsgPack.Formatters.PresentReceiveResponseFormatter$Deserialize @0x52c2324` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PresentReceiveResponse_CommonResponse

`Gallop.MsgPack.Formatters.PresentReceiveResponse_CommonResponseFormatter$Deserialize @0x52c2dbc` | 模式：Map | key 数：0

读类型：nested, int32, bool

## PresentReceiveTask

`Gallop.PresentReceiveTask$Deserialize @0x52c3b50` | 模式：? | key 数：2

## PresetEntryChara

`Gallop.MsgPack.Formatters.PresetEntryCharaFormatter$Deserialize @0x52c4278` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | entry_id |
| 2 | trained_chara_id |
| 3 | running_style |

读类型：int64, int32

## PresetInfo

`Gallop.MsgPack.Formatters.PresetInfoFormatter$Deserialize @0x52c4bc8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | preset_id |
| 1 | name |
| 2 | preset_chara_array |

读类型：int32, nested

## ProductOpenDataForDisplay

`Gallop.MsgPack.Formatters.ProductOpenDataForDisplayFormatter$Deserialize @0x52c530c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | product_master_id |

读类型：int32

## ProductOpenDataForRegist

`Gallop.MsgPack.Formatters.ProductOpenDataForRegistFormatter$Deserialize @0x52c58a0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | product_master_id |

读类型：int32, nested

## ProductOpenInfo

`Gallop.MsgPack.Formatters.ProductOpenInfoFormatter$Deserialize @0x52c6048` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | product_master_id_array |
| 1 | purchase_limit_time |

读类型：nested

## MapEventEndingReadRequest

`Gallop.MsgPack.Formatters.MapEventEndingReadRequestFormatter$Deserialize @0x52e1e3c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## MapEventEndingReadResponse

`Gallop.MsgPack.Formatters.MapEventEndingReadResponseFormatter$Deserialize @0x52e307c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## MapEventEndingReadResponse_CommonResponse

`Gallop.MsgPack.Formatters.MapEventEndingReadResponse_CommonResponseFormatter$Deserialize @0x52e366c` | 模式：Map | key 数：0

## MapEventEndingReadTask

`Gallop.MapEventEndingReadTask$Deserialize @0x52e4194` | 模式：? | key 数：0

## MapEventFlavorTextReadRequest

`Gallop.MsgPack.Formatters.MapEventFlavorTextReadRequestFormatter$Deserialize @0x52e5c3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | flavor_text_id |

读类型：int32, nested, int64

## MapEventFlavorTextReadResponse

`Gallop.MsgPack.Formatters.MapEventFlavorTextReadResponseFormatter$Deserialize @0x52e6ec4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## MapEventFlavorTextReadResponse_CommonResponse

`Gallop.MsgPack.Formatters.MapEventFlavorTextReadResponse_CommonResponseFormatter$Deserialize @0x52e74b4` | 模式：Map | key 数：0

## MapEventFlavorTextReadTask

`Gallop.MapEventFlavorTextReadTask$Deserialize @0x52e7fdc` | 模式：? | key 数：0

## MapEventIndexRequest

`Gallop.MsgPack.Formatters.MapEventIndexRequestFormatter$Deserialize @0x52e996c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## HeroesCharaRaceHistory

`Gallop.MsgPack.Formatters.HeroesCharaRaceHistoryFormatter$Deserialize @0x52ee054` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | league_rank |
| 1 | race_num |
| 2 | rank |
| 3 | finish_time |
| 4 | frame_order |
| 5 | popularity |
| 6 | race_horse_num |

读类型：int32

## HeroesCharaRaceStats

`Gallop.MsgPack.Formatters.HeroesCharaRaceStatsFormatter$Deserialize @0x52eebf8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | race_history_array |
| 2 | rank_count_1 |
| 3 | rank_count_2 |
| 4 | rank_count_3 |
| 5 | rank_count_unplaced |

读类型：int32, nested

## HeroesEntryChara

`Gallop.MsgPack.Formatters.HeroesEntryCharaFormatter$Deserialize @0x52effc0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | running_style |
| 2 | team_member_id |

读类型：int32

## HeroesFinalCharaResult

`Gallop.MsgPack.Formatters.HeroesFinalCharaResultFormatter$Deserialize @0x52f0998` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | trained_chara_id |
| 2 | frame_order |
| 3 | rank |
| 4 | finish_time |
| 5 | horse_length |

读类型：int64, int32

## HeroesFinalCheckRaceRequest

`Gallop.MsgPack.Formatters.HeroesFinalCheckRaceRequestFormatter$Deserialize @0x52f274c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | group_id |
| 1 | race_num |

读类型：int32, nested, int64

## HeroesFinalCheckRaceResponse

`Gallop.MsgPack.Formatters.HeroesFinalCheckRaceResponseFormatter$Deserialize @0x52f3a04` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesFinalCheckRaceResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesFinalCheckRaceResponse_CommonResponseFormatter$Deserialize @0x52f4304` | 模式：Map | key 数：0

读类型：nested

## HeroesFinalCheckRaceTask

`Gallop.HeroesFinalCheckRaceTask$Deserialize @0x52f4fe8` | 模式：? | key 数：0

## HeroesFinalEditTeamRequest

`Gallop.MsgPack.Formatters.HeroesFinalEditTeamRequestFormatter$Deserialize @0x52f6c3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | entry_chara_array |
| 1 | auto_edit_flag |

读类型：nested, int64, int32

## HeroesFinalEditTeamResponse

`Gallop.MsgPack.Formatters.HeroesFinalEditTeamResponseFormatter$Deserialize @0x52f7fcc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesFinalEditTeamResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesFinalEditTeamResponse_CommonResponseFormatter$Deserialize @0x52f85bc` | 模式：Map | key 数：0

## HeroesFinalEditTeamTask

`Gallop.HeroesFinalEditTeamTask$Deserialize @0x52f90e4` | 模式：? | key 数：0

## HeroesFinalGetRaceListRequest

`Gallop.MsgPack.Formatters.HeroesFinalGetRaceListRequestFormatter$Deserialize @0x52fab18` | 模式：Map | key 数：0

读类型：int64, nested

## HeroesFinalGetRaceListResponse

`Gallop.MsgPack.Formatters.HeroesFinalGetRaceListResponseFormatter$Deserialize @0x52fbd58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesFinalGetRaceListResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesFinalGetRaceListResponse_CommonResponseFormatter$Deserialize @0x52fc638` | 模式：Map | key 数：0

读类型：nested

## HeroesFinalGetRaceListTask

`Gallop.HeroesFinalGetRaceListTask$Deserialize @0x52fd304` | 模式：? | key 数：0

## HeroesFinalGetRaceReplayRequest

`Gallop.MsgPack.Formatters.HeroesFinalGetRaceReplayRequestFormatter$Deserialize @0x52fee98` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | next_play_info |

## HeroesFinalGetRaceReplayResponse

`Gallop.MsgPack.Formatters.HeroesFinalGetRaceReplayResponseFormatter$Deserialize @0x53001dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesFinalGetRaceReplayResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesFinalGetRaceReplayResponse_CommonResponseFormatter$Deserialize @0x5300a3c` | 模式：Map | key 数：0

读类型：int32, nested

## HeroesFinalGetRaceReplayTask

`Gallop.HeroesFinalGetRaceReplayTask$Deserialize @0x5301698` | 模式：? | key 数：0

## HeroesFinalGetUmaineRequest

`Gallop.MsgPack.Formatters.HeroesFinalGetUmaineRequestFormatter$Deserialize @0x5303028` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RoomMatchRaceStartResponse

`Gallop.MsgPack.Formatters.RoomMatchRaceStartResponseFormatter$Deserialize @0x5305270` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchRaceStartResponse_CommonResponseFormatter$Deserialize @0x5306078` | 模式：Map | key 数：0

读类型：nested, int32

## RoomMatchRaceStartTask

`Gallop.RoomMatchRaceStartTask$Deserialize @0x5307028` | 模式：? | key 数：2

读类型：nested

## RoomMatchRestrictCharaInfo

`Gallop.MsgPack.Formatters.RoomMatchRestrictCharaInfoFormatter$Deserialize @0x5307688` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | dress_id_array |

读类型：int32, nested

## RoomMatchRoomDetailRequest

`Gallop.MsgPack.Formatters.RoomMatchRoomDetailRequestFormatter$Deserialize @0x53092f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |

读类型：int32, nested, int64

## RoomMatchRoomDetailResponse

`Gallop.MsgPack.Formatters.RoomMatchRoomDetailResponseFormatter$Deserialize @0x530a57c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchRoomDetailResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchRoomDetailResponse_CommonResponseFormatter$Deserialize @0x530ae7c` | 模式：Map | key 数：0

## RoomMatchRoomDetailTask

`Gallop.RoomMatchRoomDetailTask$Deserialize @0x530bb60` | 模式：? | key 数：0

## RoomMatchRoomInfo

`Gallop.MsgPack.Formatters.RoomMatchRoomInfoFormatter$Deserialize @0x530d26c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |
| 1 | host_viewer_id |
| 2 | race_instance_id |
| 3 | room_name |
| 4 | message |
| 5 | season |
| 6 | weather |
| 7 | ground_condition |
| 8 | motivation |
| 9 | entry_num |
| 10 | current_entry_num |
| 11 | private_entry_type |
| 12 | private_entry_num |
| 13 | private_current_entry_num |
| 14 | is_allow_watching |
| 15 | trained_chara_restriction |
| 16 | restriction_type |
| 17 | start_time |
| 18 | status |
| 19 | is_allow_display |
| 20 | private_entry_status |
| 21 | restrict_chara_info_array |

## RoomMatchRoomListRequest

`Gallop.MsgPack.Formatters.RoomMatchRoomListRequestFormatter$Deserialize @0x530f4e4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RoomMatchRoomListResponse

`Gallop.MsgPack.Formatters.RoomMatchRoomListResponseFormatter$Deserialize @0x5310724` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchRoomListResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchRoomListResponse_CommonResponseFormatter$Deserialize @0x53110e4` | 模式：Map | key 数：0

读类型：nested, int32

## RoomMatchRoomListTask

`Gallop.RoomMatchRoomListTask$Deserialize @0x5311e18` | 模式：? | key 数：0

## RoomMatchRoomSearchRequest

`Gallop.MsgPack.Formatters.RoomMatchRoomSearchRequestFormatter$Deserialize @0x531390c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |

读类型：int32, nested, int64

## RoomMatchRoomSearchResponse

`Gallop.MsgPack.Formatters.RoomMatchRoomSearchResponseFormatter$Deserialize @0x5314b94` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchRoomSearchResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchRoomSearchResponse_CommonResponseFormatter$Deserialize @0x5315554` | 模式：Map | key 数：0

读类型：nested, int32

## RoomMatchRoomSearchTask

`Gallop.RoomMatchRoomSearchTask$Deserialize @0x5316288` | 模式：? | key 数：0

## RoomMatchSavedRoomInfo

`Gallop.MsgPack.Formatters.RoomMatchSavedRoomInfoFormatter$Deserialize @0x5317a54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | saved_room_id |
| 1 | register_id |
| 2 | host_viewer_id |
| 3 | race_instance_id |
| 4 | room_name |
| 5 | message |
| 6 | season |
| 7 | weather |
| 8 | ground_condition |
| 9 | motivation |
| 10 | entry_num |
| 11 | current_entry_num |
| 12 | private_entry_type |
| 13 | private_entry_num |
| 14 | private_current_entry_num |
| 15 | is_allow_watching |
| 16 | trained_chara_restriction |
| 17 | restriction_type |
| 18 | start_time |
| 19 | random_seed |
| 20 | favorite_flag |
| 21 | own_join_type |
| 22 | restrict_chara_info_array |

读类型：int32, nested, int64, uint64

## RoomMatchTrainedChara

`Gallop.MsgPack.Formatters.RoomMatchTrainedCharaFormatter$Deserialize @0x531e11c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | trained_chara_id |
| 2 | owner_viewer_id |
| 3 | use_type |
| 4 | card_id |
| 5 | name |
| 6 | stamina |
| 7 | speed |
| 8 | power |
| 9 | guts |
| 10 | wiz |
| 11 | fans |
| 12 | rank_score |
| 13 | rank |
| 14 | proper_distance_short |
| 15 | proper_distance_mile |
| 16 | proper_distance_middle |
| 17 | proper_distance_long |
| 18 | proper_running_style_nige |
| 19 | proper_running_style_senko |
| 20 | proper_running_style_sashi |
| 21 | proper_running_style_oikomi |
| 22 | proper_ground_turf |
| 23 | proper_ground_dirt |
| 24 | succession_num |
| 25 | is_locked |
| 26 | rarity |
| 27 | talent_level |
| 28 | chara_grade |
| 29 | running_style |
| 30 | nickname_id |
| 31 | wins |
| 32 | skill_array |
| 33 | support_card_list |
| 34 | is_saved |
| 35 | race_result_list |
| 36 | win_saddle_id_array |
| 37 | nickname_id_array |
| 38 | factor_info_array |
| 39 | factor_extend_array |
| 40 | succession_chara_array |
| 41 | scenario_id |
| 42 | scenario_data_array |
| 43 | member_id |
| 44 | join_type |
| 45 | create_time |

## ChallengeMatchRaceEndResponse

`Gallop.MsgPack.Formatters.ChallengeMatchRaceEndResponseFormatter$Deserialize @0x5333c78` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChallengeMatchRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChallengeMatchRaceEndResponse_CommonResponseFormatter$Deserialize @0x5334e60` | 模式：Map | key 数：0

读类型：int32, nested

## ChallengeMatchRaceEndTask

`Gallop.ChallengeMatchRaceEndTask$Deserialize @0x533603c` | 模式：? | key 数：0

## ChallengeMatchRaceEntryRequest

`Gallop.MsgPack.Formatters.ChallengeMatchRaceEntryRequestFormatter$Deserialize @0x5337bf0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | challenge_match_race_id |
| 1 | trained_chara_id |

读类型：int32, nested, int64

## ChallengeMatchRaceEntryResponse

`Gallop.MsgPack.Formatters.ChallengeMatchRaceEntryResponseFormatter$Deserialize @0x5338ea8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChallengeMatchRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChallengeMatchRaceEntryResponse_CommonResponseFormatter$Deserialize @0x5339b70` | 模式：Map | key 数：0

读类型：nested, int32

## ChallengeMatchRaceEntryTask

`Gallop.ChallengeMatchRaceEntryTask$Deserialize @0x533a964` | 模式：? | key 数：0

## ChallengeMatchRaceOpenRequest

`Gallop.MsgPack.Formatters.ChallengeMatchRaceOpenRequestFormatter$Deserialize @0x533e2bc` | 模式：? | key 数：0

## ChallengeMatchRaceOpenResponse

`Gallop.MsgPack.Formatters.ChallengeMatchRaceOpenResponseFormatter$Deserialize @0x533f4fc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChallengeMatchRaceOpenResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChallengeMatchRaceOpenResponse_CommonResponseFormatter$Deserialize @0x533fe1c` | 模式：Map | key 数：0

读类型：int32, nested

## ChallengeMatchRaceOpenTask

`Gallop.ChallengeMatchRaceOpenTask$Deserialize @0x5340ac4` | 模式：? | key 数：0

## ChallengeMatchRaceRewardLimit

`Gallop.MsgPack.Formatters.ChallengeMatchRaceRewardLimitFormatter$Deserialize @0x5341e38` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_category |
| 1 | item_id |
| 2 | item_num |
| 3 | current_count |
| 4 | limit_count |

读类型：int32

## ChallengeMatchRaceStartRequest

`Gallop.MsgPack.Formatters.ChallengeMatchRaceStartRequestFormatter$Deserialize @0x5343c88` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | challenge_match_race_id |
| 1 | running_style |
| 2 | is_short |

读类型：int32, nested, int64

## ChallengeMatchRaceStartResponse

`Gallop.MsgPack.Formatters.ChallengeMatchRaceStartResponseFormatter$Deserialize @0x5344fd0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChallengeMatchRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChallengeMatchRaceStartResponse_CommonResponseFormatter$Deserialize @0x53458f0` | 模式：Map | key 数：0

读类型：nested, int32

## ChallengeMatchRaceStartTask

`Gallop.ChallengeMatchRaceStartTask$Deserialize @0x5346598` | 模式：? | key 数：0

## ChallengeMatchReflectItemEffectRequest

`Gallop.MsgPack.Formatters.ChallengeMatchReflectItemEffectRequestFormatter$Deserialize @0x53481ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | challenge_match_race_id |
| 1 | item_id_array |

读类型：int32, nested, int64

## ChallengeMatchReflectItemEffectResponse

`Gallop.MsgPack.Formatters.ChallengeMatchReflectItemEffectResponseFormatter$Deserialize @0x5349540` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChallengeMatchReflectItemEffectResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChallengeMatchReflectItemEffectResponse_CommonResponseFormatter$Deserialize @0x534a1d0` | 模式：Map | key 数：0

读类型：nested, int32

## ChallengeMatchReflectItemEffectTask

`Gallop.ChallengeMatchReflectItemEffectTask$Deserialize @0x534b060` | 模式：? | key 数：0

## ChallengeMatchResetRequest

`Gallop.MsgPack.Formatters.ChallengeMatchResetRequestFormatter$Deserialize @0x534cab0` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | challenge_match_race_id |

## JukeboxChangeUserRequestResponse

`Gallop.MsgPack.Formatters.JukeboxChangeUserRequestResponseFormatter$Deserialize @0x534dd38` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | data |

## JukeboxChangeUserRequestResponse_CommonResponse

`Gallop.MsgPack.Formatters.JukeboxChangeUserRequestResponse_CommonResponseFormatter$Deserialize @0x534e328` | 模式：? | key 数：1

## JukeboxChangeUserRequestTask

`Gallop.JukeboxChangeUserRequestTask$Deserialize @0x534eef8` | 模式：? | key 数：0

## JukeboxDrawRandomRequestRequest

`Gallop.MsgPack.Formatters.JukeboxDrawRandomRequestRequestFormatter$Deserialize @0x535092c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## JukeboxDrawRandomRequestResponse

`Gallop.MsgPack.Formatters.JukeboxDrawRandomRequestResponseFormatter$Deserialize @0x5351b6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## JukeboxDrawRandomRequestResponse_CommonResponse

`Gallop.MsgPack.Formatters.JukeboxDrawRandomRequestResponse_CommonResponseFormatter$Deserialize @0x53525cc` | 模式：Map | key 数：0

读类型：nested

## JukeboxDrawRandomRequestTask

`Gallop.JukeboxDrawRandomRequestTask$Deserialize @0x5353388` | 模式：? | key 数：0

## JukeboxExecLikeRequest

`Gallop.MsgPack.Formatters.JukeboxExecLikeRequestFormatter$Deserialize @0x53554d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | request_viewer_id |
| 1 | request_id |

读类型：uint64, nested, int64, int32

## JukeboxExecLikeResponse

`Gallop.MsgPack.Formatters.JukeboxExecLikeResponseFormatter$Deserialize @0x53567e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## JukeboxExecLikeResponse_CommonResponse

`Gallop.MsgPack.Formatters.JukeboxExecLikeResponse_CommonResponseFormatter$Deserialize @0x5356dd4` | 模式：Map | key 数：0

## JukeboxExecLikeTask

`Gallop.JukeboxExecLikeTask$Deserialize @0x53578fc` | 模式：? | key 数：0

## JukeboxHistoryRequest

`Gallop.MsgPack.Formatters.JukeboxHistoryRequestFormatter$Deserialize @0x5359330` | 模式：Map | key 数：0

读类型：int64, nested, int32

## JukeboxHistoryResponse

`Gallop.MsgPack.Formatters.JukeboxHistoryResponseFormatter$Deserialize @0x535a570` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## JukeboxHistoryResponse_CommonResponse

`Gallop.MsgPack.Formatters.JukeboxHistoryResponse_CommonResponseFormatter$Deserialize @0x535b128` | 模式：? | key 数：0

## JukeboxHistoryTask

`Gallop.JukeboxHistoryTask$Deserialize @0x535bfa4` | 模式：? | key 数：0

## JukeboxIndexRequest

`Gallop.MsgPack.Formatters.JukeboxIndexRequestFormatter$Deserialize @0x53612d4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## JukeboxIndexResponse

`Gallop.MsgPack.Formatters.JukeboxIndexResponseFormatter$Deserialize @0x5362514` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## JukeboxIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.JukeboxIndexResponse_CommonResponseFormatter$Deserialize @0x5362f8c` | 模式：Map | key 数：0

读类型：nested, int32, bool

## JukeboxIndexTask

`Gallop.JukeboxIndexTask$Deserialize @0x5363d5c` | 模式：? | key 数：2

## JukeboxInfo

`Gallop.MsgPack.Formatters.JukeboxInfoFormatter$Deserialize @0x5364604` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | play_music_flag |
| 1 | random_request_flag |
| 2 | user_request_flag |
| 3 | next_random_request_time |
| 4 | music_size |

读类型：int32, nested

## GetTeamRecordRequest

`Gallop.MsgPack.Formatters.GetTeamRecordRequestFormatter$Deserialize @0x537e848` | 模式：Map | key 数：0

读类型：int64, nested, int32

## GetTeamRecordResponse

`Gallop.MsgPack.Formatters.GetTeamRecordResponseFormatter$Deserialize @0x537fa88` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## GetTeamRecordResponse_CommonResponse

`Gallop.MsgPack.Formatters.GetTeamRecordResponse_CommonResponseFormatter$Deserialize @0x5380078` | 模式：Map | key 数：0

## GetTeamRecordTask

`Gallop.GetTeamRecordTask$Deserialize @0x5380ba0` | 模式：? | key 数：0

## GetTrophyDetailRequest

`Gallop.MsgPack.Formatters.GetTrophyDetailRequestFormatter$Deserialize @0x5382694` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trophy_id |

读类型：int32, nested, int64

## GetTrophyDetailResponse

`Gallop.MsgPack.Formatters.GetTrophyDetailResponseFormatter$Deserialize @0x538391c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## GetTrophyDetailResponse_CommonResponse

`Gallop.MsgPack.Formatters.GetTrophyDetailResponse_CommonResponseFormatter$Deserialize @0x53840b8` | 模式：Map | key 数：0

读类型：nested

## GetTrophyDetailTask

`Gallop.GetTrophyDetailTask$Deserialize @0x5384cd0` | 模式：? | key 数：0

## GetTrophyInfoRequest

`Gallop.MsgPack.Formatters.GetTrophyInfoRequestFormatter$Deserialize @0x5386704` | 模式：Map | key 数：0

读类型：int64, nested, int32

## GetTrophyInfoResponse

`Gallop.MsgPack.Formatters.GetTrophyInfoResponseFormatter$Deserialize @0x5387944` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## GetTrophyInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.GetTrophyInfoResponse_CommonResponseFormatter$Deserialize @0x53881a4` | 模式：Map | key 数：0

读类型：int64, nested

## GetTrophyInfoTask

`Gallop.GetTrophyInfoTask$Deserialize @0x5388dfc` | 模式：? | key 数：1

## CircleItemDonate

`Gallop.MsgPack.Formatters.CircleItemDonateFormatter$Deserialize @0x538d7e0` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | donate_id |
| 1 | request_id |
| 2 | viewer_id |
| 3 | item_num |
| 4 | state |
| 5 | create_time |

## CircleItemRequestDonateMultipleRequest

`Gallop.MsgPack.Formatters.CircleItemRequestDonateMultipleRequestFormatter$Deserialize @0x538f76c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | request_id_array |
| 1 | client_item_data_array |

读类型：nested, int64

## CircleItemRequestDonateMultipleResponse

`Gallop.MsgPack.Formatters.CircleItemRequestDonateMultipleResponseFormatter$Deserialize @0x5390b78` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleItemRequestDonateMultipleResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleItemRequestDonateMultipleResponse_CommonResponseFormatter$Deserialize @0x5391690` | 模式：Map | key 数：0

读类型：nested, int32

## CircleItemRequestDonateMultipleTask

`Gallop.CircleItemRequestDonateMultipleTask$Deserialize @0x53924a0` | 模式：? | key 数：0

## CircleItemRequestDonateRequest

`Gallop.MsgPack.Formatters.CircleItemRequestDonateRequestFormatter$Deserialize @0x5394128` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | request_id |
| 1 | item_num |
| 2 | client_own_num |

读类型：int64, nested, int32

## CircleItemRequestDonateResponse

`Gallop.MsgPack.Formatters.CircleItemRequestDonateResponseFormatter$Deserialize @0x5395460` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleItemRequestDonateResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleItemRequestDonateResponse_CommonResponseFormatter$Deserialize @0x5395e20` | 模式：Map | key 数：0

读类型：nested, int32

## CircleItemRequestDonateTask

`Gallop.CircleItemRequestDonateTask$Deserialize @0x5396b58` | 模式：? | key 数：2

## CircleItemRequest

`Gallop.MsgPack.Formatters.CircleItemRequestFormatter$Deserialize @0x53973f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | TOGGLE_INFO_DIC |

读类型：int64, int32, nested

## CircleItemRequestGetRequestDataRequest

`Gallop.MsgPack.Formatters.CircleItemRequestGetRequestDataRequestFormatter$Deserialize @0x5399074` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CircleItemRequestGetRequestDataResponse

`Gallop.MsgPack.Formatters.CircleItemRequestGetRequestDataResponseFormatter$Deserialize @0x539a2b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleItemRequestGetRequestDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleItemRequestGetRequestDataResponse_CommonResponseFormatter$Deserialize @0x539abb4` | 模式：Map | key 数：0

读类型：nested

## CircleItemRequestGetRequestDataTask

`Gallop.CircleItemRequestGetRequestDataTask$Deserialize @0x539b898` | 模式：? | key 数：2

## CircleItemRequestReceiveRequest

`Gallop.MsgPack.Formatters.CircleItemRequestReceiveRequestFormatter$Deserialize @0x539e89c` | 模式：? | key 数：0

## CircleItemRequestReceiveResponse

`Gallop.MsgPack.Formatters.CircleItemRequestReceiveResponseFormatter$Deserialize @0x539fadc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleItemRequestReceiveResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleItemRequestReceiveResponse_CommonResponseFormatter$Deserialize @0x53a053c` | 模式：Map | key 数：0

读类型：nested

## CircleItemRequestReceiveTask

`Gallop.CircleItemRequestReceiveTask$Deserialize @0x53a12f8` | 模式：? | key 数：0

## CircleListRequest

`Gallop.MsgPack.Formatters.CircleListRequestFormatter$Deserialize @0x53a4a70` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ChampionsRaceEndResponse

`Gallop.MsgPack.Formatters.ChampionsRaceEndResponseFormatter$Deserialize @0x53ca528` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsRaceEndResponse_CommonResponseFormatter$Deserialize @0x53cacc8` | 模式：Map | key 数：0

读类型：int32

## ChampionsRaceEndTask

`Gallop.ChampionsRaceEndTask$Deserialize @0x53cb93c` | 模式：? | key 数：2

## ChampionsRaceEntryRequest

`Gallop.MsgPack.Formatters.ChampionsRaceEntryRequestFormatter$Deserialize @0x53cd430` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | start_time |

## ChampionsRaceEntryResponse

`Gallop.MsgPack.Formatters.ChampionsRaceEntryResponseFormatter$Deserialize @0x53ce6e8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## ChampionsRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsRaceEntryResponse_CommonResponseFormatter$Deserialize @0x53cf0a8` | 模式：Map | key 数：0

读类型：nested, int32

## ChampionsRaceEntryTask

`Gallop.ChampionsRaceEntryTask$Deserialize @0x53cfddc` | 模式：? | key 数：2

## ChampionsRaceHistoryCharaResultInfo

`Gallop.MsgPack.Formatters.ChampionsRaceHistoryCharaResultInfoFormatter$Deserialize @0x53d08b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | team_id |
| 2 | team_member_id |
| 3 | card_id |
| 4 | rarity |
| 5 | final_grade |
| 6 | talent_level |
| 7 | race_cloth_id |
| 8 | rank |

读类型：int64, int32

## ChampionsRaceHistoryInfo

`Gallop.MsgPack.Formatters.ChampionsRaceHistoryInfoFormatter$Deserialize @0x53d1350` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |
| 1 | room_info |
| 2 | race_history_chara_result_array |

读类型：int32, nested

## ChampionsRaceResult

`Gallop.MsgPack.Formatters.ChampionsRaceResultFormatter$Deserialize @0x53d259c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |
| 1 | result |
| 2 | user_rank |

读类型：int32

## ChampionsRaceStartRequest

`Gallop.MsgPack.Formatters.ChampionsRaceStartRequestFormatter$Deserialize @0x53d52b8` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ChampionsRaceStartResponse

`Gallop.MsgPack.Formatters.ChampionsRaceStartResponseFormatter$Deserialize @0x53d64f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsRaceStartResponse_CommonResponseFormatter$Deserialize @0x53d70b0` | 模式：Map | key 数：0

读类型：nested

## ChampionsRaceStartTask

`Gallop.ChampionsRaceStartTask$Deserialize @0x53d7f2c` | 模式：? | key 数：2

## ChampionsRankingEntryCharaInfo

`Gallop.MsgPack.Formatters.ChampionsRankingEntryCharaInfoFormatter$Deserialize @0x53d8a04` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | trained_chara_id |
| 2 | team_member_id |
| 3 | card_id |
| 4 | final_grade |
| 5 | rarity |
| 6 | talent_level |
| 7 | race_cloth_id |
| 8 | running_style |

读类型：int64, int32

## ChampionsRankingInfo

`Gallop.MsgPack.Formatters.ChampionsRankingInfoFormatter$Deserialize @0x53d93f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | last_round_id |
| 2 | rank |
| 3 | is_same_final |

读类型：int64, int32

## ChampionsRankingUserInfo

`Gallop.MsgPack.Formatters.ChampionsRankingUserInfoFormatter$Deserialize @0x53da4a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | name |
| 2 | honor_data |
| 3 | leader_chara_id |
| 4 | leader_chara_dress_id |

读类型：int64, int32, nested

## ChampionsRewardInfo

`Gallop.MsgPack.Formatters.ChampionsRewardInfoFormatter$Deserialize @0x53db00c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | Category |
| 1 | Num |
| 2 | Id |

## ChampionsRoomInfo

`Gallop.MsgPack.Formatters.ChampionsRoomInfoFormatter$Deserialize @0x53ddbd0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |
| 1 | user_entry_num |
| 2 | race_start_time |
| 3 | race_instance_id |
| 4 | season |
| 5 | weather |
| 6 | ground_condition |
| 7 | random_seed |
| 8 | race_scenario |

## ChampionsRoomUser

`Gallop.MsgPack.Formatters.ChampionsRoomUserFormatter$Deserialize @0x53dea34` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | room_id |
| 1 | viewer_id |
| 2 | name |
| 3 | honor_data |
| 4 | team_id |
| 5 | entry_chara_array |

## ChampionsRoundEndRequest

`Gallop.MsgPack.Formatters.ChampionsRoundEndRequestFormatter$Deserialize @0x53e082c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_present |

读类型：int32, nested, int64

## ChampionsRoundEndResponse

`Gallop.MsgPack.Formatters.ChampionsRoundEndResponseFormatter$Deserialize @0x53e1ab4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ItemManualCloseRequest

`Gallop.MsgPack.Formatters.ItemManualCloseRequestFormatter$Deserialize @0x53f80f4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ItemManualCloseResponse

`Gallop.MsgPack.Formatters.ItemManualCloseResponseFormatter$Deserialize @0x53f9334` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ItemManualCloseResponse_CommonResponse

`Gallop.MsgPack.Formatters.ItemManualCloseResponse_CommonResponseFormatter$Deserialize @0x53f9ad0` | 模式：Map | key 数：0

读类型：nested

## ItemManualCloseTask

`Gallop.ItemManualCloseTask$Deserialize @0x53fa6e8` | 模式：? | key 数：0

## ItemSellRequest

`Gallop.MsgPack.Formatters.ItemSellRequestFormatter$Deserialize @0x53fc3b0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |
| 1 | count |
| 2 | client_own_num |

读类型：int32, nested, int64

## ItemSellResponse

`Gallop.MsgPack.Formatters.ItemSellResponseFormatter$Deserialize @0x53fd6f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ItemSellResponse_CommonResponse

`Gallop.MsgPack.Formatters.ItemSellResponse_CommonResponseFormatter$Deserialize @0x53fdff8` | 模式：Map | key 数：0

读类型：nested

## ItemSellTask

`Gallop.ItemSellTask$Deserialize @0x53fecdc` | 模式：? | key 数：0

## ItemShowExchangeRequest

`Gallop.MsgPack.Formatters.ItemShowExchangeRequestFormatter$Deserialize @0x54007d0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_not_update |

读类型：int32, nested, int64

## ItemShowExchangeResponse

`Gallop.MsgPack.Formatters.ItemShowExchangeResponseFormatter$Deserialize @0x5401ae8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ItemShowExchangeResponse_CommonResponse

`Gallop.MsgPack.Formatters.ItemShowExchangeResponse_CommonResponseFormatter$Deserialize @0x5402b60` | 模式：Map | key 数：0

读类型：nested, int32

## ItemShowExchangeTask

`Gallop.ItemShowExchangeTask$Deserialize @0x5403c64` | 模式：? | key 数：0

## ItemUseRecoveryItemRequest

`Gallop.MsgPack.Formatters.ItemUseRecoveryItemRequestFormatter$Deserialize @0x54058ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |
| 1 | client_own_num |
| 2 | item_num |

读类型：int32, nested, int64

## ItemUseRecoveryItemResponse

`Gallop.MsgPack.Formatters.ItemUseRecoveryItemResponseFormatter$Deserialize @0x5406c34` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ItemUseRecoveryItemResponse_CommonResponse

`Gallop.MsgPack.Formatters.ItemUseRecoveryItemResponse_CommonResponseFormatter$Deserialize @0x5407534` | 模式：Map | key 数：0

读类型：nested

## ItemUseRecoveryItemTask

`Gallop.ItemUseRecoveryItemTask$Deserialize @0x5408218` | 模式：? | key 数：0

## SingleModeSportChangeRunningStyleRequest

`Gallop.MsgPack.Formatters.SingleModeSportChangeRunningStyleRequestFormatter$Deserialize @0x5411f20` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | running_style |
| 2 | current_turn |

读类型：int32, nested, int64

## SingleModeSportChangeRunningStyleResponse

`Gallop.MsgPack.Formatters.SingleModeSportChangeRunningStyleResponseFormatter$Deserialize @0x5413268` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportChangeRunningStyleResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportChangeRunningStyleResponse_CommonResponseFormatter$Deserialize @0x5413858` | 模式：Map | key 数：0

## SingleModeSportChangeRunningStyleTask

`Gallop.SingleModeSportChangeRunningStyleTask$Deserialize @0x5414380` | 模式：? | key 数：0

## SingleModeSportChangeShortCutRequest

`Gallop.MsgPack.Formatters.SingleModeSportChangeShortCutRequestFormatter$Deserialize @0x5416008` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | short_cut_state |
| 1 | current_turn |
| 2 | is_non_short_cut_unchecked_event |

读类型：int32, nested, int64

## SingleModeSportChangeShortCutResponse

`Gallop.MsgPack.Formatters.SingleModeSportChangeShortCutResponseFormatter$Deserialize @0x5417350` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportChangeShortCutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportChangeShortCutResponse_CommonResponseFormatter$Deserialize @0x5417db0` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportChangeShortCutTask

`Gallop.SingleModeSportChangeShortCutTask$Deserialize @0x5418b6c` | 模式：? | key 数：0

## SingleModeSportCheckEventRequest

`Gallop.MsgPack.Formatters.SingleModeSportCheckEventRequestFormatter$Deserialize @0x541a8b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | chara_id |
| 2 | choice_number |
| 3 | current_turn |

读类型：int32, nested, int64

## SingleModeSportCheckEventResponse

`Gallop.MsgPack.Formatters.SingleModeSportCheckEventResponseFormatter$Deserialize @0x541bc28` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeSportCheckEventResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportCheckEventResponse_CommonResponseFormatter$Deserialize @0x541d030` | 模式：? | key 数：0

## SingleModeSportCheckEventTask

`Gallop.SingleModeSportCheckEventTask$Deserialize @0x541e314` | 模式：? | key 数：0

## SingleModeSportCommandInfo

`Gallop.MsgPack.Formatters.SingleModeSportCommandInfoFormatter$Deserialize @0x541eb9c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | params_inc_dec_info_array |
| 3 | gain_sport_rank_array |

## SingleModeSportCompetitionLiveRequest

`Gallop.MsgPack.Formatters.SingleModeSportCompetitionLiveRequestFormatter$Deserialize @0x54217e0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeSportCompetitionLiveResponse

`Gallop.MsgPack.Formatters.SingleModeSportCompetitionLiveResponseFormatter$Deserialize @0x5422a68` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportCompetitionLiveResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportCompetitionLiveResponse_CommonResponseFormatter$Deserialize @0x5423780` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportCompetitionLiveTask

`Gallop.SingleModeSportCompetitionLiveTask$Deserialize @0x54246d4` | 模式：? | key 数：0

## SingleModeSportCompetitionRequest

`Gallop.MsgPack.Formatters.SingleModeSportCompetitionRequestFormatter$Deserialize @0x54261c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeSportCompetitionResponse

`Gallop.MsgPack.Formatters.SingleModeSportCompetitionResponseFormatter$Deserialize @0x5427450` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportCompetitionResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportCompetitionResponse_CommonResponseFormatter$Deserialize @0x5427eb0` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportCompetitionResult

`Gallop.MsgPack.Formatters.SingleModeSportCompetitionResultFormatter$Deserialize @0x54289e8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | compe_type |
| 1 | result_state |
| 2 | win_command_id_array |
| 3 | prize_command_id_array |

读类型：int32, nested

## SingleModeSportCompetitionTask

`Gallop.SingleModeSportCompetitionTask$Deserialize @0x5429748` | 模式：? | key 数：0

## SingleModeSportContinueRequest

`Gallop.MsgPack.Formatters.SingleModeSportContinueRequestFormatter$Deserialize @0x542b258` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | continue_type |
| 1 | current_turn |

## ArcEvaluationInfo

`Gallop.MsgPack.Formatters.ArcEvaluationInfoFormatter$Deserialize @0x5450d68` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_id |
| 1 | chara_id |

读类型：int32

## ArcPotential

`Gallop.MsgPack.Formatters.ArcPotentialFormatter$Deserialize @0x5451568` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | potential_id |
| 1 | level |
| 2 | progress_array |

读类型：int32, nested

## ArcRivalPotential

`Gallop.MsgPack.Formatters.ArcRivalPotentialFormatter$Deserialize @0x5451cd4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | potential_id |
| 1 | level |

读类型：int32

## ArcSelectionPeff

`Gallop.MsgPack.Formatters.ArcSelectionPeffFormatter$Deserialize @0x5452424` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | effect_num |
| 1 | effect_group_id |
| 2 | effect_value |

读类型：int32

## NoteLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.NoteLoadResponse_CommonResponseFormatter$Deserialize @0x547ea28` | 模式：Map | key 数：0

读类型：nested, int32

## NoteLoadTask

`Gallop.NoteLoadTask$Deserialize @0x547fa9c` | 模式：? | key 数：0

## NoteSaveCharaDataRequest

`Gallop.MsgPack.Formatters.NoteSaveCharaDataRequestFormatter$Deserialize @0x5481724` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | dress_id |
| 2 | mini_dress_id |

读类型：int32, nested, int64

## NoteSaveCharaDataResponse

`Gallop.MsgPack.Formatters.NoteSaveCharaDataResponseFormatter$Deserialize @0x5482a6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## NoteSaveCharaDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.NoteSaveCharaDataResponse_CommonResponseFormatter$Deserialize @0x548305c` | 模式：Map | key 数：0

## NoteSaveCharaDataTask

`Gallop.NoteSaveCharaDataTask$Deserialize @0x5483b84` | 模式：? | key 数：0

## NoteSaveNoteDataRequest

`Gallop.MsgPack.Formatters.NoteSaveNoteDataRequestFormatter$Deserialize @0x54855b8` | 模式：Map | key 数：0

读类型：int64, nested, int32

## NoteSaveNoteDataResponse

`Gallop.MsgPack.Formatters.NoteSaveNoteDataResponseFormatter$Deserialize @0x54867f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## NoteSaveNoteDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.NoteSaveNoteDataResponse_CommonResponseFormatter$Deserialize @0x5486de8` | 模式：Map | key 数：0

## NoteSaveNoteDataTask

`Gallop.NoteSaveNoteDataTask$Deserialize @0x5487910` | 模式：? | key 数：0

## NoteSaveVoiceRequest

`Gallop.MsgPack.Formatters.NoteSaveVoiceRequestFormatter$Deserialize @0x54894a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | add_voice_data_array |

读类型：nested, int64, int32

## NoteSaveVoiceResponse

`Gallop.MsgPack.Formatters.NoteSaveVoiceResponseFormatter$Deserialize @0x548a7e8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## NoteSaveVoiceResponse_CommonResponse

`Gallop.MsgPack.Formatters.NoteSaveVoiceResponse_CommonResponseFormatter$Deserialize @0x548add8` | 模式：Map | key 数：0

## NoteSaveVoiceTask

`Gallop.NoteSaveVoiceTask$Deserialize @0x548b900` | 模式：? | key 数：0

## NoteTrainerNoteRequest

`Gallop.MsgPack.Formatters.NoteTrainerNoteRequestFormatter$Deserialize @0x548d334` | 模式：? | key 数：2

## NoteTrainerNoteResponse

`Gallop.MsgPack.Formatters.NoteTrainerNoteResponseFormatter$Deserialize @0x548e574` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## NoteTrainerNoteResponse_CommonResponse

`Gallop.MsgPack.Formatters.NoteTrainerNoteResponse_CommonResponseFormatter$Deserialize @0x548ee74` | 模式：? | key 数：0

## NoteTrainerNoteTask

`Gallop.NoteTrainerNoteTask$Deserialize @0x548fb58` | 模式：? | key 数：0

## NoteUseGalleryKeyRequest

`Gallop.MsgPack.Formatters.NoteUseGalleryKeyRequestFormatter$Deserialize @0x5491880` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gallery_type |
| 1 | client_own_num |
| 2 | story_id_array |

读类型：int32, nested, int64

## NoteUseGalleryKeyResponse

`Gallop.MsgPack.Formatters.NoteUseGalleryKeyResponseFormatter$Deserialize @0x5492c54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## NoteUseGalleryKeyResponse_CommonResponse

`Gallop.MsgPack.Formatters.NoteUseGalleryKeyResponse_CommonResponseFormatter$Deserialize @0x54936b4` | 模式：Map | key 数：0

读类型：nested

## NoteUseGalleryKeyTask

`Gallop.NoteUseGalleryKeyTask$Deserialize @0x5494470` | 模式：? | key 数：0

## SingleModeSportRaceAnalyzeResponse

`Gallop.MsgPack.Formatters.SingleModeSportRaceAnalyzeResponseFormatter$Deserialize @0x5498bc4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportRaceAnalyzeResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportRaceAnalyzeResponse_CommonResponseFormatter$Deserialize @0x5499360` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportRaceAnalyzeTask

`Gallop.SingleModeSportRaceAnalyzeTask$Deserialize @0x549a020` | 模式：? | key 数：0

## SingleModeSportRaceEndRequest

`Gallop.MsgPack.Formatters.SingleModeSportRaceEndRequestFormatter$Deserialize @0x549bb14` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

## SingleModeSportRaceEndResponse

`Gallop.MsgPack.Formatters.SingleModeSportRaceEndResponseFormatter$Deserialize @0x549cd9c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeSportRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportRaceEndResponse_CommonResponseFormatter$Deserialize @0x549e444` | 模式：? | key 数：0

## SingleModeSportRaceEndTask

`Gallop.SingleModeSportRaceEndTask$Deserialize @0x549f8f0` | 模式：? | key 数：0

## SingleModeSportRaceEntryRequest

`Gallop.MsgPack.Formatters.SingleModeSportRaceEntryRequestFormatter$Deserialize @0x54a14a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeSportRaceEntryResponse

`Gallop.MsgPack.Formatters.SingleModeSportRaceEntryResponseFormatter$Deserialize @0x54a275c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportRaceEntryResponse_CommonResponseFormatter$Deserialize @0x54a3474` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportRaceEntryTask

`Gallop.SingleModeSportRaceEntryTask$Deserialize @0x54a43c8` | 模式：? | key 数：0

## SingleModeSportRaceOutRequest

`Gallop.MsgPack.Formatters.SingleModeSportRaceOutRequestFormatter$Deserialize @0x54a5ebc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeSportRaceOutResponse

`Gallop.MsgPack.Formatters.SingleModeSportRaceOutResponseFormatter$Deserialize @0x54a7144` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportRaceOutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportRaceOutResponse_CommonResponseFormatter$Deserialize @0x54a7cfc` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportRaceOutTask

`Gallop.SingleModeSportRaceOutTask$Deserialize @0x54a8b78` | 模式：? | key 数：0

## SingleModeSportRaceStartRequest

`Gallop.MsgPack.Formatters.SingleModeSportRaceStartRequestFormatter$Deserialize @0x54aa72c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_short |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeSportRaceStartResponse

`Gallop.MsgPack.Formatters.SingleModeSportRaceStartResponseFormatter$Deserialize @0x54ab9e4` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeSportRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportRaceStartResponse_CommonResponseFormatter$Deserialize @0x54ac2e4` | 模式：? | key 数：9

## SingleModeSportRaceStartTask

`Gallop.SingleModeSportRaceStartTask$Deserialize @0x54acfc8` | 模式：? | key 数：0

## SingleModeSportStartRequest

`Gallop.MsgPack.Formatters.SingleModeSportStartRequestFormatter$Deserialize @0x54aef10` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | start_chara |
| 1 | tp_info |
| 2 | current_money |
| 3 | use_tp |
| 4 | current_succession_rank_point |

## SingleModeSportStartResponse

`Gallop.MsgPack.Formatters.SingleModeSportStartResponseFormatter$Deserialize @0x54b03a0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportStartResponse_CommonResponseFormatter$Deserialize @0x54b0ca0` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportStartTask

`Gallop.SingleModeSportStartTask$Deserialize @0x54b1984` | 模式：? | key 数：2

## SingleModeSportTraining

`Gallop.MsgPack.Formatters.SingleModeSportTrainingFormatter$Deserialize @0x54b1ff4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | sport_rank |

读类型：int32

## RatingRaceGetOpponentPlayerResponse

`Gallop.MsgPack.Formatters.RatingRaceGetOpponentPlayerResponseFormatter$Deserialize @0x54f7bec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RatingRaceGetOpponentPlayerResponse_CommonResponse

`Gallop.MsgPack.Formatters.RatingRaceGetOpponentPlayerResponse_CommonResponseFormatter$Deserialize @0x54f8388` | 模式：Map | key 数：0

读类型：nested

## RatingRaceGetOpponentPlayerTask

`Gallop.RatingRaceGetOpponentPlayerTask$Deserialize @0x54f9048` | 模式：? | key 数：0

## RatingRaceGetResultRequest

`Gallop.MsgPack.Formatters.RatingRaceGetResultRequestFormatter$Deserialize @0x54faa7c` | 模式：Map | key 数：0

读类型：int64, nested

## RatingRaceGetResultResponse

`Gallop.MsgPack.Formatters.RatingRaceGetResultResponseFormatter$Deserialize @0x54fbcbc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RatingRaceGetResultResponse_CommonResponse

`Gallop.MsgPack.Formatters.RatingRaceGetResultResponse_CommonResponseFormatter$Deserialize @0x54fc5bc` | 模式：Map | key 数：0

读类型：nested

## RatingRaceGetResultTask

`Gallop.RatingRaceGetResultTask$Deserialize @0x54fd2a0` | 模式：? | key 数：0

## RatingRaceIndexRequest

`Gallop.MsgPack.Formatters.RatingRaceIndexRequestFormatter$Deserialize @0x54ff134` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RatingRaceIndexResponse

`Gallop.MsgPack.Formatters.RatingRaceIndexResponseFormatter$Deserialize @0x5500374` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RatingRaceIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.RatingRaceIndexResponse_CommonResponseFormatter$Deserialize @0x550117c` | 模式：Map | key 数：0

读类型：int32, nested, bool

## RatingRaceIndexTask

`Gallop.RatingRaceIndexTask$Deserialize @0x55020dc` | 模式：? | key 数：2

## RatingRaceLoadInfo

`Gallop.MsgPack.Formatters.RatingRaceLoadInfoFormatter$Deserialize @0x550297c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | rating_race_data_id |
| 1 | rating_race_phase_schedule_id |
| 2 | resume_state |
| 3 | entry_trained_chara_id |
| 4 | rating_race_rp |
| 5 | new_flag |

读类型：int32, bool

## RatingRaceMaxInfoRequest

`Gallop.MsgPack.Formatters.RatingRaceMaxInfoRequestFormatter$Deserialize @0x5505fb8` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RatingRaceMaxInfoResponse

`Gallop.MsgPack.Formatters.RatingRaceMaxInfoResponseFormatter$Deserialize @0x55071f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RatingRaceMaxInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.RatingRaceMaxInfoResponse_CommonResponseFormatter$Deserialize @0x5507994` | 模式：Map | key 数：0

读类型：nested

## RatingRaceMaxInfoTask

`Gallop.RatingRaceMaxInfoTask$Deserialize @0x55085ac` | 模式：? | key 数：0

## RatingRaceOpponentPlayerInfo

`Gallop.MsgPack.Formatters.RatingRaceOpponentPlayerInfoFormatter$Deserialize @0x5509134` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | user_name |
| 2 | trained_chara |
| 3 | rating_rank |
| 4 | attention_type |

读类型：int64, int32, nested

## RatingRaceRaceInfo

`Gallop.MsgPack.Formatters.RatingRaceRaceInfoFormatter$Deserialize @0x550ad2c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | season |
| 1 | weather |
| 2 | ground_condition |
| 3 | race_instance_id |
| 4 | race_horse_data_array |

读类型：int32, nested

## RatingRaceRaceResultInfo

`Gallop.MsgPack.Formatters.RatingRaceRaceResultInfoFormatter$Deserialize @0x550b5f0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_scenario |
| 1 | random_seed |

## RatingRaceRankInfo

`Gallop.MsgPack.Formatters.RatingRaceRankInfoFormatter$Deserialize @0x550bf48` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | category |
| 1 | rating_score |
| 2 | rating_score_max |
| 3 | rating_rank |
| 4 | rating_rank_max |

## RatingRaceRankScoreMaxInfo

`Gallop.MsgPack.Formatters.RatingRaceRankScoreMaxInfoFormatter$Deserialize @0x550c840` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | week |
| 1 | rating_race_rank_info_array |
| 2 | weekend_score |

## RatingRaceReflectItemRequest

`Gallop.MsgPack.Formatters.RatingRaceReflectItemRequestFormatter$Deserialize @0x550e4ec` | 模式：? | key 数：3

| key | 字段名 |
|---|---|
| 0 | item_id_array |

## RatingRaceReflectItemResponse

`Gallop.MsgPack.Formatters.RatingRaceReflectItemResponseFormatter$Deserialize @0x550f830` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RatingRaceReflectItemResponse_CommonResponse

`Gallop.MsgPack.Formatters.RatingRaceReflectItemResponse_CommonResponseFormatter$Deserialize @0x550ffcc` | 模式：Map | key 数：0

读类型：nested

## PreSingleModeFriendSupportCardReloadResponse

`Gallop.MsgPack.Formatters.PreSingleModeFriendSupportCardReloadResponseFormatter$Deserialize @0x5521bac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PreSingleModeFriendSupportCardReloadResponse_CommonResponse

`Gallop.MsgPack.Formatters.PreSingleModeFriendSupportCardReloadResponse_CommonResponseFormatter$Deserialize @0x55224ac` | 模式：Map | key 数：0

读类型：nested

## PreSingleModeFriendSupportCardReloadTask

`Gallop.PreSingleModeFriendSupportCardReloadTask$Deserialize @0x5523238` | 模式：? | key 数：0

## PreSingleModeIndexRequest

`Gallop.MsgPack.Formatters.PreSingleModeIndexRequestFormatter$Deserialize @0x5524c6c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## PreSingleModeIndexResponse

`Gallop.MsgPack.Formatters.PreSingleModeIndexResponseFormatter$Deserialize @0x5525eac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PreSingleModeIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.PreSingleModeIndexResponse_CommonResponseFormatter$Deserialize @0x5526f14` | 模式：Map | key 数：0

读类型：nested, int32

## PreSingleModeIndexTask

`Gallop.PreSingleModeIndexTask$Deserialize @0x5528018` | 模式：? | key 数：2

## PresentData

`Gallop.MsgPack.Formatters.PresentDataFormatter$Deserialize @0x5529078` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | present_id |
| 1 | state |
| 2 | reward_type |
| 3 | reward_id |
| 4 | reward_count |
| 5 | message_id |
| 6 | message_param_value_1 |
| 7 | message_param_value_2 |
| 8 | message_param_value_3 |
| 9 | message_param_value_4 |
| 10 | reward_limit_time |
| 11 | create_time |
| 12 | receive_time |
| 13 | free_message |

读类型：int64, nested, int32

## PresentHistoryRequest

`Gallop.MsgPack.Formatters.PresentHistoryRequestFormatter$Deserialize @0x552b3d8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | category_filter_type |
| 1 | offset |
| 2 | limit |
| 3 | is_asc |

## PresentHistoryResponse

`Gallop.MsgPack.Formatters.PresentHistoryResponseFormatter$Deserialize @0x552c840` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## PresentHistoryResponse_CommonResponse

`Gallop.MsgPack.Formatters.PresentHistoryResponse_CommonResponseFormatter$Deserialize @0x552cfdc` | 模式：? | key 数：2

## PresentHistoryTask

`Gallop.PresentHistoryTask$Deserialize @0x552dbf4` | 模式：? | key 数：0

## PresentIndexRequest

`Gallop.MsgPack.Formatters.PresentIndexRequestFormatter$Deserialize @0x552fa9c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | time_filter_type |
| 1 | category_filter_type |
| 2 | offset |
| 3 | limit |
| 4 | is_asc |

读类型：int32, nested

## PresentIndexResponse

`Gallop.MsgPack.Formatters.PresentIndexResponseFormatter$Deserialize @0x5530f0c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PresentIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.PresentIndexResponse_CommonResponseFormatter$Deserialize @0x553180c` | 模式：Map | key 数：0

读类型：nested

## PresentIndexTask

`Gallop.PresentIndexTask$Deserialize @0x55324f0` | 模式：? | key 数：0

## PresentReceiveAllRequest

`Gallop.MsgPack.Formatters.PresentReceiveAllRequestFormatter$Deserialize @0x5537700` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | time_filter_type |
| 1 | category_filter_type |
| 2 | is_asc |
| 3 | current_rest_present_num |

读类型：int32, nested, int64

## PresentReceiveAllResponse

`Gallop.MsgPack.Formatters.PresentReceiveAllResponseFormatter$Deserialize @0x5538b6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PresentReceiveAllResponse_CommonResponse

`Gallop.MsgPack.Formatters.PresentReceiveAllResponse_CommonResponseFormatter$Deserialize @0x5539604` | 模式：Map | key 数：0

读类型：nested, int32, bool

## PresentReceiveAllTask

`Gallop.PresentReceiveAllTask$Deserialize @0x553a398` | 模式：? | key 数：0

## ToolBumaChainDisconnectRequest

`Gallop.MsgPack.Formatters.ToolBumaChainDisconnectRequestFormatter$Deserialize @0x5541314` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ToolBumaChainDisconnectResponse

`Gallop.MsgPack.Formatters.ToolBumaChainDisconnectResponseFormatter$Deserialize @0x5542554` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ToolBumaChainDisconnectResponse_CommonResponse

`Gallop.MsgPack.Formatters.ToolBumaChainDisconnectResponse_CommonResponseFormatter$Deserialize @0x5542b44` | 模式：Map | key 数：0

## ToolBumaChainDisconnectTask

`Gallop.ToolBumaChainDisconnectTask$Deserialize @0x554366c` | 模式：? | key 数：0

## ToolDeviceAttestRequest

`Gallop.MsgPack.Formatters.ToolDeviceAttestRequestFormatter$Deserialize @0x55454a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | credential |
| 1 | error_code |
| 2 | error_message |
| 3 | attestation_type |

读类型：nested, int64, int32

## ToolDeviceAttestResponse

`Gallop.MsgPack.Formatters.ToolDeviceAttestResponseFormatter$Deserialize @0x55468d0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ToolDeviceAttestResponse_CommonResponse

`Gallop.MsgPack.Formatters.ToolDeviceAttestResponse_CommonResponseFormatter$Deserialize @0x5546ec0` | 模式：Map | key 数：0

## ToolDeviceAttestTask

`Gallop.ToolDeviceAttestTask$Deserialize @0x55479e8` | 模式：? | key 数：0

## ToolGetPreDownloadResourceVersionRequest

`Gallop.MsgPack.Formatters.ToolGetPreDownloadResourceVersionRequestFormatter$Deserialize @0x554941c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ToolGetPreDownloadResourceVersionResponse

`Gallop.MsgPack.Formatters.ToolGetPreDownloadResourceVersionResponseFormatter$Deserialize @0x554a65c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ToolGetPreDownloadResourceVersionResponse_CommonResponse

`Gallop.MsgPack.Formatters.ToolGetPreDownloadResourceVersionResponse_CommonResponseFormatter$Deserialize @0x554adf8` | 模式：Map | key 数：0

读类型：nested

## ToolGetPreDownloadResourceVersionTask

`Gallop.ToolGetPreDownloadResourceVersionTask$Deserialize @0x554ba10` | 模式：? | key 数：0

## ToolGetVerifyTokenRequest

`Gallop.MsgPack.Formatters.ToolGetVerifyTokenRequestFormatter$Deserialize @0x554d444` | 模式：? | key 数：0

## ToolGetVerifyTokenResponse

`Gallop.MsgPack.Formatters.ToolGetVerifyTokenResponseFormatter$Deserialize @0x554e684` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## ToolGetVerifyTokenResponse_CommonResponse

`Gallop.MsgPack.Formatters.ToolGetVerifyTokenResponse_CommonResponseFormatter$Deserialize @0x554ee20` | 模式：? | key 数：0

## ToolGetVerifyTokenTask

`Gallop.ToolGetVerifyTokenTask$Deserialize @0x554fa38` | 模式：? | key 数：0

## ToolPreSignupRequest

`Gallop.MsgPack.Formatters.ToolPreSignupRequestFormatter$Deserialize @0x5551488` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | attestation_type |

读类型：int32, nested, int64

## SingleModeSuccessionTrainedChara

`Gallop.MsgPack.Formatters.SingleModeSuccessionTrainedCharaFormatter$Deserialize @0x557c240` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | summary_user_info_array |
| 1 | succession_trained_chara_array |

读类型：nested

## SingleModeSupportCard

`Gallop.MsgPack.Formatters.SingleModeSupportCardFormatter$Deserialize @0x557cd98` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | position |
| 1 | support_card_id |
| 2 | limit_break_count |
| 3 | exp |
| 4 | training_partner_state |
| 5 | owner_viewer_id |
| 6 | is_rental |

读类型：int32, int64

## SingleModeTargetRace

`Gallop.MsgPack.Formatters.SingleModeTargetRaceFormatter$Deserialize @0x557d64c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_turn |
| 1 | target_type |
| 2 | target_value |

读类型：int32

## SingleModeTeamAnalyzeMarkArray

`Gallop.MsgPack.Formatters.SingleModeTeamAnalyzeMarkArrayFormatter$Deserialize @0x557faa4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | distance_type |
| 1 | mark_type |

读类型：int32

## SingleModeTeamChangeRunningStyleRequest

`Gallop.MsgPack.Formatters.SingleModeTeamChangeRunningStyleRequestFormatter$Deserialize @0x558180c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | running_style |
| 2 | current_turn |

读类型：int32, nested, int64

## SingleModeTeamChangeRunningStyleResponse

`Gallop.MsgPack.Formatters.SingleModeTeamChangeRunningStyleResponseFormatter$Deserialize @0x5582b54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamChangeRunningStyleResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamChangeRunningStyleResponse_CommonResponseFormatter$Deserialize @0x5583144` | 模式：Map | key 数：0

## SingleModeTeamChangeRunningStyleTask

`Gallop.SingleModeTeamChangeRunningStyleTask$Deserialize @0x5583c6c` | 模式：? | key 数：0

## SingleModeTeamChangeShortCutRequest

`Gallop.MsgPack.Formatters.SingleModeTeamChangeShortCutRequestFormatter$Deserialize @0x55858f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | short_cut_state |
| 1 | current_turn |
| 2 | is_non_short_cut_unchecked_event |

读类型：int32, nested, int64

## SingleModeTeamChangeShortCutResponse

`Gallop.MsgPack.Formatters.SingleModeTeamChangeShortCutResponseFormatter$Deserialize @0x5586c3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamChangeShortCutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamChangeShortCutResponse_CommonResponseFormatter$Deserialize @0x558769c` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamChangeShortCutTask

`Gallop.SingleModeTeamChangeShortCutTask$Deserialize @0x5588458` | 模式：? | key 数：2

## SingleModeTeamCharaInfo

`Gallop.MsgPack.Formatters.SingleModeTeamCharaInfoFormatter$Deserialize @0x5589530` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | training_partner_id |
| 1 | speed |
| 2 | stamina |
| 3 | power |
| 4 | wiz |
| 5 | guts |
| 6 | speed_limit |
| 7 | stamina_limit |
| 8 | power_limit |
| 9 | wiz_limit |
| 10 | guts_limit |
| 11 | speed_limit_base |
| 12 | stamina_limit_base |
| 13 | power_limit_base |
| 14 | wiz_limit_base |
| 15 | guts_limit_base |
| 16 | rank_score |

读类型：int32

## SingleModeTeamCheckEventRequest

`Gallop.MsgPack.Formatters.SingleModeTeamCheckEventRequestFormatter$Deserialize @0x558b738` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | chara_id |
| 2 | choice_number |
| 3 | current_turn |

## SingleModeTeamCheckEventResponse

`Gallop.MsgPack.Formatters.SingleModeTeamCheckEventResponseFormatter$Deserialize @0x558caac` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeTeamCheckEventResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamCheckEventResponse_CommonResponseFormatter$Deserialize @0x558deb4` | 模式：? | key 数：2

## SingleModeTeamCheckEventTask

`Gallop.SingleModeTeamCheckEventTask$Deserialize @0x558f198` | 模式：? | key 数：2

## SingleModeTeamCommandInfo

`Gallop.MsgPack.Formatters.SingleModeTeamCommandInfoFormatter$Deserialize @0x558fc98` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | guide_event_partner_array |
| 3 | soul_event_partner_array |
| 4 | sp_soul_event_partner_array |
| 5 | params_inc_dec_info_array |

读类型：int32, nested

## SingleModeTeamCommandResult

`Gallop.MsgPack.Formatters.SingleModeTeamCommandResultFormatter$Deserialize @0x55908d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | skill_tips_array |
| 1 | soul_skill_tips_array |
| 2 | sp_soul_skill_tips_array |

读类型：nested

## SingleModeTeamContinueRequest

`Gallop.MsgPack.Formatters.SingleModeTeamContinueRequestFormatter$Deserialize @0x55926a0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | continue_type |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeTeamContinueResponse

`Gallop.MsgPack.Formatters.SingleModeTeamContinueResponseFormatter$Deserialize @0x5593958` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamContinueResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamContinueResponse_CommonResponseFormatter$Deserialize @0x55947c8` | 模式：Map | key 数：0

读类型：nested

## TeamBuildingOpponentArrayResponse

`Gallop.MsgPack.Formatters.TeamBuildingOpponentArrayResponseFormatter$Deserialize @0x5595410` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingOpponentArrayResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingOpponentArrayResponse_CommonResponseFormatter$Deserialize @0x5595d10` | 模式：Map | key 数：0

读类型：nested

## TeamBuildingOpponentArraySpecialRequest

`Gallop.MsgPack.Formatters.TeamBuildingOpponentArraySpecialRequestFormatter$Deserialize @0x559793c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TeamBuildingOpponentArraySpecialResponse

`Gallop.MsgPack.Formatters.TeamBuildingOpponentArraySpecialResponseFormatter$Deserialize @0x5598b7c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingOpponentArraySpecialResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingOpponentArraySpecialResponse_CommonResponseFormatter$Deserialize @0x55995dc` | 模式：Map | key 数：0

读类型：nested

## TeamBuildingOpponentArraySpecialTask

`Gallop.TeamBuildingOpponentArraySpecialTask$Deserialize @0x559a398` | 模式：? | key 数：2

## TeamBuildingOpponentArrayTask

`Gallop.TeamBuildingOpponentArrayTask$Deserialize @0x559af2c` | 模式：? | key 数：0

## TeamBuildingRaceContinueRequest

`Gallop.MsgPack.Formatters.TeamBuildingRaceContinueRequestFormatter$Deserialize @0x559f1f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | client_daily_continue_num |

读类型：int32, nested, int64

## TeamBuildingRaceContinueResponse

`Gallop.MsgPack.Formatters.TeamBuildingRaceContinueResponseFormatter$Deserialize @0x55a0480` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingRaceContinueResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingRaceContinueResponse_CommonResponseFormatter$Deserialize @0x55a1070` | 模式：Map | key 数：0

读类型：nested, int32

## TeamBuildingRaceContinueTask

`Gallop.TeamBuildingRaceContinueTask$Deserialize @0x55a1e7c` | 模式：? | key 数：0

## TeamBuildingRaceEntryRequest

`Gallop.MsgPack.Formatters.TeamBuildingRaceEntryRequestFormatter$Deserialize @0x55a3970` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_id |

读类型：int32, nested, int64

## TeamBuildingRaceEntryResponse

`Gallop.MsgPack.Formatters.TeamBuildingRaceEntryResponseFormatter$Deserialize @0x55a4bf8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingRaceEntryResponse_CommonResponseFormatter$Deserialize @0x55a5670` | 模式：Map | key 数：0

读类型：nested, int32

## TeamBuildingRaceEntryTask

`Gallop.TeamBuildingRaceEntryTask$Deserialize @0x55a63e8` | 模式：? | key 数：0

## TeamBuildingRaceResultRequest

`Gallop.MsgPack.Formatters.TeamBuildingRaceResultRequestFormatter$Deserialize @0x55a829c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TeamBuildingRaceResultResponse

`Gallop.MsgPack.Formatters.TeamBuildingRaceResultResponseFormatter$Deserialize @0x55a94dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingRaceResultResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingRaceResultResponse_CommonResponseFormatter$Deserialize @0x55aa884` | 模式：Map | key 数：0

读类型：nested, int32

## TeamBuildingRaceResultTask

`Gallop.TeamBuildingRaceResultTask$Deserialize @0x55abb20` | 模式：? | key 数：0

## TeamBuildingRaceStartRequest

`Gallop.MsgPack.Formatters.TeamBuildingRaceStartRequestFormatter$Deserialize @0x55ad570` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_short |

## TeamBuildingRaceStartResponse

`Gallop.MsgPack.Formatters.TeamBuildingRaceStartResponseFormatter$Deserialize @0x55ae7f8` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeTeamRaceOutResponse

`Gallop.MsgPack.Formatters.SingleModeTeamRaceOutResponseFormatter$Deserialize @0x55b0100` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamRaceOutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamRaceOutResponse_CommonResponseFormatter$Deserialize @0x55b0cb8` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamRaceOutTask

`Gallop.SingleModeTeamRaceOutTask$Deserialize @0x55b1bdc` | 模式：? | key 数：2

## SingleModeTeamRaceResult

`Gallop.MsgPack.Formatters.SingleModeTeamRaceResultFormatter$Deserialize @0x55b2af4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | distance_type |
| 1 | race_instance_id |
| 2 | season |
| 3 | weather |
| 4 | ground_condition |
| 5 | random_seed |
| 6 | race_horse_data_array |
| 7 | race_scenario |
| 8 | round |
| 9 | win_type |
| 10 | chara_result_array |
| 11 | continue_num |

读类型：int32, nested

## SingleModeTeamRaceStartRequest

`Gallop.MsgPack.Formatters.SingleModeTeamRaceStartRequestFormatter$Deserialize @0x55b4bc4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_short |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeTeamRaceStartResponse

`Gallop.MsgPack.Formatters.SingleModeTeamRaceStartResponseFormatter$Deserialize @0x55b5e7c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamRaceStartResponse_CommonResponseFormatter$Deserialize @0x55b677c` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamRaceStartTask

`Gallop.SingleModeTeamRaceStartTask$Deserialize @0x55b7460` | 模式：? | key 数：2

## SingleModeTeamRandomInfo

`Gallop.MsgPack.Formatters.SingleModeTeamRandomInfoFormatter$Deserialize @0x55b8178` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_race_set_id |
| 1 | member_id |
| 2 | chara_id |
| 3 | npc_id |
| 4 | running_style |
| 5 | frame_order |
| 6 | motivation |
| 7 | stamina |
| 8 | speed |
| 9 | pow |
| 10 | guts |
| 11 | wiz |

读类型：int32

## SingleModeTeamSaveTeamEditFlagRequest

`Gallop.MsgPack.Formatters.SingleModeTeamSaveTeamEditFlagRequestFormatter$Deserialize @0x55baf04` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_edit_flag |
| 1 | current_turn |

## SingleModeTeamSaveTeamEditFlagResponse

`Gallop.MsgPack.Formatters.SingleModeTeamSaveTeamEditFlagResponseFormatter$Deserialize @0x55bc1bc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeTeamSaveTeamEditFlagResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamSaveTeamEditFlagResponse_CommonResponseFormatter$Deserialize @0x55bc958` | 模式：? | key 数：2

## SingleModeTeamSaveTeamEditFlagTask

`Gallop.SingleModeTeamSaveTeamEditFlagTask$Deserialize @0x55bd570` | 模式：? | key 数：2

## SingleModeTeamStartRequest

`Gallop.MsgPack.Formatters.SingleModeTeamStartRequestFormatter$Deserialize @0x55bf4b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | start_chara |
| 1 | tp_info |
| 2 | current_money |
| 3 | use_tp |
| 4 | current_succession_rank_point |

读类型：nested, int32

## SingleModeTeamStartResponse

`Gallop.MsgPack.Formatters.SingleModeTeamStartResponseFormatter$Deserialize @0x55c0948` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamStartResponse_CommonResponseFormatter$Deserialize @0x55c1248` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamStartTask

`Gallop.SingleModeTeamStartTask$Deserialize @0x55c1f2c` | 模式：? | key 数：0

## SingleModeTeamTeamEditRequest

`Gallop.MsgPack.Formatters.SingleModeTeamTeamEditRequestFormatter$Deserialize @0x55c3b80` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_data_array |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeTeamTeamEditResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamEditResponseFormatter$Deserialize @0x55c4f10` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamTeamEditResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamTeamEditResponse_CommonResponseFormatter$Deserialize @0x55c5810` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamTeamEditTask

`Gallop.SingleModeTeamTeamEditTask$Deserialize @0x55c64f4` | 模式：? | key 数：0

## SingleModeTeamTeamRaceAnalyzeRequest

`Gallop.MsgPack.Formatters.SingleModeTeamTeamRaceAnalyzeRequestFormatter$Deserialize @0x55c8004` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_set_id |
| 1 | current_turn |

读类型：int32, nested, int64

## ToolPreSignupResponse

`Gallop.MsgPack.Formatters.ToolPreSignupResponseFormatter$Deserialize @0x55ca2bc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ToolPreSignupResponse_CommonResponse

`Gallop.MsgPack.Formatters.ToolPreSignupResponse_CommonResponseFormatter$Deserialize @0x55cae54` | 模式：Map | key 数：0

## ToolPreSignupTask

`Gallop.ToolPreSignupTask$Deserialize @0x55cbdb4` | 模式：? | key 数：0

## ToolSignupRequest

`Gallop.MsgPack.Formatters.ToolSignupRequestFormatter$Deserialize @0x55cde5c` | 模式：? | key 数：4

| key | 字段名 |
|---|---|
| 0 | credential |
| 1 | error_code |
| 2 | error_message |
| 3 | attestation_type |
| 4 | buma_uid |
| 5 | buma_access_token |

## ToolSignupResponse

`Gallop.MsgPack.Formatters.ToolSignupResponseFormatter$Deserialize @0x55cf3f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ToolSignupResponse_CommonResponse

`Gallop.MsgPack.Formatters.ToolSignupResponse_CommonResponseFormatter$Deserialize @0x55cfc50` | 模式：Map | key 数：0

读类型：int32, nested

## ToolSignupTask

`Gallop.ToolSignupTask$Deserialize @0x55d08ac` | 模式：? | key 数：0

## ToolStartSessionRequest

`Gallop.MsgPack.Formatters.ToolStartSessionRequestFormatter$Deserialize @0x55d23a0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | attestation_type |

读类型：int32, nested, int64

## ToolStartSessionResponse

`Gallop.MsgPack.Formatters.ToolStartSessionResponseFormatter$Deserialize @0x55d3628` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ToolStartSessionResponse_CommonResponse

`Gallop.MsgPack.Formatters.ToolStartSessionResponse_CommonResponseFormatter$Deserialize @0x55d4278` | 模式：Map | key 数：0

读类型：int32, nested, bool

## ToolStartSessionTask

`Gallop.ToolStartSessionTask$Deserialize @0x55d51d0` | 模式：? | key 数：0

## TpInfo

`Gallop.MsgPack.Formatters.TpInfoFormatter$Deserialize @0x55dcb88` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_tp |
| 1 | max_tp |
| 2 | max_recovery_time |

## TrainedCharaChangeLockMultiRequest

`Gallop.MsgPack.Formatters.TrainedCharaChangeLockMultiRequestFormatter$Deserialize @0x55df2ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id_array |
| 1 | lock_flag |
| 2 | icon_type |

读类型：nested, int64, int32

## TeamBuildingEntryChara

`Gallop.MsgPack.Formatters.TeamBuildingEntryCharaFormatter$Deserialize @0x55e172c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | member_id |
| 1 | trained_chara |
| 2 | mob_chara |

读类型：int32, nested

## TeamBuildingEntryCharaSpecial

`Gallop.MsgPack.Formatters.TeamBuildingEntryCharaSpecialFormatter$Deserialize @0x55e2144` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | member_id |
| 1 | mob_chara |
| 2 | special_buff |

读类型：int32, nested

## TeamBuildingExpectationScoutPointInfo

`Gallop.MsgPack.Formatters.TeamBuildingExpectationScoutPointInfoFormatter$Deserialize @0x55e293c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_id |
| 1 | expectation_scout_point |

读类型：int32

## TeamBuildingGetRankingRequest

`Gallop.MsgPack.Formatters.TeamBuildingGetRankingRequestFormatter$Deserialize @0x55e64fc` | 模式：Map | key 数：0

读类型：int64, nested, int32

## TeamBuildingGetRankingResponse

`Gallop.MsgPack.Formatters.TeamBuildingGetRankingResponseFormatter$Deserialize @0x55e773c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingGetRankingResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingGetRankingResponse_CommonResponseFormatter$Deserialize @0x55e7ed8` | 模式：Map | key 数：0

读类型：nested

## TeamBuildingGetRankingTask

`Gallop.TeamBuildingGetRankingTask$Deserialize @0x55e8af0` | 模式：? | key 数：0

## TeamBuildingIndexRequest

`Gallop.MsgPack.Formatters.TeamBuildingIndexRequestFormatter$Deserialize @0x55eab38` | 模式：Map | key 数：0

读类型：int64, nested

## TeamBuildingIndexResponse

`Gallop.MsgPack.Formatters.TeamBuildingIndexResponseFormatter$Deserialize @0x55ebd78` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingIndexResponse_CommonResponseFormatter$Deserialize @0x55ed4a0` | 模式：Map | key 数：0

读类型：nested, int32

## TeamBuildingIndexTask

`Gallop.TeamBuildingIndexTask$Deserialize @0x55ee7f4` | 模式：? | key 数：2

## TeamBuildingLoadInfo

`Gallop.MsgPack.Formatters.TeamBuildingLoadInfoFormatter$Deserialize @0x55eee64` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_building_id |
| 1 | state |
| 2 | captain_id |

## TeamBuildingMakeTeamRequest

`Gallop.MsgPack.Formatters.TeamBuildingMakeTeamRequestFormatter$Deserialize @0x55f0c9c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | running_style |
| 2 | name |

读类型：int32, nested, int64

## TeamBuildingMakeTeamResponse

`Gallop.MsgPack.Formatters.TeamBuildingMakeTeamResponseFormatter$Deserialize @0x55f2058` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TeamBuildingMakeTeamResponse_CommonResponse

`Gallop.MsgPack.Formatters.TeamBuildingMakeTeamResponse_CommonResponseFormatter$Deserialize @0x55f2c10` | 模式：Map | key 数：0

读类型：nested, int32

## TeamBuildingMakeTeamTask

`Gallop.TeamBuildingMakeTeamTask$Deserialize @0x55f3a40` | 模式：? | key 数：0

## TeamBuildingOpponentArrayRequest

`Gallop.MsgPack.Formatters.TeamBuildingOpponentArrayRequestFormatter$Deserialize @0x55f84b4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ReadInfoResponse

`Gallop.MsgPack.Formatters.ReadInfoResponseFormatter$Deserialize @0x55f96f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ReadInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.ReadInfoResponse_CommonResponseFormatter$Deserialize @0x55fa81c` | 模式：Map | key 数：0

读类型：nested

## ReadInfoTask

`Gallop.ReadInfoTask$Deserialize @0x55fba58` | 模式：? | key 数：0

## RecoveryRacePointRequest

`Gallop.MsgPack.Formatters.RecoveryRacePointRequestFormatter$Deserialize @0x55fde6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | count |
| 1 | client_own_num |

读类型：int32, nested, int64

## RecoveryRacePointResponse

`Gallop.MsgPack.Formatters.RecoveryRacePointResponseFormatter$Deserialize @0x55ff124` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RecoveryRacePointResponse_CommonResponse

`Gallop.MsgPack.Formatters.RecoveryRacePointResponse_CommonResponseFormatter$Deserialize @0x55ffa24` | 模式：Map | key 数：0

读类型：nested

## RecoveryRacePointTask

`Gallop.RecoveryRacePointTask$Deserialize @0x5600708` | 模式：? | key 数：0

## RecoveryTrainerPointRequest

`Gallop.MsgPack.Formatters.RecoveryTrainerPointRequestFormatter$Deserialize @0x56022bc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | count |
| 1 | client_own_num |

读类型：int32, nested, int64

## RecoveryTrainerPointResponse

`Gallop.MsgPack.Formatters.RecoveryTrainerPointResponseFormatter$Deserialize @0x5603574` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RecoveryTrainerPointResponse_CommonResponse

`Gallop.MsgPack.Formatters.RecoveryTrainerPointResponse_CommonResponseFormatter$Deserialize @0x5603e74` | 模式：Map | key 数：0

读类型：nested

## RecoveryTrainerPointTask

`Gallop.RecoveryTrainerPointTask$Deserialize @0x5604b58` | 模式：? | key 数：0

## ReleaseNumInfo

`Gallop.MsgPack.Formatters.ReleaseNumInfoFormatter$Deserialize @0x5606134` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | voice_num |
| 1 | act_num |
| 2 | good_end_num |
| 3 | music_num |
| 4 | main_story_num |
| 5 | chara_story_num |
| 6 | card_num |
| 7 | support_card_num |
| 8 | chara_event_num |
| 9 | support_event_num |
| 10 | scenario_event_num |
| 11 | home_event_num |

读类型：int32

## ReleasedEpisodeDataForDisplay

`Gallop.MsgPack.Formatters.ReleasedEpisodeDataForDisplayFormatter$Deserialize @0x56069ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## ReleasedEpisodeDataForRegist

`Gallop.MsgPack.Formatters.ReleasedEpisodeDataForRegistFormatter$Deserialize @0x5606f40` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |

读类型：int32

## RentalSupportCardInfo

`Gallop.MsgPack.Formatters.RentalSupportCardInfoFormatter$Deserialize @0x560f620` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | rental_num |
| 1 | campaign_rental_support_data_id |

读类型：int32

## RequestCommon

`Gallop.MsgPack.Formatters.RequestCommonFormatter$Deserialize @0x5610f88` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | device |
| 2 | device_id |
| 3 | device_name |
| 4 | graphics_device_name |
| 5 | ip_address |
| 6 | platform_os_version |
| 7 | carrier |
| 8 | keychain |
| 9 | locale |
| 10 | button_info |
| 11 | dmm_viewer_id |
| 12 | dmm_onetime_token |
| 13 | buma_viewer_id |
| 14 | channel |
| 15 | buma_client_time |
| 16 | b_zone |
| 17 | b_device_type |

读类型：int64, nested, int32

## SingleModeVenusVenusRaceContinueResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceContinueResponseFormatter$Deserialize @0x56121cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusVenusRaceContinueResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceContinueResponse_CommonResponseFormatter$Deserialize @0x5612d84` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusVenusRaceContinueTask

`Gallop.SingleModeVenusVenusRaceContinueTask$Deserialize @0x5613ca8` | 模式：? | key 数：0

## SingleModeVenusVenusRaceEndRequest

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceEndRequestFormatter$Deserialize @0x561579c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusVenusRaceEndResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceEndResponseFormatter$Deserialize @0x5616a24` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusVenusRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceEndResponse_CommonResponseFormatter$Deserialize @0x5617b4c` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusVenusRaceEndTask

`Gallop.SingleModeVenusVenusRaceEndTask$Deserialize @0x5618ce0` | 模式：? | key 数：0

## SingleModeVenusVenusRaceEntryRequest

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceEntryRequestFormatter$Deserialize @0x561a7d4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusVenusRaceEntryResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceEntryResponseFormatter$Deserialize @0x561ba5c` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeVenusVenusRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceEntryResponse_CommonResponseFormatter$Deserialize @0x561c35c` | 模式：? | key 数：2

## SingleModeVenusVenusRaceEntryTask

`Gallop.SingleModeVenusVenusRaceEntryTask$Deserialize @0x561d040` | 模式：? | key 数：0

## SingleModeVenusVenusRaceOutRequest

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceOutRequestFormatter$Deserialize @0x561eb34` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

## SingleModeVenusVenusRaceOutResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceOutResponseFormatter$Deserialize @0x561fdbc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusVenusRaceOutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceOutResponse_CommonResponseFormatter$Deserialize @0x562081c` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusVenusRaceOutTask

`Gallop.SingleModeVenusVenusRaceOutTask$Deserialize @0x56215d8` | 模式：? | key 数：0

## SingleModeVenusVenusRaceStartRequest

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceStartRequestFormatter$Deserialize @0x562318c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_short |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusVenusRaceStartResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceStartResponseFormatter$Deserialize @0x5624444` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusVenusRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceStartResponse_CommonResponseFormatter$Deserialize @0x5624d44` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusVenusRaceStartTask

`Gallop.SingleModeVenusVenusRaceStartTask$Deserialize @0x5625a28` | 模式：? | key 数：0

## SingleModeVenusVenusSpiritHistoryRequest

`Gallop.MsgPack.Formatters.SingleModeVenusVenusSpiritHistoryRequestFormatter$Deserialize @0x562751c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusVenusSpiritHistoryResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusSpiritHistoryResponseFormatter$Deserialize @0x56287a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusVenusSpiritHistoryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusVenusSpiritHistoryResponse_CommonResponseFormatter$Deserialize @0x5628f40` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusVenusSpiritHistoryTask

`Gallop.SingleModeVenusVenusSpiritHistoryTask$Deserialize @0x5629b58` | 模式：? | key 数：2

## TransferExecMultiResponse

`Gallop.MsgPack.Formatters.TransferExecMultiResponseFormatter$Deserialize @0x5652984` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TransferExecMultiResponse_CommonResponse

`Gallop.MsgPack.Formatters.TransferExecMultiResponse_CommonResponseFormatter$Deserialize @0x5653734` | 模式：Map | key 数：0

读类型：int32, nested

## TransferExecMultiTask

`Gallop.TransferExecMultiTask$Deserialize @0x565476c` | 模式：? | key 数：0

## TransferIndexBothRequest

`Gallop.MsgPack.Formatters.TransferIndexBothRequestFormatter$Deserialize @0x5656260` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | load_flag |

读类型：int32, nested, int64

## TransferIndexBothResponse

`Gallop.MsgPack.Formatters.TransferIndexBothResponseFormatter$Deserialize @0x5657578` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TransferIndexBothResponse_CommonResponse

`Gallop.MsgPack.Formatters.TransferIndexBothResponse_CommonResponseFormatter$Deserialize @0x5657fd0` | 模式：Map | key 数：0

读类型：int32, nested

## TransferIndexBothTask

`Gallop.TransferIndexBothTask$Deserialize @0x5658d34` | 模式：? | key 数：0

## TransferIndexRequest

`Gallop.MsgPack.Formatters.TransferIndexRequestFormatter$Deserialize @0x565a828` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | load_flag |

读类型：int32, nested, int64

## TransferIndexResponse

`Gallop.MsgPack.Formatters.TransferIndexResponseFormatter$Deserialize @0x565bb40` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## TransferIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.TransferIndexResponse_CommonResponseFormatter$Deserialize @0x565c390` | 模式：? | key 数：0

## TransferIndexTask

`Gallop.TransferIndexTask$Deserialize @0x565cff4` | 模式：? | key 数：0

## TransferRotationDetailRequest

`Gallop.MsgPack.Formatters.TransferRotationDetailRequestFormatter$Deserialize @0x5662cd0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | transfer_detail_id |

读类型：int32, nested, int64

## TransferRotationDetailResponse

`Gallop.MsgPack.Formatters.TransferRotationDetailResponseFormatter$Deserialize @0x5663f58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TransferRotationDetailResponse_CommonResponse

`Gallop.MsgPack.Formatters.TransferRotationDetailResponse_CommonResponseFormatter$Deserialize @0x5664858` | 模式：Map | key 数：0

读类型：nested

## TransferRotationDetailTask

`Gallop.TransferRotationDetailTask$Deserialize @0x566553c` | 模式：? | key 数：0

## TransferRotationExecMultiRequest

`Gallop.MsgPack.Formatters.TransferRotationExecMultiRequestFormatter$Deserialize @0x5667190` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | transfer_detail_id |
| 1 | trained_chara_ids |

读类型：int32, nested, int64

## TransferRotationExecMultiResponse

`Gallop.MsgPack.Formatters.TransferRotationExecMultiResponseFormatter$Deserialize @0x56684e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## TransferRotationExecMultiResponse_CommonResponse

`Gallop.MsgPack.Formatters.TransferRotationExecMultiResponse_CommonResponseFormatter$Deserialize @0x56691dc` | 模式：Map | key 数：0

读类型：nested

## TransferRotationExecMultiTask

`Gallop.TransferRotationExecMultiTask$Deserialize @0x566a118` | 模式：? | key 数：0

## TransferRotationIndexRequest

`Gallop.MsgPack.Formatters.TransferRotationIndexRequestFormatter$Deserialize @0x566bb68` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | load_flag |

读类型：int32, nested, int64

## UserChangeSexResponse

`Gallop.MsgPack.Formatters.UserChangeSexResponseFormatter$Deserialize @0x566de80` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UserChangeSexResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserChangeSexResponse_CommonResponseFormatter$Deserialize @0x566e61c` | 模式：Map | key 数：0

读类型：nested

## UserChangeSexTask

`Gallop.UserChangeSexTask$Deserialize @0x566f2dc` | 模式：? | key 数：0

## UserChangeStoryFavoriteRequest

`Gallop.MsgPack.Formatters.UserChangeStoryFavoriteRequestFormatter$Deserialize @0x5670e70` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | story_favorite_array |

读类型：nested, int64, int32

## UserChangeStoryFavoriteResponse

`Gallop.MsgPack.Formatters.UserChangeStoryFavoriteResponseFormatter$Deserialize @0x56721b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UserChangeStoryFavoriteResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserChangeStoryFavoriteResponse_CommonResponseFormatter$Deserialize @0x5672950` | 模式：Map | key 数：0

读类型：nested

## UserChangeStoryFavoriteTask

`Gallop.UserChangeStoryFavoriteTask$Deserialize @0x5673568` | 模式：? | key 数：0

## UserChangeSupportCardRequest

`Gallop.MsgPack.Formatters.UserChangeSupportCardRequestFormatter$Deserialize @0x567505c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |

读类型：int32, nested, int64

## UserChangeSupportCardResponse

`Gallop.MsgPack.Formatters.UserChangeSupportCardResponseFormatter$Deserialize @0x56762e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UserChangeSupportCardResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserChangeSupportCardResponse_CommonResponseFormatter$Deserialize @0x5676a80` | 模式：Map | key 数：0

读类型：nested

## UserChangeSupportCardTask

`Gallop.UserChangeSupportCardTask$Deserialize @0x5677698` | 模式：? | key 数：2

## UserChara

`Gallop.MsgPack.Formatters.UserCharaFormatter$Deserialize @0x5677fe8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | training_num |
| 2 | love_point |
| 3 | love_point_pool |
| 4 | fan |
| 5 | create_time |

读类型：int32, uint64, nested

## UserCloth

`Gallop.MsgPack.Formatters.UserClothFormatter$Deserialize @0x5678764` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | cloth_id |

读类型：int32

## UserFriend

`Gallop.MsgPack.Formatters.UserFriendFormatter$Deserialize @0x56797b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | friend_viewer_id |
| 1 | state |
| 2 | follow_time |
| 3 | follower_time |

读类型：int64, nested, int32

## UserGetProfileCardInfoRequest

`Gallop.MsgPack.Formatters.UserGetProfileCardInfoRequestFormatter$Deserialize @0x567b464` | 模式：Map | key 数：0

读类型：int64, nested, int32

## UserGetProfileCardInfoResponse

`Gallop.MsgPack.Formatters.UserGetProfileCardInfoResponseFormatter$Deserialize @0x567c6a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UserGetProfileCardInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserGetProfileCardInfoResponse_CommonResponseFormatter$Deserialize @0x567d19c` | 模式：Map | key 数：0

读类型：nested, int32

## UserGetProfileCardInfoTask

`Gallop.UserGetProfileCardInfoTask$Deserialize @0x567df94` | 模式：? | key 数：0

## UserGetProfileInfoRequest

`Gallop.MsgPack.Formatters.UserGetProfileInfoRequestFormatter$Deserialize @0x567fc88` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | add_voice_data_array |
| 1 | add_home_story_data_array |

读类型：nested, int64

## UserGetProfileInfoResponse

`Gallop.MsgPack.Formatters.UserGetProfileInfoResponseFormatter$Deserialize @0x5681094` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UserGetProfileInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserGetProfileInfoResponse_CommonResponseFormatter$Deserialize @0x568205c` | 模式：Map | key 数：0

读类型：int32

## UserGetProfileInfoTask

`Gallop.UserGetProfileInfoTask$Deserialize @0x5682f0c` | 模式：? | key 数：2

## UserInfoAtFollower

`Gallop.MsgPack.Formatters.UserInfoAtFollowerFormatter$Deserialize @0x5683a34` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | name |
| 2 | honor_data |
| 3 | last_login_time |
| 4 | support_card_id |
| 5 | user_support_card |

读类型：int64, int32, nested

## UserInfoAtFriend

`Gallop.MsgPack.Formatters.UserInfoAtFriendFormatter$Deserialize @0x5685714` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | name |
| 2 | honor_data |
| 3 | last_login_time |
| 4 | leader_chara_id |
| 5 | support_card_id |
| 6 | comment |
| 7 | fan |
| 8 | directory_level |
| 9 | rank_score |
| 10 | team_stadium_win_count |
| 11 | single_mode_play_count |
| 12 | team_evaluation_point |
| 13 | best_team_evaluation_point |
| 14 | friend_state |
| 15 | circle_info |
| 16 | circle_user |
| 17 | user_support_card |
| 18 | leader_chara_dress_id |
| 19 | user_trained_chara |
| 20 | state |

读类型：int64, nested, int32, uint64

## UserInfo

`Gallop.MsgPack.Formatters.UserInfoFormatter$Deserialize @0x56876d0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | name |
| 2 | honor_data |
| 3 | sex |
| 4 | tutorial_step |
| 5 | leader_chara_id |
| 6 | support_card_id |
| 7 | partner_chara_id |
| 8 | bonus_follow_num |
| 9 | comment |
| 10 | birth_day |
| 11 | fan |
| 12 | directory_level |
| 13 | rank_score |
| 14 | best_team_evaluation_point |
| 15 | create_time |
| 16 | update_time |
| 17 | leader_chara_dress_id |
| 18 | has_purchase_record |

读类型：int64, nested, int32, uint64

## IdleSingleModePreStartRequest

`Gallop.MsgPack.Formatters.IdleSingleModePreStartRequestFormatter$Deserialize @0x56a43b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | scenario_id |

读类型：int32, nested, int64

## IdleSingleModePreStartResponse

`Gallop.MsgPack.Formatters.IdleSingleModePreStartResponseFormatter$Deserialize @0x56a563c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## IdleSingleModePreStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.IdleSingleModePreStartResponse_CommonResponseFormatter$Deserialize @0x56a5f3c` | 模式：Map | key 数：0

读类型：nested

## IdleSingleModePreStartTask

`Gallop.IdleSingleModePreStartTask$Deserialize @0x56a6c20` | 模式：? | key 数：2

## IdleSingleModePrioritySkill

`Gallop.MsgPack.Formatters.IdleSingleModePrioritySkillFormatter$Deserialize @0x56a71d0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | priority |
| 1 | skill_id |

读类型：int32

## IdleSingleModeProgressInfo

`Gallop.MsgPack.Formatters.IdleSingleModeProgressInfoFormatter$Deserialize @0x56a7b00` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_info |
| 1 | start_time |
| 2 | end_time |

读类型：nested

## IdleSingleModeProgressLogInfo

`Gallop.MsgPack.Formatters.IdleSingleModeProgressLogInfoFormatter$Deserialize @0x56a8c40` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_effect_log_array |
| 1 | support_card_gain_info_array |
| 2 | event_gain_info |
| 3 | succession_gain_info |
| 4 | succession_factor_gain_array |
| 5 | race_history_array |
| 6 | gain_skill_id_array |
| 7 | total_skill_point |

读类型：nested, int32

## IdleSingleModeRaceHistory

`Gallop.MsgPack.Formatters.IdleSingleModeRaceHistoryFormatter$Deserialize @0x56a9a28` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_history |
| 1 | race_reward_info |
| 2 | lose_tips_id |

读类型：nested, int32

## IdleSingleModeResultRequest

`Gallop.MsgPack.Formatters.IdleSingleModeResultRequestFormatter$Deserialize @0x56ac754` | 模式：? | key 数：1

## IdleSingleModeResultResponse

`Gallop.MsgPack.Formatters.IdleSingleModeResultResponseFormatter$Deserialize @0x56ad994` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## IdleSingleModeResultResponse_CommonResponse

`Gallop.MsgPack.Formatters.IdleSingleModeResultResponse_CommonResponseFormatter$Deserialize @0x56ae294` | 模式：? | key 数：2

## IdleSingleModeResultTask

`Gallop.IdleSingleModeResultTask$Deserialize @0x56aef78` | 模式：? | key 数：0

## IdleSingleModeSignedInt

`Gallop.MsgPack.Formatters.IdleSingleModeSignedIntFormatter$Deserialize @0x56af528` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | sign |
| 1 | value |

读类型：int32

## IdleSingleModeStartInfo

`Gallop.MsgPack.Formatters.IdleSingleModeStartInfoFormatter$Deserialize @0x56afe90` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | training_policy_ground_type |
| 1 | training_policy_param_rate_set_id |
| 2 | priority_skill_array |
| 3 | race_array |

读类型：int32, nested

## IdleSingleModeStartRequest

`Gallop.MsgPack.Formatters.IdleSingleModeStartRequestFormatter$Deserialize @0x56b1e10` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | single_mode_start_request_common |
| 1 | start_info |

读类型：nested, int64

## IdleSingleModeStartResponse

`Gallop.MsgPack.Formatters.IdleSingleModeStartResponseFormatter$Deserialize @0x56b321c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## IdleSingleModeStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.IdleSingleModeStartResponse_CommonResponseFormatter$Deserialize @0x56b41cc` | 模式：Map | key 数：0

读类型：nested

## IdleSingleModeStartTask

`Gallop.IdleSingleModeStartTask$Deserialize @0x56b5288` | 模式：? | key 数：0

## IdleSingleModeStatusRequest

`Gallop.MsgPack.Formatters.IdleSingleModeStatusRequestFormatter$Deserialize @0x56b6cbc` | 模式：Map | key 数：0

读类型：int64, nested, int32

## IdleSingleModeStatusResponse

`Gallop.MsgPack.Formatters.IdleSingleModeStatusResponseFormatter$Deserialize @0x56b7efc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## IdleSingleModeStatusResponse_CommonResponse

`Gallop.MsgPack.Formatters.IdleSingleModeStatusResponse_CommonResponseFormatter$Deserialize @0x56b8698` | 模式：Map | key 数：0

读类型：nested

## IdleSingleModeStatusTask

`Gallop.IdleSingleModeStatusTask$Deserialize @0x56b92b0` | 模式：? | key 数：2

读类型：nested

## IdleSingleModeSuccessionFactorGainInfo

`Gallop.MsgPack.Formatters.IdleSingleModeSuccessionFactorGainInfoFormatter$Deserialize @0x56b9910` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | year |
| 1 | gain_factor_info_array |

读类型：int32, nested

## IdleSingleModeSupportCardGainInfo

`Gallop.MsgPack.Formatters.IdleSingleModeSupportCardGainInfoFormatter$Deserialize @0x56ba0e8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |
| 1 | gain_info |

读类型：int32, nested

## SingleModeFactorSelectResponse

`Gallop.MsgPack.Formatters.SingleModeFactorSelectResponseFormatter$Deserialize @0x56bd3fc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeFactorSelectResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFactorSelectResponse_CommonResponseFormatter$Deserialize @0x56bdb98` | 模式：? | key 数：2

## SingleModeFactorSelectTask

`Gallop.SingleModeFactorSelectTask$Deserialize @0x56be858` | 模式：? | key 数：0

## SingleModeFinishClawCraneRequest

`Gallop.MsgPack.Formatters.SingleModeFinishClawCraneRequestFormatter$Deserialize @0x56c04ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | plushies |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeFinishClawCraneResponse

`Gallop.MsgPack.Formatters.SingleModeFinishClawCraneResponseFormatter$Deserialize @0x56c183c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFinishClawCraneResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFinishClawCraneResponse_CommonResponseFormatter$Deserialize @0x56c2414` | 模式：Map | key 数：0

读类型：nested, int32, bool

## SingleModeFinishClawCraneTask

`Gallop.SingleModeFinishClawCraneTask$Deserialize @0x56c32ac` | 模式：? | key 数：0

## SingleModeFinishCommon

`Gallop.MsgPack.Formatters.SingleModeFinishCommonFormatter$Deserialize @0x56c5a20` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara |
| 1 | directory_card_array |
| 2 | directory_ranking |
| 3 | trained_chara_id |
| 4 | directory_card_num |
| 5 | chara_info |
| 6 | love_point_info |
| 7 | reward_item_info |
| 8 | support_card_data_array |
| 9 | limited_shop_info |
| 10 | update_user_chara_info |
| 11 | release_item_flag |
| 12 | circle_point |
| 13 | new_chara_profile_array |
| 14 | campaign_id_array |
| 15 | scenario_record_array |
| 16 | scenario_record_reward_array |
| 17 | story_event_info |
| 18 | difficulty_data_set |
| 19 | transfer_event_info |
| 20 | transfer_rotation_info |
| 21 | training_challenge_result |
| 22 | fan_raid_info |
| 23 | campaign_walking_gauge_info |
| 24 | map_event_gauge_info |
| 25 | collect_raid_info |
| 26 | factor_research_data_set |
| 27 | subscription_effect_id_array |

读类型：nested, int32

## SingleModeFinishRequest

`Gallop.MsgPack.Formatters.SingleModeFinishRequestFormatter$Deserialize @0x56c8a1c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_force_delete |
| 1 | current_turn |
| 2 | factor_lottery_id |

读类型：int32, nested, int64

## SingleModeFinishResponse

`Gallop.MsgPack.Formatters.SingleModeFinishResponseFormatter$Deserialize @0x56c9da8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFinishResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFinishResponse_CommonResponseFormatter$Deserialize @0x56ca544` | 模式：Map | key 数：0

读类型：nested

## SingleModeFinishTask

`Gallop.SingleModeFinishTask$Deserialize @0x56cb15c` | 模式：? | key 数：0

## SingleModeFreeChangeRunningStyleRequest

`Gallop.MsgPack.Formatters.SingleModeFreeChangeRunningStyleRequestFormatter$Deserialize @0x56d09ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | running_style |
| 2 | current_turn |

读类型：int32, nested, int64

## SingleModeFreeChangeRunningStyleResponse

`Gallop.MsgPack.Formatters.SingleModeFreeChangeRunningStyleResponseFormatter$Deserialize @0x56d1d34` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeChangeRunningStyleResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeChangeRunningStyleResponse_CommonResponseFormatter$Deserialize @0x56d2324` | 模式：Map | key 数：0

## SingleModeFreeChangeRunningStyleTask

`Gallop.SingleModeFreeChangeRunningStyleTask$Deserialize @0x56d2e4c` | 模式：? | key 数：0

## SingleModeFreeChangeShortCutRequest

`Gallop.MsgPack.Formatters.SingleModeFreeChangeShortCutRequestFormatter$Deserialize @0x56d4a88` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | short_cut_state |
| 1 | current_turn |
| 2 | is_non_short_cut_unchecked_event |

读类型：int32, nested, int64

## SingleModeFreeChangeShortCutResponse

`Gallop.MsgPack.Formatters.SingleModeFreeChangeShortCutResponseFormatter$Deserialize @0x56d5dd0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeChangeShortCutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeChangeShortCutResponse_CommonResponseFormatter$Deserialize @0x56d6830` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeChangeShortCutTask

`Gallop.SingleModeFreeChangeShortCutTask$Deserialize @0x56d75ec` | 模式：? | key 数：0

## FriendFollowRequest

`Gallop.MsgPack.Formatters.FriendFollowRequestFormatter$Deserialize @0x56dda20` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | friend_viewer_id |

## FriendFollowResponse

`Gallop.MsgPack.Formatters.FriendFollowResponseFormatter$Deserialize @0x56decd8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## FriendFollowResponse_CommonResponse

`Gallop.MsgPack.Formatters.FriendFollowResponse_CommonResponseFormatter$Deserialize @0x56df474` | 模式：Map | key 数：0

读类型：nested

## FriendFollowTask

`Gallop.FriendFollowTask$Deserialize @0x56e008c` | 模式：? | key 数：0

## FriendGetTeamStadiumTeamDataRequest

`Gallop.MsgPack.Formatters.FriendGetTeamStadiumTeamDataRequestFormatter$Deserialize @0x56e1b80` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | friend_viewer_id |

读类型：int64, nested, int32

## FriendGetTeamStadiumTeamDataResponse

`Gallop.MsgPack.Formatters.FriendGetTeamStadiumTeamDataResponseFormatter$Deserialize @0x56e2e38` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## FriendGetTeamStadiumTeamDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.FriendGetTeamStadiumTeamDataResponse_CommonResponseFormatter$Deserialize @0x56e35d4` | 模式：Map | key 数：0

读类型：nested

## FriendGetTeamStadiumTeamDataTask

`Gallop.FriendGetTeamStadiumTeamDataTask$Deserialize @0x56e41ec` | 模式：? | key 数：0

## FriendLoadRequest

`Gallop.MsgPack.Formatters.FriendLoadRequestFormatter$Deserialize @0x56e64f0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## FriendLoadResponse

`Gallop.MsgPack.Formatters.FriendLoadResponseFormatter$Deserialize @0x56e7730` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## FriendLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.FriendLoadResponse_CommonResponseFormatter$Deserialize @0x56e84e0` | 模式：Map | key 数：0

读类型：nested, int32

## FriendLoadTask

`Gallop.FriendLoadTask$Deserialize @0x56e9470` | 模式：? | key 数：0

## FriendRenewRecommendListRequest

`Gallop.MsgPack.Formatters.FriendRenewRecommendListRequestFormatter$Deserialize @0x56eaea4` | 模式：? | key 数：0

## FriendRenewRecommendListResponse

`Gallop.MsgPack.Formatters.FriendRenewRecommendListResponseFormatter$Deserialize @0x56ec0e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## FriendRenewRecommendListResponse_CommonResponse

`Gallop.MsgPack.Formatters.FriendRenewRecommendListResponse_CommonResponseFormatter$Deserialize @0x56ec9e4` | 模式：Map | key 数：0

读类型：nested

## FriendRenewRecommendListTask

`Gallop.FriendRenewRecommendListTask$Deserialize @0x56ed6c8` | 模式：? | key 数：0

## FriendSearchRequest

`Gallop.MsgPack.Formatters.FriendSearchRequestFormatter$Deserialize @0x56ef118` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | friend_viewer_id |

读类型：int64, nested, int32

## FriendSearchResponse

`Gallop.MsgPack.Formatters.FriendSearchResponseFormatter$Deserialize @0x56f03d0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchPollingRequest

`Gallop.MsgPack.Formatters.RoomMatchPollingRequestFormatter$Deserialize @0x56f2c7c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |

读类型：int32, nested, int64

## RoomMatchPollingResponse

`Gallop.MsgPack.Formatters.RoomMatchPollingResponseFormatter$Deserialize @0x56f3f04` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchPollingResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchPollingResponse_CommonResponseFormatter$Deserialize @0x56f48c4` | 模式：Map | key 数：0

读类型：nested, int32

## RoomMatchPollingTask

`Gallop.RoomMatchPollingTask$Deserialize @0x56f55f8` | 模式：? | key 数：0

## RoomMatchRaceChangePresetNameRequest

`Gallop.MsgPack.Formatters.RoomMatchRaceChangePresetNameRequestFormatter$Deserialize @0x56f7224` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | preset_id |
| 1 | name |

读类型：int32, nested, int64

## RoomMatchRaceChangePresetNameResponse

`Gallop.MsgPack.Formatters.RoomMatchRaceChangePresetNameResponseFormatter$Deserialize @0x56f8560` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchRaceChangePresetNameResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchRaceChangePresetNameResponse_CommonResponseFormatter$Deserialize @0x56f8cfc` | 模式：Map | key 数：0

读类型：nested

## RoomMatchRaceChangePresetNameTask

`Gallop.RoomMatchRaceChangePresetNameTask$Deserialize @0x56f9914` | 模式：? | key 数：0

## RoomMatchRaceEndResultRequest

`Gallop.MsgPack.Formatters.RoomMatchRaceEndResultRequestFormatter$Deserialize @0x56fb71c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |
| 1 | is_save_result |
| 2 | saved_room_id |
| 3 | register_id |
| 4 | exec_time |

读类型：int32, nested, int64, uint64

## RoomMatchRaceEndResultResponse

`Gallop.MsgPack.Formatters.RoomMatchRaceEndResultResponseFormatter$Deserialize @0x56fcaa0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchRaceEndResultResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchRaceEndResultResponse_CommonResponseFormatter$Deserialize @0x56fd090` | 模式：Map | key 数：0

## RoomMatchRaceEndResultTask

`Gallop.RoomMatchRaceEndResultTask$Deserialize @0x56fdbb8` | 模式：? | key 数：0

## RoomMatchRaceGetPresetArrayRequest

`Gallop.MsgPack.Formatters.RoomMatchRaceGetPresetArrayRequestFormatter$Deserialize @0x56ff5ec` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RoomMatchRaceGetPresetArrayResponse

`Gallop.MsgPack.Formatters.RoomMatchRaceGetPresetArrayResponseFormatter$Deserialize @0x570082c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchRaceGetPresetArrayResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchRaceGetPresetArrayResponse_CommonResponseFormatter$Deserialize @0x5700fc8` | 模式：Map | key 数：0

读类型：nested

## RoomMatchRaceGetPresetArrayTask

`Gallop.RoomMatchRaceGetPresetArrayTask$Deserialize @0x5701be0` | 模式：? | key 数：0

## RoomMatchRaceSavePresetRequest

`Gallop.MsgPack.Formatters.RoomMatchRaceSavePresetRequestFormatter$Deserialize @0x5705664` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | preset_info_array |

读类型：nested, int64, int32

## RoomMatchRaceSavePresetResponse

`Gallop.MsgPack.Formatters.RoomMatchRaceSavePresetResponseFormatter$Deserialize @0x57069a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchRaceSavePresetResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchRaceSavePresetResponse_CommonResponseFormatter$Deserialize @0x5707144` | 模式：Map | key 数：0

读类型：nested

## RoomMatchRaceSavePresetTask

`Gallop.RoomMatchRaceSavePresetTask$Deserialize @0x5707d5c` | 模式：? | key 数：0

## RoomMatchRaceStartRequest

`Gallop.MsgPack.Formatters.RoomMatchRaceStartRequestFormatter$Deserialize @0x57097ac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |

读类型：int32, nested, int64

## CircleChatSendItemRequestRequest

`Gallop.MsgPack.Formatters.CircleChatSendItemRequestRequestFormatter$Deserialize @0x5710000` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |

读类型：int32, nested, int64

## CircleChatSendItemRequestResponse

`Gallop.MsgPack.Formatters.CircleChatSendItemRequestResponseFormatter$Deserialize @0x5711288` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleChatSendItemRequestResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleChatSendItemRequestResponse_CommonResponseFormatter$Deserialize @0x5712310` | 模式：Map | key 数：0

读类型：nested, int32

## CircleChatSendItemRequestTask

`Gallop.CircleChatSendItemRequestTask$Deserialize @0x571342c` | 模式：? | key 数：0

## CircleChatSendMessageRequest

`Gallop.MsgPack.Formatters.CircleChatSendMessageRequestFormatter$Deserialize @0x5714f98` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | message |

读类型：nested, int64, int32

## CircleChatSendMessageResponse

`Gallop.MsgPack.Formatters.CircleChatSendMessageResponseFormatter$Deserialize @0x57162c4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleChatSendMessageResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleChatSendMessageResponse_CommonResponseFormatter$Deserialize @0x57171f4` | 模式：Map | key 数：0

读类型：nested, int32

## CircleChatSendMessageTask

`Gallop.CircleChatSendMessageTask$Deserialize @0x5718244` | 模式：? | key 数：0

## CircleChatSendStampRequest

`Gallop.MsgPack.Formatters.CircleChatSendStampRequestFormatter$Deserialize @0x5719d38` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | stamp_id |

读类型：int32, nested, int64

## CircleChatSendStampResponse

`Gallop.MsgPack.Formatters.CircleChatSendStampResponseFormatter$Deserialize @0x571afc0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## CircleChatSendStampResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleChatSendStampResponse_CommonResponseFormatter$Deserialize @0x571bef0` | 模式：? | key 数：0

## CircleChatSendStampTask

`Gallop.CircleChatSendStampTask$Deserialize @0x571cf40` | 模式：? | key 数：2

## CircleChatUser

`Gallop.MsgPack.Formatters.CircleChatUserFormatter$Deserialize @0x571d728` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | name |
| 2 | leader_chara_id |
| 3 | leader_chara_dress_id |

## CircleCheckJoinRequest

`Gallop.MsgPack.Formatters.CircleCheckJoinRequestFormatter$Deserialize @0x571f364` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CircleCheckJoinResponse

`Gallop.MsgPack.Formatters.CircleCheckJoinResponseFormatter$Deserialize @0x57205a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleCheckJoinResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleCheckJoinResponse_CommonResponseFormatter$Deserialize @0x5720c90` | 模式：Map | key 数：0

读类型：int32, bool

## CircleCheckJoinTask

`Gallop.CircleCheckJoinTask$Deserialize @0x5721870` | 模式：? | key 数：0

## CircleConditionalSearchRequest

`Gallop.MsgPack.Formatters.CircleConditionalSearchRequestFormatter$Deserialize @0x572358c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | keyword |
| 1 | join_style |
| 2 | policy |
| 3 | member_num |

读类型：nested, int64, int32

## SingleModeTeamMultiRaceReserveResponse

`Gallop.MsgPack.Formatters.SingleModeTeamMultiRaceReserveResponseFormatter$Deserialize @0x5736130` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamMultiRaceReserveResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamMultiRaceReserveResponse_CommonResponseFormatter$Deserialize @0x57368cc` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamMultiRaceReserveTask

`Gallop.SingleModeTeamMultiRaceReserveTask$Deserialize @0x573758c` | 模式：? | key 数：2

## SingleModeTeamOpponentList

`Gallop.MsgPack.Formatters.SingleModeTeamOpponentListFormatter$Deserialize @0x5737fac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_race_set_id |
| 1 | team_power |
| 2 | team_rank |
| 3 | team_data_array |
| 4 | win_up_rank |
| 5 | lose_down_rank |
| 6 | draw_rank |

读类型：int32, nested

## SingleModeTeamOpponentListRequest

`Gallop.MsgPack.Formatters.SingleModeTeamOpponentListRequestFormatter$Deserialize @0x5739d6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeTeamOpponentListResponse

`Gallop.MsgPack.Formatters.SingleModeTeamOpponentListResponseFormatter$Deserialize @0x573aff4` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeTeamOpponentListResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamOpponentListResponse_CommonResponseFormatter$Deserialize @0x573b790` | 模式：? | key 数：0

## SingleModeTeamOpponentListTask

`Gallop.SingleModeTeamOpponentListTask$Deserialize @0x573c3a8` | 模式：? | key 数：0

## SingleModeTeamRaceAnalyzeRequest

`Gallop.MsgPack.Formatters.SingleModeTeamRaceAnalyzeRequestFormatter$Deserialize @0x574152c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeTeamRaceAnalyzeResponse

`Gallop.MsgPack.Formatters.SingleModeTeamRaceAnalyzeResponseFormatter$Deserialize @0x57427e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamRaceAnalyzeResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamRaceAnalyzeResponse_CommonResponseFormatter$Deserialize @0x5742f80` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamRaceAnalyzeTask

`Gallop.SingleModeTeamRaceAnalyzeTask$Deserialize @0x5743b98` | 模式：? | key 数：2

## SingleModeTeamRaceCharaResult

`Gallop.MsgPack.Formatters.SingleModeTeamRaceCharaResultFormatter$Deserialize @0x57444f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | frame_order |
| 1 | chara_id |
| 2 | npc_id |
| 3 | team_id |
| 4 | finish_order |
| 5 | finish_time |
| 6 | popularity |

读类型：int32

## SingleModeTeamRaceEndRequest

`Gallop.MsgPack.Formatters.SingleModeTeamRaceEndRequestFormatter$Deserialize @0x5746230` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeTeamRaceEndResponse

`Gallop.MsgPack.Formatters.SingleModeTeamRaceEndResponseFormatter$Deserialize @0x57474b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamRaceEndResponse_CommonResponseFormatter$Deserialize @0x5748b60` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamRaceEndTask

`Gallop.SingleModeTeamRaceEndTask$Deserialize @0x574a00c` | 模式：? | key 数：0

## SingleModeTeamRaceEntryRequest

`Gallop.MsgPack.Formatters.SingleModeTeamRaceEntryRequestFormatter$Deserialize @0x574bbc0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

## SingleModeTeamRaceEntryResponse

`Gallop.MsgPack.Formatters.SingleModeTeamRaceEntryResponseFormatter$Deserialize @0x574ce78` | 模式：? | key 数：1

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeTeamRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamRaceEntryResponse_CommonResponseFormatter$Deserialize @0x574db90` | 模式：? | key 数：1

## SingleModeTeamRaceEntryTask

`Gallop.SingleModeTeamRaceEntryTask$Deserialize @0x574eae4` | 模式：? | key 数：0

## SingleModeTeamRaceHistory

`Gallop.MsgPack.Formatters.SingleModeTeamRaceHistoryFormatter$Deserialize @0x574f20c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |
| 1 | turn |
| 2 | team_race_set_id |
| 3 | result_state |

读类型：int32

## SingleModeTeamRaceOutRequest

`Gallop.MsgPack.Formatters.SingleModeTeamRaceOutRequestFormatter$Deserialize @0x5750d90` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeArcRaceEndResponse

`Gallop.MsgPack.Formatters.SingleModeArcRaceEndResponseFormatter$Deserialize @0x5779fb8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcRaceEndResponse_CommonResponseFormatter$Deserialize @0x577b660` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcRaceEndTask

`Gallop.SingleModeArcRaceEndTask$Deserialize @0x577cbb4` | 模式：? | key 数：0

## SingleModeArcRaceEntryRequest

`Gallop.MsgPack.Formatters.SingleModeArcRaceEntryRequestFormatter$Deserialize @0x577e768` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeArcRaceEntryResponse

`Gallop.MsgPack.Formatters.SingleModeArcRaceEntryResponseFormatter$Deserialize @0x577fa20` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcRaceEntryResponse_CommonResponseFormatter$Deserialize @0x5780738` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcRaceEntryTask

`Gallop.SingleModeArcRaceEntryTask$Deserialize @0x578168c` | 模式：? | key 数：2

## SingleModeArcRaceHistory

`Gallop.MsgPack.Formatters.SingleModeArcRaceHistoryFormatter$Deserialize @0x5781cfc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |
| 1 | turn |
| 2 | result_rank |

读类型：int32

## SingleModeArcRaceOutRequest

`Gallop.MsgPack.Formatters.SingleModeArcRaceOutRequestFormatter$Deserialize @0x5783928` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeArcRaceOutResponse

`Gallop.MsgPack.Formatters.SingleModeArcRaceOutResponseFormatter$Deserialize @0x5784bb0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcRaceOutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcRaceOutResponse_CommonResponseFormatter$Deserialize @0x5785768` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcRaceOutTask

`Gallop.SingleModeArcRaceOutTask$Deserialize @0x57865e4` | 模式：? | key 数：0

## SingleModeArcRaceStartRequest

`Gallop.MsgPack.Formatters.SingleModeArcRaceStartRequestFormatter$Deserialize @0x5788198` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_short |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeArcRaceStartResponse

`Gallop.MsgPack.Formatters.SingleModeArcRaceStartResponseFormatter$Deserialize @0x5789450` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcRaceStartResponse_CommonResponseFormatter$Deserialize @0x5789eb0` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcRaceStartTask

`Gallop.SingleModeArcRaceStartTask$Deserialize @0x578ac6c` | 模式：? | key 数：0

## SingleModeArcRival

`Gallop.MsgPack.Formatters.SingleModeArcRivalFormatter$Deserialize @0x578bba4` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | speed |
| 2 | stamina |
| 3 | power |
| 4 | guts |
| 5 | wiz |
| 6 | command_id |
| 7 | rival_boost |
| 8 | star_lv |
| 9 | rank |
| 10 | approval_point |
| 11 | potential_array |
| 12 | selection_peff_array |

## SingleModeArcSelectionExecRequest

`Gallop.MsgPack.Formatters.SingleModeArcSelectionExecRequestFormatter$Deserialize @0x578e518` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

## SingleModeArcSelectionExecResponse

`Gallop.MsgPack.Formatters.SingleModeArcSelectionExecResponseFormatter$Deserialize @0x578f7a0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcSelectionExecResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcSelectionExecResponse_CommonResponseFormatter$Deserialize @0x57908c8` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcSelectionExecTask

`Gallop.SingleModeArcSelectionExecTask$Deserialize @0x5791a5c` | 模式：? | key 数：2

## SingleModeArcSelectionInfo

`Gallop.MsgPack.Formatters.SingleModeArcSelectionInfoFormatter$Deserialize @0x5792424` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | all_win_approval_point |
| 1 | params_inc_dec_info_array |
| 2 | selection_rival_info_array |
| 3 | is_special_match |
| 4 | bonus_params_inc_dec_info_array |

读类型：int32, nested

## SingleModeArcSelectionResultInfo

`Gallop.MsgPack.Formatters.SingleModeArcSelectionResultInfoFormatter$Deserialize @0x5792d18` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | result |

读类型：int32

## SingleModeArcSelectionRivalInfo

`Gallop.MsgPack.Formatters.SingleModeArcSelectionRivalInfoFormatter$Deserialize @0x5793698` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | mark |
| 2 | win_approval_point |
| 3 | lose_approval_point |
| 4 | rival_win_approval_point |
| 5 | rival_lose_approval_point |

读类型：int32

## SingleModeFreeUseItemInfo

`Gallop.MsgPack.Formatters.SingleModeFreeUseItemInfoFormatter$Deserialize @0x5793f04` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |
| 1 | use_num |
| 2 | current_num |

读类型：int32

## SingleModeFreeUserItem

`Gallop.MsgPack.Formatters.SingleModeFreeUserItemFormatter$Deserialize @0x57945ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |
| 1 | num |

读类型：int32, nested

## SingleModeFriendSupportCard

`Gallop.MsgPack.Formatters.SingleModeFriendSupportCardFormatter$Deserialize @0x5794ddc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | summary_user_info_array |
| 1 | support_card_data_array |

读类型：nested

## SingleModeFriendSupportCardInfo

`Gallop.MsgPack.Formatters.SingleModeFriendSupportCardInfoFormatter$Deserialize @0x5795584` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | support_card_id |

读类型：int32, int64

## SingleModeGainSkillUpgrade

`Gallop.MsgPack.Formatters.SingleModeGainSkillUpgradeFormatter$Deserialize @0x5795c18` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | upgrade_type |
| 1 | skill_id |

读类型：int32

## SingleModeGainSkillsRequest

`Gallop.MsgPack.Formatters.SingleModeGainSkillsRequestFormatter$Deserialize @0x579794c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gain_skill_info_array |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeGainSkillsResponse

`Gallop.MsgPack.Formatters.SingleModeGainSkillsResponseFormatter$Deserialize @0x5798cdc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeGainSkillsResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeGainSkillsResponse_CommonResponseFormatter$Deserialize @0x579973c` | 模式：Map | key 数：0

读类型：nested

## SingleModeGainSkillsTask

`Gallop.SingleModeGainSkillsTask$Deserialize @0x579a4f8` | 模式：? | key 数：0

## SingleModeGetChoiceRewardRequest

`Gallop.MsgPack.Formatters.SingleModeGetChoiceRewardRequestFormatter$Deserialize @0x579bfec` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |

## SingleModeGetChoiceRewardResponse

`Gallop.MsgPack.Formatters.SingleModeGetChoiceRewardResponseFormatter$Deserialize @0x579d274` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeGetChoiceRewardResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeGetChoiceRewardResponse_CommonResponseFormatter$Deserialize @0x579da10` | 模式：? | key 数：0

## SingleModeGetChoiceRewardTask

`Gallop.SingleModeGetChoiceRewardTask$Deserialize @0x579e628` | 模式：? | key 数：0

## SingleModeHomeInfo

`Gallop.MsgPack.Formatters.SingleModeHomeInfoFormatter$Deserialize @0x579f320` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_info_array |
| 1 | race_entry_restriction |
| 2 | disable_command_id_array |
| 3 | available_continue_num |
| 4 | available_free_continue_num |
| 5 | free_continue_num |
| 6 | free_continue_time |
| 7 | continue_unlock_flag |
| 8 | shortened_race_state |
| 9 | special_home_id |

读类型：nested, int32, int64, bool

## SingleModeInfo

`Gallop.MsgPack.Formatters.SingleModeInfoFormatter$Deserialize @0x579fe00` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | month |
| 1 | total_turn |
| 2 | room_num |

读类型：int32

## SingleModeLiveChangeRunningStyleRequest

`Gallop.MsgPack.Formatters.SingleModeLiveChangeRunningStyleRequestFormatter$Deserialize @0x57a4b08` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | running_style |
| 2 | current_turn |

读类型：int32, nested, int64

## SingleModeLiveChangeRunningStyleResponse

`Gallop.MsgPack.Formatters.SingleModeLiveChangeRunningStyleResponseFormatter$Deserialize @0x57a5e50` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveChangeRunningStyleResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveChangeRunningStyleResponse_CommonResponseFormatter$Deserialize @0x57a6440` | 模式：Map | key 数：0

## SingleModeLiveChangeRunningStyleTask

`Gallop.SingleModeLiveChangeRunningStyleTask$Deserialize @0x57a6f68` | 模式：? | key 数：0

## SingleModeLiveChangeShortCutRequest

`Gallop.MsgPack.Formatters.SingleModeLiveChangeShortCutRequestFormatter$Deserialize @0x57a8ba4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | short_cut_state |
| 1 | current_turn |
| 2 | is_non_short_cut_unchecked_event |

读类型：int32, nested, int64

## SingleModeLiveChangeShortCutResponse

`Gallop.MsgPack.Formatters.SingleModeLiveChangeShortCutResponseFormatter$Deserialize @0x57a9eec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveChangeShortCutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveChangeShortCutResponse_CommonResponseFormatter$Deserialize @0x57aa94c` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveChangeShortCutTask

`Gallop.SingleModeLiveChangeShortCutTask$Deserialize @0x57ab708` | 模式：? | key 数：0

## SingleModeLiveCheckEventRequest

`Gallop.MsgPack.Formatters.SingleModeLiveCheckEventRequestFormatter$Deserialize @0x57ad360` | 模式：? | key 数：6

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | chara_id |
| 2 | choice_number |
| 3 | current_turn |

## SingleModeLiveRaceEndResponse

`Gallop.MsgPack.Formatters.SingleModeLiveRaceEndResponseFormatter$Deserialize @0x57af6d4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveRaceEndResponse_CommonResponseFormatter$Deserialize @0x57b0d7c` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveRaceEndTask

`Gallop.SingleModeLiveRaceEndTask$Deserialize @0x57b22d0` | 模式：? | key 数：0

## SingleModeLiveRaceEntryRequest

`Gallop.MsgPack.Formatters.SingleModeLiveRaceEntryRequestFormatter$Deserialize @0x57b3e84` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeLiveRaceEntryResponse

`Gallop.MsgPack.Formatters.SingleModeLiveRaceEntryResponseFormatter$Deserialize @0x57b513c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveRaceEntryResponse_CommonResponseFormatter$Deserialize @0x57b5e54` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveRaceEntryTask

`Gallop.SingleModeLiveRaceEntryTask$Deserialize @0x57b6da8` | 模式：? | key 数：0

## SingleModeLiveRaceOutRequest

`Gallop.MsgPack.Formatters.SingleModeLiveRaceOutRequestFormatter$Deserialize @0x57b889c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeLiveRaceOutResponse

`Gallop.MsgPack.Formatters.SingleModeLiveRaceOutResponseFormatter$Deserialize @0x57b9b24` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveRaceOutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveRaceOutResponse_CommonResponseFormatter$Deserialize @0x57ba6dc` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveRaceOutTask

`Gallop.SingleModeLiveRaceOutTask$Deserialize @0x57bb558` | 模式：? | key 数：8

## SingleModeLiveRaceStartRequest

`Gallop.MsgPack.Formatters.SingleModeLiveRaceStartRequestFormatter$Deserialize @0x57bd10c` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | is_short |
| 1 | current_turn |

## SingleModeLiveRaceStartResponse

`Gallop.MsgPack.Formatters.SingleModeLiveRaceStartResponseFormatter$Deserialize @0x57be3c4` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeLiveRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveRaceStartResponse_CommonResponseFormatter$Deserialize @0x57becc4` | 模式：? | key 数：0

## SingleModeLiveRaceStartTask

`Gallop.SingleModeLiveRaceStartTask$Deserialize @0x57bf9a8` | 模式：? | key 数：0

## SingleModeLiveReserveSquareRequest

`Gallop.MsgPack.Formatters.SingleModeLiveReserveSquareRequestFormatter$Deserialize @0x57c155c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | square_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeLiveReserveSquareResponse

`Gallop.MsgPack.Formatters.SingleModeLiveReserveSquareResponseFormatter$Deserialize @0x57c2814` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveReserveSquareResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveReserveSquareResponse_CommonResponseFormatter$Deserialize @0x57c2e04` | 模式：Map | key 数：0

## SingleModeLiveReserveSquareTask

`Gallop.SingleModeLiveReserveSquareTask$Deserialize @0x57c392c` | 模式：? | key 数：0

## SingleModeLiveStartRequest

`Gallop.MsgPack.Formatters.SingleModeLiveStartRequestFormatter$Deserialize @0x57c5874` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | start_chara |
| 1 | tp_info |
| 2 | current_money |
| 3 | use_tp |
| 4 | current_succession_rank_point |

读类型：nested, int32

## SingleModeLiveStartResponse

`Gallop.MsgPack.Formatters.SingleModeLiveStartResponseFormatter$Deserialize @0x57c6d04` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveStartResponse_CommonResponseFormatter$Deserialize @0x57c7604` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveStartTask

`Gallop.SingleModeLiveStartTask$Deserialize @0x57c82e8` | 模式：? | key 数：0

## SingleModeLiveTrainingBonus

`Gallop.MsgPack.Formatters.SingleModeLiveTrainingBonusFormatter$Deserialize @0x57c8cec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_type |
| 1 | effect_value |

读类型：int32

## SingleModeLoadCommon

`Gallop.MsgPack.Formatters.SingleModeLoadCommonFormatter$Deserialize @0x57caf98` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_info |
| 1 | race_condition_array |
| 2 | unchecked_event_array |
| 3 | home_info |
| 4 | race_history |
| 5 | win_saddle_id_array |
| 6 | effected_factor_array |
| 7 | race_start_info |
| 8 | race_scenario |
| 9 | race_reward_info |
| 10 | add_trophy_info |
| 11 | trophy_reward_info |
| 12 | prev_chara_grade |
| 13 | race_add_reward_info |
| 14 | reserved_race_array |
| 15 | mission_list |
| 16 | story_event_mission_list |
| 17 | start_dress_info |
| 18 | story_event_chara_bonus_list |
| 19 | resume_factor_select |
| 20 | race_random_program_array |
| 21 | race_reward_limit_more_list |

## BumaPaymentFinishResponse

`Gallop.MsgPack.Formatters.BumaPaymentFinishResponseFormatter$Deserialize @0x57cd794` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## BumaPaymentFinishResponse_CommonResponse

`Gallop.MsgPack.Formatters.BumaPaymentFinishResponse_CommonResponseFormatter$Deserialize @0x57cee9c` | 模式：? | key 数：0

## BumaPaymentFinishTask

`Gallop.BumaPaymentFinishTask$Deserialize @0x57d0354` | 模式：? | key 数：0

## BumaPaymentGetUserPurchaseSummaryRequest

`Gallop.MsgPack.Formatters.BumaPaymentGetUserPurchaseSummaryRequestFormatter$Deserialize @0x57d1d88` | 模式：Map | key 数：0

读类型：int64, nested, int32

## BumaPaymentGetUserPurchaseSummaryResponse

`Gallop.MsgPack.Formatters.BumaPaymentGetUserPurchaseSummaryResponseFormatter$Deserialize @0x57d2fc8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## BumaPaymentGetUserPurchaseSummaryResponse_CommonResponse

`Gallop.MsgPack.Formatters.BumaPaymentGetUserPurchaseSummaryResponse_CommonResponseFormatter$Deserialize @0x57d3764` | 模式：Map | key 数：0

读类型：nested

## BumaPaymentGetUserPurchaseSummaryTask

`Gallop.BumaPaymentGetUserPurchaseSummaryTask$Deserialize @0x57d437c` | 模式：? | key 数：0

## BumaPaymentItemListRequest

`Gallop.MsgPack.Formatters.BumaPaymentItemListRequestFormatter$Deserialize @0x57d5db0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## BumaPaymentItemListResponse

`Gallop.MsgPack.Formatters.BumaPaymentItemListResponseFormatter$Deserialize @0x57d6ff0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## BumaPaymentItemListResponse_CommonResponse

`Gallop.MsgPack.Formatters.BumaPaymentItemListResponse_CommonResponseFormatter$Deserialize @0x57d7f20` | 模式：Map | key 数：0

读类型：nested, int32

## BumaPaymentItemListTask

`Gallop.BumaPaymentItemListTask$Deserialize @0x57d8f70` | 模式：? | key 数：0

## BumaPaymentStartRequest

`Gallop.MsgPack.Formatters.BumaPaymentStartRequestFormatter$Deserialize @0x57daadc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | product_id |

读类型：nested, int64, int32

## BumaPaymentStartResponse

`Gallop.MsgPack.Formatters.BumaPaymentStartResponseFormatter$Deserialize @0x57dbe08` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## BumaPaymentStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.BumaPaymentStartResponse_CommonResponseFormatter$Deserialize @0x57dcb18` | 模式：? | key 数：0

## BumaPaymentStartTask

`Gallop.BumaPaymentStartTask$Deserialize @0x57dd9c0` | 模式：? | key 数：2

## BumaPaymentUserPurchaseSummary

`Gallop.MsgPack.Formatters.BumaPaymentUserPurchaseSummaryFormatter$Deserialize @0x57de030` | 模式：? | key 数：5

| key | 字段名 |
|---|---|
| 0 | product_name |
| 1 | purchase_times |

## BumaSDKCloseAccountInfo

`Gallop.MsgPack.Formatters.BumaSDKCloseAccountInfoFormatter$Deserialize @0x57deb08` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | role_name |
| 1 | server_name |
| 2 | level |
| 3 | time |

## UltimateRaceIndexResponse

`Gallop.MsgPack.Formatters.UltimateRaceIndexResponseFormatter$Deserialize @0x57e61b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UltimateRaceIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.UltimateRaceIndexResponse_CommonResponseFormatter$Deserialize @0x57e6954` | 模式：Map | key 数：0

读类型：nested

## UltimateRaceIndexTask

`Gallop.UltimateRaceIndexTask$Deserialize @0x57e7614` | 模式：? | key 数：2

## UltimateRaceLoadInfo

`Gallop.MsgPack.Formatters.UltimateRaceLoadInfoFormatter$Deserialize @0x57e7d3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | state |
| 2 | new_flag |
| 3 | resume_trained_chara_id |

读类型：int32, bool

## UltimateRaceRaceEntryRequest

`Gallop.MsgPack.Formatters.UltimateRaceRaceEntryRequestFormatter$Deserialize @0x57eaa84` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | ultimate_race_id |
| 1 | trained_chara_id |

读类型：int32, nested, int64

## UltimateRaceRaceEntryResponse

`Gallop.MsgPack.Formatters.UltimateRaceRaceEntryResponseFormatter$Deserialize @0x57ebd3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UltimateRaceRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.UltimateRaceRaceEntryResponse_CommonResponseFormatter$Deserialize @0x57ec94c` | 模式：Map | key 数：0

读类型：nested, int32

## UltimateRaceRaceEntryTask

`Gallop.UltimateRaceRaceEntryTask$Deserialize @0x57ed704` | 模式：? | key 数：0

## UltimateRaceRaceStartRequest

`Gallop.MsgPack.Formatters.UltimateRaceRaceStartRequestFormatter$Deserialize @0x57ef2b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | running_style |
| 1 | is_short |

读类型：int32, nested, int64

## UltimateRaceRaceStartResponse

`Gallop.MsgPack.Formatters.UltimateRaceRaceStartResponseFormatter$Deserialize @0x57f0570` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UltimateRaceRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.UltimateRaceRaceStartResponse_CommonResponseFormatter$Deserialize @0x57f0dd0` | 模式：Map | key 数：0

读类型：int32, nested

## UltimateRaceRaceStartTask

`Gallop.UltimateRaceRaceStartTask$Deserialize @0x57f1a2c` | 模式：? | key 数：0

## UltimateRaceReflectItemEffectRequest

`Gallop.MsgPack.Formatters.UltimateRaceReflectItemEffectRequestFormatter$Deserialize @0x57f3574` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id_array |

读类型：nested, int64, int32

## UltimateRaceReflectItemEffectResponse

`Gallop.MsgPack.Formatters.UltimateRaceReflectItemEffectResponseFormatter$Deserialize @0x57f48b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UltimateRaceReflectItemEffectResponse_CommonResponse

`Gallop.MsgPack.Formatters.UltimateRaceReflectItemEffectResponse_CommonResponseFormatter$Deserialize @0x57f53f0` | 模式：Map | key 数：0

读类型：int32, nested

## UltimateRaceReflectItemEffectTask

`Gallop.UltimateRaceReflectItemEffectTask$Deserialize @0x57f61ac` | 模式：? | key 数：0

## UltimateRaceReplayCheckRequest

`Gallop.MsgPack.Formatters.UltimateRaceReplayCheckRequestFormatter$Deserialize @0x57f7be0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## UltimateRaceReplayCheckResponse

`Gallop.MsgPack.Formatters.UltimateRaceReplayCheckResponseFormatter$Deserialize @0x57f8e20` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UltimateRaceReplayCheckResponse_CommonResponse

`Gallop.MsgPack.Formatters.UltimateRaceReplayCheckResponse_CommonResponseFormatter$Deserialize @0x57f9918` | 模式：Map | key 数：0

读类型：nested, int32

## UltimateRaceReplayCheckTask

`Gallop.UltimateRaceReplayCheckTask$Deserialize @0x57fa710` | 模式：? | key 数：0

## UltimateRaceResumeRequest

`Gallop.MsgPack.Formatters.UltimateRaceResumeRequestFormatter$Deserialize @0x57fc144` | 模式：Map | key 数：0

读类型：int64, nested, int32

## UltimateRaceResumeResponse

`Gallop.MsgPack.Formatters.UltimateRaceResumeResponseFormatter$Deserialize @0x57fd384` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UltimateRaceResumeResponse_CommonResponse

`Gallop.MsgPack.Formatters.UltimateRaceResumeResponse_CommonResponseFormatter$Deserialize @0x57fe3cc` | 模式：Map | key 数：0

读类型：nested, int32

## UltimateRaceResumeTask

`Gallop.UltimateRaceResumeTask$Deserialize @0x57ff3a8` | 模式：? | key 数：0

## CourseSetInfo

`Gallop.MsgPack.Formatters.CourseSetInfoFormatter$Deserialize @0x5810278` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_id |
| 1 | course_set |

读类型：int32

## CircleConditionalSearchResponse

`Gallop.MsgPack.Formatters.CircleConditionalSearchResponseFormatter$Deserialize @0x5813c70` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleConditionalSearchResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleConditionalSearchResponse_CommonResponseFormatter$Deserialize @0x58146d0` | 模式：Map | key 数：0

读类型：nested

## CircleConditionalSearchTask

`Gallop.CircleConditionalSearchTask$Deserialize @0x5815534` | 模式：? | key 数：0

## CircleDetailRequest

`Gallop.MsgPack.Formatters.CircleDetailRequestFormatter$Deserialize @0x5817478` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | circle_id |
| 1 | no_join_user |

读类型：int32, nested, int64

## CircleDetailResponse

`Gallop.MsgPack.Formatters.CircleDetailResponseFormatter$Deserialize @0x58187a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleDetailResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleDetailResponse_CommonResponseFormatter$Deserialize @0x581996c` | 模式：Map | key 数：0

读类型：nested, int32

## CircleDetailTask

`Gallop.CircleDetailTask$Deserialize @0x581aba8` | 模式：? | key 数：0

## CircleDirectRequest

`Gallop.MsgPack.Formatters.CircleDirectRequestFormatter$Deserialize @0x581c5dc` | 模式：? | key 数：0

## CircleDirectResponse

`Gallop.MsgPack.Formatters.CircleDirectResponseFormatter$Deserialize @0x581d81c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## CircleDirectResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleDirectResponse_CommonResponseFormatter$Deserialize @0x581e13c` | 模式：? | key 数：0

## CircleDirectTask

`Gallop.CircleDirectTask$Deserialize @0x581ede4` | 模式：? | key 数：0

## CircleGetPostPartnerDataRequest

`Gallop.MsgPack.Formatters.CircleGetPostPartnerDataRequestFormatter$Deserialize @0x58208b4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CircleGetPostPartnerDataResponse

`Gallop.MsgPack.Formatters.CircleGetPostPartnerDataResponseFormatter$Deserialize @0x5821af4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleGetPostPartnerDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleGetPostPartnerDataResponse_CommonResponseFormatter$Deserialize @0x5822290` | 模式：Map | key 数：0

读类型：nested

## CircleGetPostPartnerDataTask

`Gallop.CircleGetPostPartnerDataTask$Deserialize @0x5822ea8` | 模式：? | key 数：0

## CircleGetProfileCardInfoRequest

`Gallop.MsgPack.Formatters.CircleGetProfileCardInfoRequestFormatter$Deserialize @0x58248dc` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CircleGetProfileCardInfoResponse

`Gallop.MsgPack.Formatters.CircleGetProfileCardInfoResponseFormatter$Deserialize @0x5825b1c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleGetProfileCardInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleGetProfileCardInfoResponse_CommonResponseFormatter$Deserialize @0x58268cc` | 模式：Map | key 数：0

读类型：nested, int32

## CircleGetProfileCardInfoTask

`Gallop.CircleGetProfileCardInfoTask$Deserialize @0x582785c` | 模式：? | key 数：0

## CircleGetRankingTopRequest

`Gallop.MsgPack.Formatters.CircleGetRankingTopRequestFormatter$Deserialize @0x5829500` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | year |
| 1 | month |

读类型：nested, int64, int32

## CircleGetRankingTopResponse

`Gallop.MsgPack.Formatters.CircleGetRankingTopResponseFormatter$Deserialize @0x582a8dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleGetRankingTopResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleGetRankingTopResponse_CommonResponseFormatter$Deserialize @0x582b3f4` | 模式：? | key 数：0

## CircleGetRankingTopTask

`Gallop.CircleGetRankingTopTask$Deserialize @0x582c254` | 模式：? | key 数：0

## CircleInfoAtFriend

`Gallop.MsgPack.Formatters.CircleInfoAtFriendFormatter$Deserialize @0x582d058` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | circle_id |
| 1 | name |
| 2 | monthly_rank |

## CircleInfo

`Gallop.MsgPack.Formatters.CircleInfoFormatter$Deserialize @0x582dde4` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | circle_id |
| 1 | leader_viewer_id |
| 2 | name |
| 3 | comment |
| 4 | member_num |
| 5 | join_style |
| 6 | policy |
| 7 | make_time |

## LegendRaceRaceStartRequest

`Gallop.MsgPack.Formatters.LegendRaceRaceStartRequestFormatter$Deserialize @0x5844a6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | running_style |
| 1 | is_short |

读类型：int32, nested, int64

## LegendRaceRaceStartResponse

`Gallop.MsgPack.Formatters.LegendRaceRaceStartResponseFormatter$Deserialize @0x5845d24` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## LegendRaceRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.LegendRaceRaceStartResponse_CommonResponseFormatter$Deserialize @0x5846644` | 模式：Map | key 数：0

读类型：nested, int32

## LegendRaceRaceStartTask

`Gallop.LegendRaceRaceStartTask$Deserialize @0x58472ec` | 模式：? | key 数：0

## LegendRaceRecoveryTicketRequest

`Gallop.MsgPack.Formatters.LegendRaceRecoveryTicketRequestFormatter$Deserialize @0x5848de0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | client_coin_num |

读类型：int32, nested, int64

## LegendRaceRecoveryTicketResponse

`Gallop.MsgPack.Formatters.LegendRaceRecoveryTicketResponseFormatter$Deserialize @0x584a068` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## LegendRaceRecoveryTicketResponse_CommonResponse

`Gallop.MsgPack.Formatters.LegendRaceRecoveryTicketResponse_CommonResponseFormatter$Deserialize @0x584aa28` | 模式：Map | key 数：0

读类型：nested, int32

## LegendRaceRecoveryTicketTask

`Gallop.LegendRaceRecoveryTicketTask$Deserialize @0x584b75c` | 模式：? | key 数：0

## LegendRaceReflectItemEffectRequest

`Gallop.MsgPack.Formatters.LegendRaceReflectItemEffectRequestFormatter$Deserialize @0x584d2f0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id_array |

## LegendRaceReflectItemEffectResponse

`Gallop.MsgPack.Formatters.LegendRaceReflectItemEffectResponseFormatter$Deserialize @0x584e634` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## LegendRaceReflectItemEffectResponse_CommonResponse

`Gallop.MsgPack.Formatters.LegendRaceReflectItemEffectResponse_CommonResponseFormatter$Deserialize @0x584f16c` | 模式：Map | key 数：0

读类型：int32, nested

## LegendRaceReflectItemEffectTask

`Gallop.LegendRaceReflectItemEffectTask$Deserialize @0x584ff28` | 模式：? | key 数：0

## LegendRaceReplayCheckRequest

`Gallop.MsgPack.Formatters.LegendRaceReplayCheckRequestFormatter$Deserialize @0x5851abc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_result_array |

读类型：nested, int64, int32

## LegendRaceReplayCheckResponse

`Gallop.MsgPack.Formatters.LegendRaceReplayCheckResponseFormatter$Deserialize @0x5852e00` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## LegendRaceReplayCheckResponse_CommonResponse

`Gallop.MsgPack.Formatters.LegendRaceReplayCheckResponse_CommonResponseFormatter$Deserialize @0x5853f08` | 模式：Map | key 数：0

读类型：int32, nested

## LegendRaceReplayCheckTask

`Gallop.LegendRaceReplayCheckTask$Deserialize @0x5855044` | 模式：? | key 数：0

## LegendRaceResetRequest

`Gallop.MsgPack.Formatters.LegendRaceResetRequestFormatter$Deserialize @0x5856a78` | 模式：Map | key 数：0

读类型：int64, nested, int32

## LegendRaceResetResponse

`Gallop.MsgPack.Formatters.LegendRaceResetResponseFormatter$Deserialize @0x5857cb8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## LegendRaceResetResponse_CommonResponse

`Gallop.MsgPack.Formatters.LegendRaceResetResponse_CommonResponseFormatter$Deserialize @0x58583a4` | 模式：Map | key 数：0

读类型：int32

## LegendRaceResetTask

`Gallop.LegendRaceResetTask$Deserialize @0x5858f28` | 模式：? | key 数：0

## LegendRaceResumeRequest

`Gallop.MsgPack.Formatters.LegendRaceResumeRequestFormatter$Deserialize @0x585bb38` | 模式：? | key 数：2

## RoomMatchCreateRoomRequest

`Gallop.MsgPack.Formatters.RoomMatchCreateRoomRequestFormatter$Deserialize @0x5860160` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_instance_id |
| 1 | room_name |
| 2 | message |
| 3 | entry_num |
| 4 | start_time_type |
| 5 | is_allow_watching |
| 6 | private_entry_type |
| 7 | private_entry_num |
| 8 | season |
| 9 | weather |
| 10 | ground_condition |
| 11 | race_time |
| 12 | motivation |
| 13 | restriction |
| 14 | restriction_type |
| 15 | entry_chara_array |
| 16 | exec_time |
| 17 | restrict_chara_info_array |
| 18 | is_allow_display_flag |

读类型：int32, nested, int64

## RoomMatchCreateRoomResponse

`Gallop.MsgPack.Formatters.RoomMatchCreateRoomResponseFormatter$Deserialize @0x5861acc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchCreateRoomResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchCreateRoomResponse_CommonResponseFormatter$Deserialize @0x586248c` | 模式：Map | key 数：0

读类型：nested, int32

## RoomMatchCreateRoomSimpleRequest

`Gallop.MsgPack.Formatters.RoomMatchCreateRoomSimpleRequestFormatter$Deserialize @0x586466c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_instance_id |
| 1 | room_name |
| 2 | message |
| 3 | entry_chara_array |
| 4 | exec_time |

读类型：int32, nested, int64

## RoomMatchCreateRoomSimpleResponse

`Gallop.MsgPack.Formatters.RoomMatchCreateRoomSimpleResponseFormatter$Deserialize @0x5865b58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchCreateRoomSimpleResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchCreateRoomSimpleResponse_CommonResponseFormatter$Deserialize @0x5866518` | 模式：Map | key 数：0

读类型：nested, int32

## RoomMatchCreateRoomSimpleTask

`Gallop.RoomMatchCreateRoomSimpleTask$Deserialize @0x586724c` | 模式：? | key 数：2

## RoomMatchCreateRoomTask

`Gallop.RoomMatchCreateRoomTask$Deserialize @0x5867d38` | 模式：? | key 数：0

## RoomMatchDeleteRaceResultRequest

`Gallop.MsgPack.Formatters.RoomMatchDeleteRaceResultRequestFormatter$Deserialize @0x586b3fc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | saved_room_id |
| 1 | register_id |

读类型：int32, nested, int64, uint64

## RoomMatchDeleteRaceResultResponse

`Gallop.MsgPack.Formatters.RoomMatchDeleteRaceResultResponseFormatter$Deserialize @0x586c6cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchDeleteRaceResultResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchDeleteRaceResultResponse_CommonResponseFormatter$Deserialize @0x586ccbc` | 模式：Map | key 数：0

## RoomMatchDeleteRaceResultTask

`Gallop.RoomMatchDeleteRaceResultTask$Deserialize @0x586d7e4` | 模式：? | key 数：0

## RoomMatchDestroyRoomRequest

`Gallop.MsgPack.Formatters.RoomMatchDestroyRoomRequestFormatter$Deserialize @0x586f2d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |

读类型：int32, nested, int64

## RoomMatchDestroyRoomResponse

`Gallop.MsgPack.Formatters.RoomMatchDestroyRoomResponseFormatter$Deserialize @0x5870560` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchDestroyRoomResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchDestroyRoomResponse_CommonResponseFormatter$Deserialize @0x5870b50` | 模式：Map | key 数：0

## RoomMatchDestroyRoomTask

`Gallop.RoomMatchDestroyRoomTask$Deserialize @0x5871678` | 模式：? | key 数：0

## RoomMatchEditRoomRequest

`Gallop.MsgPack.Formatters.RoomMatchEditRoomRequestFormatter$Deserialize @0x58733f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |
| 1 | room_name |
| 2 | message |

读类型：int32, nested, int64

## RoomMatchEditRoomResponse

`Gallop.MsgPack.Formatters.RoomMatchEditRoomResponseFormatter$Deserialize @0x5874818` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchEditRoomResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchEditRoomResponse_CommonResponseFormatter$Deserialize @0x5874fb4` | 模式：Map | key 数：0

读类型：nested

## RoomMatchEditRoomTask

`Gallop.RoomMatchEditRoomTask$Deserialize @0x5875bcc` | 模式：? | key 数：0

## RoomMatchEnterWaitingRoomRequest

`Gallop.MsgPack.Formatters.RoomMatchEnterWaitingRoomRequestFormatter$Deserialize @0x587761c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |

读类型：int32, nested, int64

## DataLinkCreateFacebookNonceResponse_CommonResponse

`Gallop.MsgPack.Formatters.DataLinkCreateFacebookNonceResponse_CommonResponseFormatter$Deserialize @0x5878738` | 模式：Map | key 数：0

读类型：nested

## DataLinkCreateFacebookNonceTask

`Gallop.DataLinkCreateFacebookNonceTask$Deserialize @0x58793f8` | 模式：? | key 数：0

## DataLinkGetByTransitionCodeRequest

`Gallop.MsgPack.Formatters.DataLinkGetByTransitionCodeRequestFormatter$Deserialize @0x587b09c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | password |
| 1 | input_viewer_id |

## DataLinkGetByTransitionCodeResponse

`Gallop.MsgPack.Formatters.DataLinkGetByTransitionCodeResponseFormatter$Deserialize @0x587c478` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DataLinkGetByTransitionCodeResponse_CommonResponse

`Gallop.MsgPack.Formatters.DataLinkGetByTransitionCodeResponse_CommonResponseFormatter$Deserialize @0x587ce18` | 模式：Map | key 数：0

读类型：int64, nested

## DataLinkGetByTransitionCodeTask

`Gallop.DataLinkGetByTransitionCodeTask$Deserialize @0x587db30` | 模式：? | key 数：0

## DataLinkGetByiCloudDataRequest

`Gallop.MsgPack.Formatters.DataLinkGetByiCloudDataRequestFormatter$Deserialize @0x587f69c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | icloud_data |

读类型：nested, int64, int32

## DataLinkGetByiCloudDataResponse

`Gallop.MsgPack.Formatters.DataLinkGetByiCloudDataResponseFormatter$Deserialize @0x58809c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DataLinkGetByiCloudDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.DataLinkGetByiCloudDataResponse_CommonResponseFormatter$Deserialize @0x58812d8` | 模式：Map | key 数：0

读类型：bool, int32, int64, nested

## DataLinkGetByiCloudDataTask

`Gallop.DataLinkGetByiCloudDataTask$Deserialize @0x5881fdc` | 模式：? | key 数：0

## DataLinkGetGameDataBySocialAccountRequest

`Gallop.MsgPack.Formatters.DataLinkGetGameDataBySocialAccountRequestFormatter$Deserialize @0x5883e8c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | openid |
| 1 | openid_type |
| 2 | authentication_token |
| 3 | not_return_error |

读类型：nested, int64, int32

## DataLinkGetGameDataBySocialAccountResponse

`Gallop.MsgPack.Formatters.DataLinkGetGameDataBySocialAccountResponseFormatter$Deserialize @0x5885378` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DataLinkGetGameDataBySocialAccountResponse_CommonResponse

`Gallop.MsgPack.Formatters.DataLinkGetGameDataBySocialAccountResponse_CommonResponseFormatter$Deserialize @0x5885dd0` | 模式：Map | key 数：0

读类型：int64, int32, nested

## DataLinkGetGameDataBySocialAccountTask

`Gallop.DataLinkGetGameDataBySocialAccountTask$Deserialize @0x5886b38` | 模式：? | key 数：0

## DataLinkPublishTransitionCodeRequest

`Gallop.MsgPack.Formatters.DataLinkPublishTransitionCodeRequestFormatter$Deserialize @0x58886a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | password |

读类型：nested, int64, int32

## DataLinkPublishTransitionCodeResponse

`Gallop.MsgPack.Formatters.DataLinkPublishTransitionCodeResponseFormatter$Deserialize @0x58899d0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DataLinkPublishTransitionCodeResponse_CommonResponse

`Gallop.MsgPack.Formatters.DataLinkPublishTransitionCodeResponse_CommonResponseFormatter$Deserialize @0x5889fc0` | 模式：Map | key 数：0

## DataLinkPublishTransitionCodeTask

`Gallop.DataLinkPublishTransitionCodeTask$Deserialize @0x588aae8` | 模式：? | key 数：0

## DebugAddAllItemsRequest

`Gallop.MsgPack.Formatters.DebugAddAllItemsRequestFormatter$Deserialize @0x588df4c` | 模式：? | key 数：0

## DebugAddAllItemsResponse

`Gallop.MsgPack.Formatters.DebugAddAllItemsResponseFormatter$Deserialize @0x588f18c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugAddAllItemsResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugAddAllItemsResponse_CommonResponseFormatter$Deserialize @0x588f77c` | 模式：Map | key 数：0

## DebugAddAllItemsTask

`Gallop.DebugAddAllItemsTask$Deserialize @0x58902a4` | 模式：? | key 数：0

## DebugAddAllMusicRequest

`Gallop.MsgPack.Formatters.DebugAddAllMusicRequestFormatter$Deserialize @0x5891c34` | 模式：Map | key 数：0

读类型：int64, nested, int32

## HeroesStage1CheckOpponentTeamsResponse

`Gallop.MsgPack.Formatters.HeroesStage1CheckOpponentTeamsResponseFormatter$Deserialize @0x5893e74` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesStage1CheckOpponentTeamsResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1CheckOpponentTeamsResponse_CommonResponseFormatter$Deserialize @0x5894464` | 模式：Map | key 数：0

## HeroesStage1CheckOpponentTeamsTask

`Gallop.HeroesStage1CheckOpponentTeamsTask$Deserialize @0x5895034` | 模式：? | key 数：0

## HeroesStage1CheckRoundRequest

`Gallop.MsgPack.Formatters.HeroesStage1CheckRoundRequestFormatter$Deserialize @0x5896b28` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | stage1_resume_round_num |

读类型：int32, nested, int64

## HeroesStage1CheckRoundResponse

`Gallop.MsgPack.Formatters.HeroesStage1CheckRoundResponseFormatter$Deserialize @0x5897db0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesStage1CheckRoundResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1CheckRoundResponse_CommonResponseFormatter$Deserialize @0x58983a0` | 模式：Map | key 数：0

## HeroesStage1CheckRoundTask

`Gallop.HeroesStage1CheckRoundTask$Deserialize @0x5898ec8` | 模式：? | key 数：0

## HeroesStage1EditTeamNameRequest

`Gallop.MsgPack.Formatters.HeroesStage1EditTeamNameRequestFormatter$Deserialize @0x589aa34` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | name |

读类型：nested, int64, int32

## HeroesStage1EditTeamNameResponse

`Gallop.MsgPack.Formatters.HeroesStage1EditTeamNameResponseFormatter$Deserialize @0x589bd60` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## HeroesStage1EditTeamNameResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1EditTeamNameResponse_CommonResponseFormatter$Deserialize @0x589c4fc` | 模式：? | key 数：1

## HeroesStage1EditTeamNameTask

`Gallop.HeroesStage1EditTeamNameTask$Deserialize @0x589d114` | 模式：? | key 数：1

## HeroesStage1EditTeamRequest

`Gallop.MsgPack.Formatters.HeroesStage1EditTeamRequestFormatter$Deserialize @0x589ed68` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | entry_chara_array |
| 1 | auto_edit_flag |

## HeroesStage1EditTeamResponse

`Gallop.MsgPack.Formatters.HeroesStage1EditTeamResponseFormatter$Deserialize @0x58a00f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesStage1EditTeamResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1EditTeamResponse_CommonResponseFormatter$Deserialize @0x58a09f8` | 模式：Map | key 数：0

读类型：nested

## HeroesStage1EditTeamTask

`Gallop.HeroesStage1EditTeamTask$Deserialize @0x58a16dc` | 模式：? | key 数：0

## HeroesStage1FinishSetRequest

`Gallop.MsgPack.Formatters.HeroesStage1FinishSetRequestFormatter$Deserialize @0x58a3110` | 模式：Map | key 数：0

读类型：int64, nested, int32

## HeroesStage1FinishSetResponse

`Gallop.MsgPack.Formatters.HeroesStage1FinishSetResponseFormatter$Deserialize @0x58a4350` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesStage1FinishSetResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1FinishSetResponse_CommonResponseFormatter$Deserialize @0x58a4aec` | 模式：Map | key 数：0

读类型：nested

## HeroesStage1FinishSetTask

`Gallop.HeroesStage1FinishSetTask$Deserialize @0x58a5704` | 模式：? | key 数：0

## HeroesStage1GetOpponentTeamsRequest

`Gallop.MsgPack.Formatters.HeroesStage1GetOpponentTeamsRequestFormatter$Deserialize @0x58a7138` | 模式：Map | key 数：0

读类型：int64, nested, int32

## HeroesStage1GetOpponentTeamsResponse

`Gallop.MsgPack.Formatters.HeroesStage1GetOpponentTeamsResponseFormatter$Deserialize @0x58a8378` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## HeroesStage1GetOpponentTeamsResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1GetOpponentTeamsResponse_CommonResponseFormatter$Deserialize @0x58a8b14` | 模式：Map | key 数：0

读类型：nested

## HeroesStage1GetOpponentTeamsTask

`Gallop.HeroesStage1GetOpponentTeamsTask$Deserialize @0x58a972c` | 模式：? | key 数：0

## HeroesStage1GrandResultRequest

`Gallop.MsgPack.Formatters.HeroesStage1GrandResultRequestFormatter$Deserialize @0x58ab160` | 模式：? | key 数：0

## HeroesStage1GrandResultResponse

`Gallop.MsgPack.Formatters.HeroesStage1GrandResultResponseFormatter$Deserialize @0x58ac3a0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## HeroesStage1GrandResultResponse_CommonResponse

`Gallop.MsgPack.Formatters.HeroesStage1GrandResultResponse_CommonResponseFormatter$Deserialize @0x58acca0` | 模式：? | key 数：2

## HeroesStage1GrandResultTask

`Gallop.HeroesStage1GrandResultTask$Deserialize @0x58ad984` | 模式：? | key 数：0

## SingleModeVenusFinishResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFinishResponseFormatter$Deserialize @0x58af264` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusFinishResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFinishResponse_CommonResponseFormatter$Deserialize @0x58afa00` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusFinishTask

`Gallop.SingleModeVenusFinishTask$Deserialize @0x58b06c0` | 模式：? | key 数：0

## SingleModeVenusGainSkillsRequest

`Gallop.MsgPack.Formatters.SingleModeVenusGainSkillsRequestFormatter$Deserialize @0x58b2314` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gain_skill_info_array |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeVenusGainSkillsResponse

`Gallop.MsgPack.Formatters.SingleModeVenusGainSkillsResponseFormatter$Deserialize @0x58b36a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusGainSkillsResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusGainSkillsResponse_CommonResponseFormatter$Deserialize @0x58b4104` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusGainSkillsTask

`Gallop.SingleModeVenusGainSkillsTask$Deserialize @0x58b4ec0` | 模式：? | key 数：0

## SingleModeVenusGetChoiceRewardRequest

`Gallop.MsgPack.Formatters.SingleModeVenusGetChoiceRewardRequestFormatter$Deserialize @0x58b69b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |

读类型：int32, nested, int64

## SingleModeVenusGetChoiceRewardResponse

`Gallop.MsgPack.Formatters.SingleModeVenusGetChoiceRewardResponseFormatter$Deserialize @0x58b7c3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusGetChoiceRewardResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusGetChoiceRewardResponse_CommonResponseFormatter$Deserialize @0x58b83d8` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusGetChoiceRewardTask

`Gallop.SingleModeVenusGetChoiceRewardTask$Deserialize @0x58b8ff0` | 模式：? | key 数：0

## SingleModeVenusLoadRequest

`Gallop.MsgPack.Formatters.SingleModeVenusLoadRequestFormatter$Deserialize @0x58baa24` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeVenusLoadResponse

`Gallop.MsgPack.Formatters.SingleModeVenusLoadResponseFormatter$Deserialize @0x58bbc64` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeVenusLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusLoadResponse_CommonResponseFormatter$Deserialize @0x58bc564` | 模式：? | key 数：2

## SingleModeVenusLoadTask

`Gallop.SingleModeVenusLoadTask$Deserialize @0x58bd248` | 模式：? | key 数：0

## SingleModeVenusMultiRaceReserveRequest

`Gallop.MsgPack.Formatters.SingleModeVenusMultiRaceReserveRequestFormatter$Deserialize @0x58beddc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | single_mode_multi_race_reserve_request_common |

读类型：nested, int64, int32

## SingleModeVenusMultiRaceReserveResponse

`Gallop.MsgPack.Formatters.SingleModeVenusMultiRaceReserveResponseFormatter$Deserialize @0x58c0120` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusMultiRaceReserveResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusMultiRaceReserveResponse_CommonResponseFormatter$Deserialize @0x58c0a20` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusMultiRaceReserveTask

`Gallop.SingleModeVenusMultiRaceReserveTask$Deserialize @0x58c1704` | 模式：? | key 数：0

## SingleModeVenusRaceAnalyzeRequest

`Gallop.MsgPack.Formatters.SingleModeVenusRaceAnalyzeRequestFormatter$Deserialize @0x58c32b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusRaceAnalyzeResponse

`Gallop.MsgPack.Formatters.SingleModeVenusRaceAnalyzeResponseFormatter$Deserialize @0x58c4570` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusRaceAnalyzeResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusRaceAnalyzeResponse_CommonResponseFormatter$Deserialize @0x58c4d0c` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusRaceAnalyzeTask

`Gallop.SingleModeVenusRaceAnalyzeTask$Deserialize @0x58c5924` | 模式：? | key 数：0

## SingleModeVenusRaceEndRequest

`Gallop.MsgPack.Formatters.SingleModeVenusRaceEndRequestFormatter$Deserialize @0x58c7374` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusRaceEndResponse

`Gallop.MsgPack.Formatters.SingleModeVenusRaceEndResponseFormatter$Deserialize @0x58c85fc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusRaceEndResponse_CommonResponseFormatter$Deserialize @0x58c9ca4` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportContinueResponse

`Gallop.MsgPack.Formatters.SingleModeSportContinueResponseFormatter$Deserialize @0x58cbd74` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeSportContinueResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportContinueResponse_CommonResponseFormatter$Deserialize @0x58ccbe4` | 模式：? | key 数：2

## SingleModeSportContinueTask

`Gallop.SingleModeSportContinueTask$Deserialize @0x58cdcb0` | 模式：? | key 数：6

## SingleModeSportDataSet

`Gallop.MsgPack.Formatters.SingleModeSportDataSetFormatter$Deserialize @0x58cea50` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | training_array |
| 1 | command_info_array |
| 2 | item_id_array |
| 3 | effected_item_id_array |
| 4 | competition_result_array |
| 5 | effected_stance_array |
| 6 | compe_effect_id_array |

## SingleModeSportEffectedStance

`Gallop.MsgPack.Formatters.SingleModeSportEffectedStanceFormatter$Deserialize @0x58cf5b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | stance_id |
| 1 | remain_count |

读类型：int32

## SingleModeSportExecCommandRequest

`Gallop.MsgPack.Formatters.SingleModeSportExecCommandRequestFormatter$Deserialize @0x58d1560` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | command_group_id |
| 3 | select_id |
| 4 | current_turn |
| 5 | current_vital |

读类型：int32, nested, int64

## SingleModeSportExecCommandResponse

`Gallop.MsgPack.Formatters.SingleModeSportExecCommandResponseFormatter$Deserialize @0x58d292c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportExecCommandResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportExecCommandResponse_CommonResponseFormatter$Deserialize @0x58d3a54` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportExecCommandTask

`Gallop.SingleModeSportExecCommandTask$Deserialize @0x58d4be8` | 模式：? | key 数：0

## SingleModeSportFactorLotteryRequest

`Gallop.MsgPack.Formatters.SingleModeSportFactorLotteryRequestFormatter$Deserialize @0x58d6a90` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |
| 1 | tp_info |
| 2 | use_tp |
| 3 | request_lottery_type |
| 4 | use_coin |

读类型：int32, nested

## SingleModeSportFactorLotteryResponse

`Gallop.MsgPack.Formatters.SingleModeSportFactorLotteryResponseFormatter$Deserialize @0x58d7eb0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportFactorLotteryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportFactorLotteryResponse_CommonResponseFormatter$Deserialize @0x58d864c` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportFactorLotteryTask

`Gallop.SingleModeSportFactorLotteryTask$Deserialize @0x58d9264` | 模式：? | key 数：0

## SingleModeSportFactorReloadRequest

`Gallop.MsgPack.Formatters.SingleModeSportFactorReloadRequestFormatter$Deserialize @0x58dad58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |

读类型：int32, nested

## SingleModeSportFactorReloadResponse

`Gallop.MsgPack.Formatters.SingleModeSportFactorReloadResponseFormatter$Deserialize @0x58dbfe0` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeSportFactorReloadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportFactorReloadResponse_CommonResponseFormatter$Deserialize @0x58dc77c` | 模式：? | key 数：0

## SingleModeSportFactorReloadTask

`Gallop.SingleModeSportFactorReloadTask$Deserialize @0x58dd394` | 模式：? | key 数：2

## SingleModeSportFactorRelotteryEndRequest

`Gallop.MsgPack.Formatters.SingleModeSportFactorRelotteryEndRequestFormatter$Deserialize @0x58dedc8` | 模式：? | key 数：0

## SingleModeSportFactorRelotteryEndResponse

`Gallop.MsgPack.Formatters.SingleModeSportFactorRelotteryEndResponseFormatter$Deserialize @0x58e0008` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportFactorRelotteryEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportFactorRelotteryEndResponse_CommonResponseFormatter$Deserialize @0x58e05f8` | 模式：Map | key 数：0

## SingleModeSportFactorRelotteryEndTask

`Gallop.SingleModeSportFactorRelotteryEndTask$Deserialize @0x58e1120` | 模式：? | key 数：0

## SingleModeSportFactorSelectRequest

`Gallop.MsgPack.Formatters.SingleModeSportFactorSelectRequestFormatter$Deserialize @0x58e2ee8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |
| 1 | skill_id_array |
| 2 | gain_skill_upgrade_info_array |

读类型：int32, nested, int64

## SingleModeSportFactorSelectResponse

`Gallop.MsgPack.Formatters.SingleModeSportFactorSelectResponseFormatter$Deserialize @0x58e4340` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportFactorSelectResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportFactorSelectResponse_CommonResponseFormatter$Deserialize @0x58e4adc` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportFactorSelectTask

`Gallop.SingleModeSportFactorSelectTask$Deserialize @0x58e56f4` | 模式：? | key 数：0

## SingleModeSportFinishClawCraneRequest

`Gallop.MsgPack.Formatters.SingleModeSportFinishClawCraneRequestFormatter$Deserialize @0x58e72a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | plushies |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeFreeRaceAnalyzeResponse

`Gallop.MsgPack.Formatters.SingleModeFreeRaceAnalyzeResponseFormatter$Deserialize @0x58e8634` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeRaceAnalyzeResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeRaceAnalyzeResponse_CommonResponseFormatter$Deserialize @0x58e8dd0` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeRaceAnalyzeTask

`Gallop.SingleModeFreeRaceAnalyzeTask$Deserialize @0x58e9a90` | 模式：? | key 数：0

## SingleModeFreeRaceEndRequest

`Gallop.MsgPack.Formatters.SingleModeFreeRaceEndRequestFormatter$Deserialize @0x58eb584` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeFreeRaceEndResponse

`Gallop.MsgPack.Formatters.SingleModeFreeRaceEndResponseFormatter$Deserialize @0x58ec80c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeRaceEndResponse_CommonResponseFormatter$Deserialize @0x58edeb4` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeRaceEndTask

`Gallop.SingleModeFreeRaceEndTask$Deserialize @0x58ef360` | 模式：? | key 数：0

## SingleModeFreeRaceEntryRequest

`Gallop.MsgPack.Formatters.SingleModeFreeRaceEntryRequestFormatter$Deserialize @0x58f0f14` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeFreeRaceEntryResponse

`Gallop.MsgPack.Formatters.SingleModeFreeRaceEntryResponseFormatter$Deserialize @0x58f21cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeRaceEntryResponse_CommonResponseFormatter$Deserialize @0x58f2ee4` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeRaceEntryTask

`Gallop.SingleModeFreeRaceEntryTask$Deserialize @0x58f3e38` | 模式：? | key 数：0

## SingleModeFreeRaceOutRequest

`Gallop.MsgPack.Formatters.SingleModeFreeRaceOutRequestFormatter$Deserialize @0x58f592c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeFreeRaceOutResponse

`Gallop.MsgPack.Formatters.SingleModeFreeRaceOutResponseFormatter$Deserialize @0x58f6bb4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeRaceOutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeRaceOutResponse_CommonResponseFormatter$Deserialize @0x58f776c` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeRaceOutTask

`Gallop.SingleModeFreeRaceOutTask$Deserialize @0x58f85e8` | 模式：? | key 数：0

## SingleModeFreeRaceStartRequest

`Gallop.MsgPack.Formatters.SingleModeFreeRaceStartRequestFormatter$Deserialize @0x58fa19c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_short |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeFreeRaceStartResponse

`Gallop.MsgPack.Formatters.SingleModeFreeRaceStartResponseFormatter$Deserialize @0x58fb454` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeRaceStartResponse_CommonResponseFormatter$Deserialize @0x58fbd54` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeRaceStartTask

`Gallop.SingleModeFreeRaceStartTask$Deserialize @0x58fca38` | 模式：? | key 数：0

## SingleModeFreeStartRequest

`Gallop.MsgPack.Formatters.SingleModeFreeStartRequestFormatter$Deserialize @0x58fe980` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | start_chara |
| 1 | tp_info |
| 2 | current_money |
| 3 | use_tp |
| 4 | current_succession_rank_point |

读类型：nested, int32

## SingleModeFreeStartResponse

`Gallop.MsgPack.Formatters.SingleModeFreeStartResponseFormatter$Deserialize @0x58ffe10` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeStartResponse_CommonResponseFormatter$Deserialize @0x5900710` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeStartTask

`Gallop.SingleModeFreeStartTask$Deserialize @0x59013f4` | 模式：? | key 数：0

## SingleModeFreeTwinkleRaceNpcInfo

`Gallop.MsgPack.Formatters.SingleModeFreeTwinkleRaceNpcInfoFormatter$Deserialize @0x5902890` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | npc_id |
| 1 | chara_id |
| 2 | dress_id |
| 3 | talent_level |
| 4 | win_points |
| 5 | speed |
| 6 | stamina |
| 7 | power |
| 8 | guts |
| 9 | wiz |
| 10 | proper_distance_short |
| 11 | proper_distance_mile |
| 12 | proper_distance_middle |
| 13 | proper_distance_long |
| 14 | proper_running_style_nige |
| 15 | proper_running_style_senko |
| 16 | proper_running_style_sashi |
| 17 | proper_running_style_oikomi |
| 18 | proper_ground_turf |
| 19 | proper_ground_dirt |
| 20 | skill_array |

读类型：int32, nested

## SingleModeLiveLiveStartResponse

`Gallop.MsgPack.Formatters.SingleModeLiveLiveStartResponseFormatter$Deserialize @0x59035e4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveLiveStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveLiveStartResponse_CommonResponseFormatter$Deserialize @0x590419c` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveLiveStartTask

`Gallop.SingleModeLiveLiveStartTask$Deserialize @0x59050c0` | 模式：? | key 数：0

## SingleModeLiveLoadRequest

`Gallop.MsgPack.Formatters.SingleModeLiveLoadRequestFormatter$Deserialize @0x5906af4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeLiveLoadResponse

`Gallop.MsgPack.Formatters.SingleModeLiveLoadResponseFormatter$Deserialize @0x5907d34` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveLoadResponse_CommonResponseFormatter$Deserialize @0x5908634` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveLoadTask

`Gallop.SingleModeLiveLoadTask$Deserialize @0x5909318` | 模式：? | key 数：0

## SingleModeLiveLotterySquareRequest

`Gallop.MsgPack.Formatters.SingleModeLiveLotterySquareRequestFormatter$Deserialize @0x590aecc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | square_id |
| 1 | current_turn |

## SingleModeLiveLotterySquareResponse

`Gallop.MsgPack.Formatters.SingleModeLiveLotterySquareResponseFormatter$Deserialize @0x590c184` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeLiveLotterySquareResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveLotterySquareResponse_CommonResponseFormatter$Deserialize @0x590c920` | 模式：? | key 数：0

## SingleModeLiveLotterySquareTask

`Gallop.SingleModeLiveLotterySquareTask$Deserialize @0x590d538` | 模式：? | key 数：0

## SingleModeLiveMasterSquareRequest

`Gallop.MsgPack.Formatters.SingleModeLiveMasterSquareRequestFormatter$Deserialize @0x590f160` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | square_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeLiveMasterSquareResponse

`Gallop.MsgPack.Formatters.SingleModeLiveMasterSquareResponseFormatter$Deserialize @0x5910418` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveMasterSquareResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveMasterSquareResponse_CommonResponseFormatter$Deserialize @0x5911130` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveMasterSquareTask

`Gallop.SingleModeLiveMasterSquareTask$Deserialize @0x5912084` | 模式：? | key 数：0

## SingleModeLiveMultiRaceReserveRequest

`Gallop.MsgPack.Formatters.SingleModeLiveMultiRaceReserveRequestFormatter$Deserialize @0x5913c18` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | single_mode_multi_race_reserve_request_common |

读类型：nested, int64, int32

## SingleModeLiveMultiRaceReserveResponse

`Gallop.MsgPack.Formatters.SingleModeLiveMultiRaceReserveResponseFormatter$Deserialize @0x5914f5c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveMultiRaceReserveResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveMultiRaceReserveResponse_CommonResponseFormatter$Deserialize @0x59156f8` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveMultiRaceReserveTask

`Gallop.SingleModeLiveMultiRaceReserveTask$Deserialize @0x5916310` | 模式：? | key 数：2

## SingleModeLiveNextSquareInfo

`Gallop.MsgPack.Formatters.SingleModeLiveNextSquareInfoFormatter$Deserialize @0x59168c0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | square_id |
| 1 | square_num |

读类型：int32

## SingleModeLivePerformanceIncDecInfo

`Gallop.MsgPack.Formatters.SingleModeLivePerformanceIncDecInfoFormatter$Deserialize @0x5916f50` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | performance_type |
| 1 | value |

读类型：int32

## SingleModeLivePerformanceInfo

`Gallop.MsgPack.Formatters.SingleModeLivePerformanceInfoFormatter$Deserialize @0x5917bc8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | dance |
| 1 | max_dance |
| 2 | passion |
| 3 | max_passion |
| 4 | vocal |
| 5 | max_vocal |
| 6 | visual |
| 7 | max_visual |
| 8 | mental |
| 9 | max_mental |

读类型：int32

## SingleModeLiveRaceAnalyzeRequest

`Gallop.MsgPack.Formatters.SingleModeLiveRaceAnalyzeRequestFormatter$Deserialize @0x5919a74` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeLiveRaceAnalyzeResponse

`Gallop.MsgPack.Formatters.SingleModeLiveRaceAnalyzeResponseFormatter$Deserialize @0x591ad2c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeLiveRaceAnalyzeResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveRaceAnalyzeResponse_CommonResponseFormatter$Deserialize @0x591b4c8` | 模式：? | key 数：2

## SingleModeLiveRaceAnalyzeTask

`Gallop.SingleModeLiveRaceAnalyzeTask$Deserialize @0x591c0e0` | 模式：? | key 数：2

## SingleModeLiveRaceEndRequest

`Gallop.MsgPack.Formatters.SingleModeLiveRaceEndRequestFormatter$Deserialize @0x591db30` | 模式：? | key 数：5

| key | 字段名 |
|---|---|
| 0 | current_turn |

## SingleModeArcFactorLotteryRequest

`Gallop.MsgPack.Formatters.SingleModeArcFactorLotteryRequestFormatter$Deserialize @0x5921550` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |
| 1 | tp_info |
| 2 | use_tp |
| 3 | request_lottery_type |
| 4 | use_coin |

读类型：int32, nested

## SingleModeArcFactorLotteryResponse

`Gallop.MsgPack.Formatters.SingleModeArcFactorLotteryResponseFormatter$Deserialize @0x5922970` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcFactorLotteryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcFactorLotteryResponse_CommonResponseFormatter$Deserialize @0x592310c` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcFactorLotteryTask

`Gallop.SingleModeArcFactorLotteryTask$Deserialize @0x5923d24` | 模式：? | key 数：0

## SingleModeArcFactorReloadRequest

`Gallop.MsgPack.Formatters.SingleModeArcFactorReloadRequestFormatter$Deserialize @0x5925818` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |

读类型：int32, nested, int64

## SingleModeArcFactorReloadResponse

`Gallop.MsgPack.Formatters.SingleModeArcFactorReloadResponseFormatter$Deserialize @0x5926aa0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcFactorReloadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcFactorReloadResponse_CommonResponseFormatter$Deserialize @0x592723c` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcFactorReloadTask

`Gallop.SingleModeArcFactorReloadTask$Deserialize @0x5927e54` | 模式：? | key 数：0

## SingleModeArcFactorRelotteryEndRequest

`Gallop.MsgPack.Formatters.SingleModeArcFactorRelotteryEndRequestFormatter$Deserialize @0x5929888` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeArcFactorRelotteryEndResponse

`Gallop.MsgPack.Formatters.SingleModeArcFactorRelotteryEndResponseFormatter$Deserialize @0x592aac8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcFactorRelotteryEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcFactorRelotteryEndResponse_CommonResponseFormatter$Deserialize @0x592b0b8` | 模式：? | key 数：0

## SingleModeArcFactorRelotteryEndTask

`Gallop.SingleModeArcFactorRelotteryEndTask$Deserialize @0x592bbe0` | 模式：? | key 数：2

## SingleModeArcFactorSelectRequest

`Gallop.MsgPack.Formatters.SingleModeArcFactorSelectRequestFormatter$Deserialize @0x592d9a8` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | current_turn |
| 1 | skill_id_array |
| 2 | gain_skill_upgrade_info_array |

## SingleModeArcFactorSelectResponse

`Gallop.MsgPack.Formatters.SingleModeArcFactorSelectResponseFormatter$Deserialize @0x592ee00` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeArcFactorSelectResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcFactorSelectResponse_CommonResponseFormatter$Deserialize @0x592f59c` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcFactorSelectTask

`Gallop.SingleModeArcFactorSelectTask$Deserialize @0x59301b4` | 模式：? | key 数：0

## SingleModeArcFinishClawCraneRequest

`Gallop.MsgPack.Formatters.SingleModeArcFinishClawCraneRequestFormatter$Deserialize @0x5931e08` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | plushies |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeArcFinishClawCraneResponse

`Gallop.MsgPack.Formatters.SingleModeArcFinishClawCraneResponseFormatter$Deserialize @0x5933198` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcFinishClawCraneResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcFinishClawCraneResponse_CommonResponseFormatter$Deserialize @0x5933d70` | 模式：Map | key 数：0

读类型：nested, int32, bool

## SingleModeArcFinishClawCraneTask

`Gallop.SingleModeArcFinishClawCraneTask$Deserialize @0x5934c08` | 模式：? | key 数：0

## SingleModeArcFinishRequest

`Gallop.MsgPack.Formatters.SingleModeArcFinishRequestFormatter$Deserialize @0x5936890` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_force_delete |
| 1 | current_turn |
| 2 | factor_lottery_id |

读类型：int32, nested, int64

## SingleModeArcFinishResponse

`Gallop.MsgPack.Formatters.SingleModeArcFinishResponseFormatter$Deserialize @0x5937c1c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcFinishResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcFinishResponse_CommonResponseFormatter$Deserialize @0x59383b8` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcFinishTask

`Gallop.SingleModeArcFinishTask$Deserialize @0x5938fd0` | 模式：? | key 数：0

## SingleModeArcGainSkillsRequest

`Gallop.MsgPack.Formatters.SingleModeArcGainSkillsRequestFormatter$Deserialize @0x593ab80` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gain_skill_info_array |
| 1 | current_turn |

读类型：nested

## SingleModeLiveCheckEventResponse

`Gallop.MsgPack.Formatters.SingleModeLiveCheckEventResponseFormatter$Deserialize @0x593cf10` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeLiveCheckEventResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveCheckEventResponse_CommonResponseFormatter$Deserialize @0x593e318` | 模式：? | key 数：0

## SingleModeLiveCheckEventTask

`Gallop.SingleModeLiveCheckEventTask$Deserialize @0x593f6a4` | 模式：? | key 数：2

## SingleModeLiveCommandInfo

`Gallop.MsgPack.Formatters.SingleModeLiveCommandInfoFormatter$Deserialize @0x593ff2c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | performance_inc_dec_info_array |
| 3 | params_inc_dec_info_array |

读类型：int32, nested

## SingleModeLiveContinueRequest

`Gallop.MsgPack.Formatters.SingleModeLiveContinueRequestFormatter$Deserialize @0x5941d6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | continue_type |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeLiveContinueResponse

`Gallop.MsgPack.Formatters.SingleModeLiveContinueResponseFormatter$Deserialize @0x5943024` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveContinueResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveContinueResponse_CommonResponseFormatter$Deserialize @0x5943e94` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveContinueTask

`Gallop.SingleModeLiveContinueTask$Deserialize @0x5944eb8` | 模式：? | key 数：2

## SingleModeLiveDataSet

`Gallop.MsgPack.Formatters.SingleModeLiveDataSetFormatter$Deserialize @0x5946298` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | live_info |
| 1 | live_performance_info |
| 2 | command_info_array |
| 3 | evaluation_info_array |
| 4 | next_square_info_array |
| 5 | master_live_id_array |
| 6 | next_live_id_array |
| 7 | effected_live_id_array |
| 8 | not_up_parameter_info |
| 9 | live_result_array |
| 10 | reserve_square_id |
| 11 | training_bonus_array |

读类型：nested

## SingleModeLiveExecCommandRequest

`Gallop.MsgPack.Formatters.SingleModeLiveExecCommandRequestFormatter$Deserialize @0x5948a78` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | command_group_id |
| 3 | select_id |
| 4 | current_turn |
| 5 | current_vital |

读类型：int32, nested, int64

## SingleModeLiveExecCommandResponse

`Gallop.MsgPack.Formatters.SingleModeLiveExecCommandResponseFormatter$Deserialize @0x5949e44` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveExecCommandResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveExecCommandResponse_CommonResponseFormatter$Deserialize @0x594af6c` | 模式：? | key 数：0

## SingleModeLiveExecCommandTask

`Gallop.SingleModeLiveExecCommandTask$Deserialize @0x594c100` | 模式：? | key 数：2

## SingleModeLiveFactorLotteryRequest

`Gallop.MsgPack.Formatters.SingleModeLiveFactorLotteryRequestFormatter$Deserialize @0x594dfa8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |
| 1 | tp_info |
| 2 | use_tp |
| 3 | request_lottery_type |
| 4 | use_coin |

## SingleModeLiveFactorLotteryResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFactorLotteryResponseFormatter$Deserialize @0x594f3c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveFactorLotteryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFactorLotteryResponse_CommonResponseFormatter$Deserialize @0x594fb64` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveFactorLotteryTask

`Gallop.SingleModeLiveFactorLotteryTask$Deserialize @0x595077c` | 模式：? | key 数：0

## SingleModeLiveFactorReloadRequest

`Gallop.MsgPack.Formatters.SingleModeLiveFactorReloadRequestFormatter$Deserialize @0x5952270` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |

读类型：int32, nested, int64

## SingleModeLiveFactorReloadResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFactorReloadResponseFormatter$Deserialize @0x59534f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveFactorReloadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFactorReloadResponse_CommonResponseFormatter$Deserialize @0x5953c94` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveFactorReloadTask

`Gallop.SingleModeLiveFactorReloadTask$Deserialize @0x59548ac` | 模式：? | key 数：0

## SingleModeLiveFactorRelotteryEndRequest

`Gallop.MsgPack.Formatters.SingleModeLiveFactorRelotteryEndRequestFormatter$Deserialize @0x595623c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeTeamContinueTask

`Gallop.SingleModeTeamContinueTask$Deserialize @0x5958900` | 模式：? | key 数：2

## SingleModeTeamData

`Gallop.MsgPack.Formatters.SingleModeTeamDataFormatter$Deserialize @0x5959028` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | distance_type |
| 1 | member_id |
| 2 | chara_id |
| 3 | running_style |

读类型：int32

## SingleModeTeamDataSet

`Gallop.MsgPack.Formatters.SingleModeTeamDataSetFormatter$Deserialize @0x595a520` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_info |
| 1 | command_info_array |
| 2 | evaluation_info_array |
| 3 | scenario_progress |
| 4 | opponent_info_array |
| 5 | frame_order_info_array |
| 6 | race_result_array |
| 7 | final_win_type |
| 8 | event_effect_info |
| 9 | not_up_team_parameter_info |
| 10 | team_race_history_array |
| 11 | command_result |

读类型：nested, int32

## SingleModeTeamEventEffectInfo

`Gallop.MsgPack.Formatters.SingleModeTeamEventEffectInfoFormatter$Deserialize @0x595b678` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | is_summarize_team_member |
| 1 | gain_speed |
| 2 | gain_stamina |
| 3 | gain_power |
| 4 | gain_guts |
| 5 | gain_wiz |

## SingleModeTeamExecCommandRequest

`Gallop.MsgPack.Formatters.SingleModeTeamExecCommandRequestFormatter$Deserialize @0x595d78c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | command_group_id |
| 3 | select_id |
| 4 | current_turn |
| 5 | current_vital |

## SingleModeTeamExecCommandResponse

`Gallop.MsgPack.Formatters.SingleModeTeamExecCommandResponseFormatter$Deserialize @0x595eb58` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeTeamExecCommandResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamExecCommandResponse_CommonResponseFormatter$Deserialize @0x595fc80` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamExecCommandTask

`Gallop.SingleModeTeamExecCommandTask$Deserialize @0x5960e14` | 模式：? | key 数：0

## SingleModeTeamFactorLotteryRequest

`Gallop.MsgPack.Formatters.SingleModeTeamFactorLotteryRequestFormatter$Deserialize @0x5962cbc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |
| 1 | tp_info |
| 2 | use_tp |
| 3 | request_lottery_type |
| 4 | use_coin |

读类型：int32, nested

## SingleModeTeamFactorLotteryResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFactorLotteryResponseFormatter$Deserialize @0x59640dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamFactorLotteryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFactorLotteryResponse_CommonResponseFormatter$Deserialize @0x5964878` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamFactorLotteryTask

`Gallop.SingleModeTeamFactorLotteryTask$Deserialize @0x5965490` | 模式：? | key 数：0

## SingleModeTeamFactorReloadRequest

`Gallop.MsgPack.Formatters.SingleModeTeamFactorReloadRequestFormatter$Deserialize @0x5966f84` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |

读类型：int32, nested, int64

## SingleModeTeamFactorReloadResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFactorReloadResponseFormatter$Deserialize @0x596820c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamFactorReloadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFactorReloadResponse_CommonResponseFormatter$Deserialize @0x59689a8` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamFactorReloadTask

`Gallop.SingleModeTeamFactorReloadTask$Deserialize @0x59695c0` | 模式：? | key 数：0

## SingleModeTeamFactorRelotteryEndRequest

`Gallop.MsgPack.Formatters.SingleModeTeamFactorRelotteryEndRequestFormatter$Deserialize @0x596aff4` | 模式：? | key 数：0

## SingleModeTeamFactorRelotteryEndResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFactorRelotteryEndResponseFormatter$Deserialize @0x596c234` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamFactorRelotteryEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFactorRelotteryEndResponse_CommonResponseFormatter$Deserialize @0x596c824` | 模式：Map | key 数：0

## SingleModeTeamFactorRelotteryEndTask

`Gallop.SingleModeTeamFactorRelotteryEndTask$Deserialize @0x596d34c` | 模式：? | key 数：0

## SingleModeTeamFactorSelectRequest

`Gallop.MsgPack.Formatters.SingleModeTeamFactorSelectRequestFormatter$Deserialize @0x596f114` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |
| 1 | skill_id_array |
| 2 | gain_skill_upgrade_info_array |

读类型：int32, nested, int64

## SingleModeTeamFactorSelectResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFactorSelectResponseFormatter$Deserialize @0x597056c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamFactorSelectResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFactorSelectResponse_CommonResponseFormatter$Deserialize @0x5970d08` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamFactorSelectTask

`Gallop.SingleModeTeamFactorSelectTask$Deserialize @0x5971920` | 模式：? | key 数：0

## SingleModeArcGainSkillsResponse

`Gallop.MsgPack.Formatters.SingleModeArcGainSkillsResponseFormatter$Deserialize @0x5973030` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcGainSkillsResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcGainSkillsResponse_CommonResponseFormatter$Deserialize @0x5973a90` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcGainSkillsTask

`Gallop.SingleModeArcGainSkillsTask$Deserialize @0x59748f4` | 模式：? | key 数：0

## SingleModeArcGetChoiceRewardRequest

`Gallop.MsgPack.Formatters.SingleModeArcGetChoiceRewardRequestFormatter$Deserialize @0x59763e8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |

读类型：int32, nested, int64

## SingleModeArcGetChoiceRewardResponse

`Gallop.MsgPack.Formatters.SingleModeArcGetChoiceRewardResponseFormatter$Deserialize @0x5977670` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcGetChoiceRewardResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcGetChoiceRewardResponse_CommonResponseFormatter$Deserialize @0x5977e0c` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcGetChoiceRewardTask

`Gallop.SingleModeArcGetChoiceRewardTask$Deserialize @0x5978a24` | 模式：? | key 数：2

## SingleModeArcInfo

`Gallop.MsgPack.Formatters.SingleModeArcInfoFormatter$Deserialize @0x5979384` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | approval_rate |
| 1 | potential_array |
| 2 | global_exp |
| 3 | sp_tag_boost_type |
| 4 | ss_match_win_count |
| 5 | special_ss_match_win_count |

读类型：int32, nested

## SingleModeArcLoadRequest

`Gallop.MsgPack.Formatters.SingleModeArcLoadRequestFormatter$Deserialize @0x597b03c` | 模式：? | key 数：0

## SingleModeArcLoadResponse

`Gallop.MsgPack.Formatters.SingleModeArcLoadResponseFormatter$Deserialize @0x597c27c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcLoadResponse_CommonResponseFormatter$Deserialize @0x597cb7c` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcLoadTask

`Gallop.SingleModeArcLoadTask$Deserialize @0x597d860` | 模式：? | key 数：0

## SingleModeArcMultiRaceReserveRequest

`Gallop.MsgPack.Formatters.SingleModeArcMultiRaceReserveRequestFormatter$Deserialize @0x597f3f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | single_mode_multi_race_reserve_request_common |

读类型：nested, int64, int32

## SingleModeArcMultiRaceReserveResponse

`Gallop.MsgPack.Formatters.SingleModeArcMultiRaceReserveResponseFormatter$Deserialize @0x5980738` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcMultiRaceReserveResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcMultiRaceReserveResponse_CommonResponseFormatter$Deserialize @0x5980ed4` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcMultiRaceReserveTask

`Gallop.SingleModeArcMultiRaceReserveTask$Deserialize @0x5981aec` | 模式：? | key 数：0

## SingleModeArcPotentialLevelUpRequest

`Gallop.MsgPack.Formatters.SingleModeArcPotentialLevelUpRequestFormatter$Deserialize @0x5983740` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | potential_level_up_info_array |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeArcPotentialLevelUpResponse

`Gallop.MsgPack.Formatters.SingleModeArcPotentialLevelUpResponseFormatter$Deserialize @0x5984ad0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcPotentialLevelUpResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcPotentialLevelUpResponse_CommonResponseFormatter$Deserialize @0x5985688` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcPotentialLevelUpTask

`Gallop.SingleModeArcPotentialLevelUpTask$Deserialize @0x5986504` | 模式：? | key 数：2

## SingleModeArcPotentialProgress

`Gallop.MsgPack.Formatters.SingleModeArcPotentialProgressFormatter$Deserialize @0x5986b74` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | condition_id |
| 1 | total_count |
| 2 | current_count |

读类型：int32

## SingleModeArcRaceAnalyzeRequest

`Gallop.MsgPack.Formatters.SingleModeArcRaceAnalyzeRequestFormatter$Deserialize @0x5988860` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeArcRaceAnalyzeResponse

`Gallop.MsgPack.Formatters.SingleModeArcRaceAnalyzeResponseFormatter$Deserialize @0x5989b18` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcRaceAnalyzeResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcRaceAnalyzeResponse_CommonResponseFormatter$Deserialize @0x598a2b4` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcRaceAnalyzeTask

`Gallop.SingleModeArcRaceAnalyzeTask$Deserialize @0x598aecc` | 模式：? | key 数：0

## SingleModeArcRaceEndRequest

`Gallop.MsgPack.Formatters.SingleModeArcRaceEndRequestFormatter$Deserialize @0x598c91c` | 模式：? | key 数：7

| key | 字段名 |
|---|---|
| 0 | current_turn |

## NotDownParameterInfo

`Gallop.MsgPack.Formatters.NotDownParameterInfoFormatter$Deserialize @0x598f990` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | evaluation_chara_id_array |
| 1 | param_guard_array |
| 2 | bad_condition_guard_array |

读类型：nested

## NotGainCharaEffect

`Gallop.MsgPack.Formatters.NotGainCharaEffectFormatter$Deserialize @0x5990210` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | effected_chara_effect_id |
| 1 | not_gain_chara_effect_id |

读类型：int32, nested

## NotUpArcParameterInfo

`Gallop.MsgPack.Formatters.NotUpArcParameterInfoFormatter$Deserialize @0x5990960` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | rival_boost_chara_id_array |
| 1 | all_rival_boost_flag |

读类型：bool, nested, int32

## NotUpParameterInfo

`Gallop.MsgPack.Formatters.NotUpParameterInfoFormatter$Deserialize @0x5991d84` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | status_type_array |
| 1 | chara_effect_id_array |
| 2 | skill_id_array |
| 3 | skill_tips_array |
| 4 | skill_lv_id_array |
| 5 | evaluation_chara_id_array |
| 6 | command_lv_array |
| 7 | has_chara_effect_id_array |
| 8 | unsupported_evaluation_chara_id_array |
| 9 | unsupported_evaluation_support_card_id_array |
| 10 | not_gain_chara_effect_array |

读类型：nested

## NotUpTeamParameterInfo

`Gallop.MsgPack.Formatters.NotUpTeamParameterInfoFormatter$Deserialize @0x5992b70` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | status_array |

读类型：nested

## NoteDataForDisplay

`Gallop.MsgPack.Formatters.NoteDataForDisplayFormatter$Deserialize @0x5993484` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | data_id |
| 2 | create_time |
| 3 | new_flag |

读类型：int32, nested

## NoteDataForRegist

`Gallop.MsgPack.Formatters.NoteDataForRegistFormatter$Deserialize @0x5993c40` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | data_id |

读类型：int32

## NoteGetDirectoryCardRequest

`Gallop.MsgPack.Formatters.NoteGetDirectoryCardRequestFormatter$Deserialize @0x5995814` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |

读类型：int32, nested, int64

## NoteGetDirectoryCardResponse

`Gallop.MsgPack.Formatters.NoteGetDirectoryCardResponseFormatter$Deserialize @0x5996a9c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## NoteGetDirectoryCardResponse_CommonResponse

`Gallop.MsgPack.Formatters.NoteGetDirectoryCardResponse_CommonResponseFormatter$Deserialize @0x5997238` | 模式：Map | key 数：0

读类型：nested

## NoteGetDirectoryCardTask

`Gallop.NoteGetDirectoryCardTask$Deserialize @0x5997e50` | 模式：? | key 数：0

## NoteGetNewCharaDataRequest

`Gallop.MsgPack.Formatters.NoteGetNewCharaDataRequestFormatter$Deserialize @0x5999944` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |

读类型：int32, nested, int64

## NoteGetNewCharaDataResponse

`Gallop.MsgPack.Formatters.NoteGetNewCharaDataResponseFormatter$Deserialize @0x599abcc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## NoteGetNewCharaDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.NoteGetNewCharaDataResponse_CommonResponseFormatter$Deserialize @0x599ba1c` | 模式：? | key 数：0

## NoteGetNewCharaDataTask

`Gallop.NoteGetNewCharaDataTask$Deserialize @0x599c9b8` | 模式：? | key 数：2

## NoteGetNicknameDataRequest

`Gallop.MsgPack.Formatters.NoteGetNicknameDataRequestFormatter$Deserialize @0x599e4ac` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |

## NoteGetNicknameDataResponse

`Gallop.MsgPack.Formatters.NoteGetNicknameDataResponseFormatter$Deserialize @0x599f734` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## NoteGetNicknameDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.NoteGetNicknameDataResponse_CommonResponseFormatter$Deserialize @0x599fed0` | 模式：Map | key 数：0

读类型：nested

## NoteGetNicknameDataTask

`Gallop.NoteGetNicknameDataTask$Deserialize @0x59a0ae8` | 模式：? | key 数：0

## NoteGetScenarioRecordRequest

`Gallop.MsgPack.Formatters.NoteGetScenarioRecordRequestFormatter$Deserialize @0x59a25dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | scenario_id |

读类型：int32, nested, int64

## NoteGetScenarioRecordResponse

`Gallop.MsgPack.Formatters.NoteGetScenarioRecordResponseFormatter$Deserialize @0x59a3864` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## NoteGetScenarioRecordResponse_CommonResponse

`Gallop.MsgPack.Formatters.NoteGetScenarioRecordResponse_CommonResponseFormatter$Deserialize @0x59a4000` | 模式：Map | key 数：0

读类型：nested

## NoteGetScenarioRecordTask

`Gallop.NoteGetScenarioRecordTask$Deserialize @0x59a4c18` | 模式：? | key 数：0

## NoteLoadRequest

`Gallop.MsgPack.Formatters.NoteLoadRequestFormatter$Deserialize @0x59a693c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | add_voice_data_array |
| 1 | add_home_story_data_array |
| 2 | request_directory_card |

读类型：nested, int32, int64

## NoteLoadResponse

`Gallop.MsgPack.Formatters.NoteLoadResponseFormatter$Deserialize @0x59a7de4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeCheckEventRequest

`Gallop.MsgPack.Formatters.SingleModeFreeCheckEventRequestFormatter$Deserialize @0x59aad24` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | chara_id |
| 2 | choice_number |
| 3 | current_turn |

读类型：int32, nested

## SingleModeFreeCheckEventResponse

`Gallop.MsgPack.Formatters.SingleModeFreeCheckEventResponseFormatter$Deserialize @0x59ac098` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeFreeCheckEventResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeCheckEventResponse_CommonResponseFormatter$Deserialize @0x59ad4a0` | 模式：? | key 数：0

## SingleModeFreeCheckEventTask

`Gallop.SingleModeFreeCheckEventTask$Deserialize @0x59ae784` | 模式：? | key 数：0

## SingleModeFreeChoiceRewardRequest

`Gallop.MsgPack.Formatters.SingleModeFreeChoiceRewardRequestFormatter$Deserialize @0x59b0278` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |

读类型：int32, nested, int64

## SingleModeFreeChoiceRewardResponse

`Gallop.MsgPack.Formatters.SingleModeFreeChoiceRewardResponseFormatter$Deserialize @0x59b1500` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeChoiceRewardResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeChoiceRewardResponse_CommonResponseFormatter$Deserialize @0x59b1c9c` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeChoiceRewardTask

`Gallop.SingleModeFreeChoiceRewardTask$Deserialize @0x59b28b4` | 模式：? | key 数：2

读类型：nested

## SingleModeFreeCommandInfo

`Gallop.MsgPack.Formatters.SingleModeFreeCommandInfoFormatter$Deserialize @0x59b2fd4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | params_inc_dec_info_array |

读类型：int32, nested

## SingleModeFreeContinueRequest

`Gallop.MsgPack.Formatters.SingleModeFreeContinueRequestFormatter$Deserialize @0x59b4d44` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | continue_type |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeFreeContinueResponse

`Gallop.MsgPack.Formatters.SingleModeFreeContinueResponseFormatter$Deserialize @0x59b5ffc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeContinueResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeContinueResponse_CommonResponseFormatter$Deserialize @0x59b6e6c` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeContinueTask

`Gallop.SingleModeFreeContinueTask$Deserialize @0x59b7e90` | 模式：? | key 数：2

## SingleModeFreeDataSet

`Gallop.MsgPack.Formatters.SingleModeFreeDataSetFormatter$Deserialize @0x59b91a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | shop_id |
| 1 | sale_value |
| 2 | win_points |
| 3 | gained_coin_num |
| 4 | coin_num |
| 5 | twinkle_race_ranking |
| 6 | user_item_info_array |
| 7 | pick_up_item_info_array |
| 8 | twinkle_race_npc_info_array |
| 9 | item_effect_array |
| 10 | twinkle_race_npc_result_array |
| 11 | rival_race_info_array |
| 12 | command_info_array |
| 13 | unchecked_event_achievement_id |

读类型：int32, nested

## SingleModeFreeExchangeItemInfo

`Gallop.MsgPack.Formatters.SingleModeFreeExchangeItemInfoFormatter$Deserialize @0x59b9f1c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | shop_item_id |
| 1 | current_num |

读类型：int32

## SingleModeFreeExecCommandRequest

`Gallop.MsgPack.Formatters.SingleModeFreeExecCommandRequestFormatter$Deserialize @0x59bbec4` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | command_group_id |
| 3 | select_id |
| 4 | current_turn |
| 5 | current_vital |

## SingleModeFreeExecCommandResponse

`Gallop.MsgPack.Formatters.SingleModeFreeExecCommandResponseFormatter$Deserialize @0x59bd290` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeFreeExecCommandResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeExecCommandResponse_CommonResponseFormatter$Deserialize @0x59be3b8` | 模式：? | key 数：0

## SingleModeFreeExecCommandTask

`Gallop.SingleModeFreeExecCommandTask$Deserialize @0x59bf54c` | 模式：? | key 数：0

## SingleModeFreeFactorLotteryRequest

`Gallop.MsgPack.Formatters.SingleModeFreeFactorLotteryRequestFormatter$Deserialize @0x59c1350` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |
| 1 | tp_info |
| 2 | use_tp |
| 3 | request_lottery_type |
| 4 | use_coin |

读类型：int32, nested

## SingleModeFreeFactorLotteryResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFactorLotteryResponseFormatter$Deserialize @0x59c2770` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeFactorLotteryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFactorLotteryResponse_CommonResponseFormatter$Deserialize @0x59c2f0c` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamFinishClawCraneRequest

`Gallop.MsgPack.Formatters.SingleModeTeamFinishClawCraneRequestFormatter$Deserialize @0x59c5c8c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | plushies |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeTeamFinishClawCraneResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFinishClawCraneResponseFormatter$Deserialize @0x59c701c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamFinishClawCraneResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFinishClawCraneResponse_CommonResponseFormatter$Deserialize @0x59c7bf4` | 模式：Map | key 数：0

读类型：nested, int32, bool

## SingleModeTeamFinishClawCraneTask

`Gallop.SingleModeTeamFinishClawCraneTask$Deserialize @0x59c8a8c` | 模式：? | key 数：0

## SingleModeTeamFinishRequest

`Gallop.MsgPack.Formatters.SingleModeTeamFinishRequestFormatter$Deserialize @0x59ca714` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_force_delete |
| 1 | current_turn |
| 2 | factor_lottery_id |

读类型：int32, nested, int64

## SingleModeTeamFinishResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFinishResponseFormatter$Deserialize @0x59cbaa0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeTeamFinishResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamFinishResponse_CommonResponseFormatter$Deserialize @0x59cc23c` | 模式：? | key 数：2

## SingleModeTeamFinishTask

`Gallop.SingleModeTeamFinishTask$Deserialize @0x59cce54` | 模式：? | key 数：0

## SingleModeTeamFrameOrder

`Gallop.MsgPack.Formatters.SingleModeTeamFrameOrderFormatter$Deserialize @0x59cd574` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | distance_type |
| 1 | race_order |
| 2 | random_info_array |

## SingleModeTeamGainSkillsRequest

`Gallop.MsgPack.Formatters.SingleModeTeamGainSkillsRequestFormatter$Deserialize @0x59cf384` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gain_skill_info_array |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeTeamGainSkillsResponse

`Gallop.MsgPack.Formatters.SingleModeTeamGainSkillsResponseFormatter$Deserialize @0x59d0714` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamGainSkillsResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamGainSkillsResponse_CommonResponseFormatter$Deserialize @0x59d1174` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamGainSkillsTask

`Gallop.SingleModeTeamGainSkillsTask$Deserialize @0x59d1f30` | 模式：? | key 数：0

## SingleModeTeamGetChoiceRewardRequest

`Gallop.MsgPack.Formatters.SingleModeTeamGetChoiceRewardRequestFormatter$Deserialize @0x59d3a24` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |

读类型：int32, nested, int64

## SingleModeTeamGetChoiceRewardResponse

`Gallop.MsgPack.Formatters.SingleModeTeamGetChoiceRewardResponseFormatter$Deserialize @0x59d4cac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamGetChoiceRewardResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamGetChoiceRewardResponse_CommonResponseFormatter$Deserialize @0x59d5448` | 模式：Map | key 数：0

读类型：nested

## SingleModeTeamGetChoiceRewardTask

`Gallop.SingleModeTeamGetChoiceRewardTask$Deserialize @0x59d6060` | 模式：? | key 数：2

## SingleModeTeamInfo

`Gallop.MsgPack.Formatters.SingleModeTeamInfoFormatter$Deserialize @0x59d7118` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | team_name_id |
| 1 | speed_rank |
| 2 | stamina_rank |
| 3 | power_rank |
| 4 | guts_rank |
| 5 | wiz_rank |
| 6 | team_power |
| 7 | team_rank |
| 8 | team_rank_state |
| 9 | team_title |
| 10 | guide_partner_count |
| 11 | is_scout_enable |
| 12 | team_chara_info_array |
| 13 | team_data_array |
| 14 | team_edit_flag |

读类型：int32, nested, bool

## SingleModeTeamLoadRequest

`Gallop.MsgPack.Formatters.SingleModeTeamLoadRequestFormatter$Deserialize @0x59d90e4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeTeamLoadResponse

`Gallop.MsgPack.Formatters.SingleModeTeamLoadResponseFormatter$Deserialize @0x59da324` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeTeamLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeTeamLoadResponse_CommonResponseFormatter$Deserialize @0x59dad84` | 模式：Map | key 数：0

## SingleModeTeamLoadTask

`Gallop.SingleModeTeamLoadTask$Deserialize @0x59dbb40` | 模式：? | key 数：0

## SingleModeTeamMultiRaceReserveRequest

`Gallop.MsgPack.Formatters.SingleModeTeamMultiRaceReserveRequestFormatter$Deserialize @0x59dd630` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | single_mode_multi_race_reserve_request_common |

## CircleUserApproveScoutResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserApproveScoutResponse_CommonResponseFormatter$Deserialize @0x59df808` | 模式：Map | key 数：0

读类型：nested

## CircleUserApproveScoutTask

`Gallop.CircleUserApproveScoutTask$Deserialize @0x59e04c8` | 模式：? | key 数：0

## CircleUserCancelJoinRequestRequest

`Gallop.MsgPack.Formatters.CircleUserCancelJoinRequestRequestFormatter$Deserialize @0x59e1fbc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | circle_id |

读类型：int32, nested, int64

## CircleUserCancelJoinRequestResponse

`Gallop.MsgPack.Formatters.CircleUserCancelJoinRequestResponseFormatter$Deserialize @0x59e3244` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserCancelJoinRequestResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserCancelJoinRequestResponse_CommonResponseFormatter$Deserialize @0x59e3834` | 模式：Map | key 数：0

## CircleUserCancelJoinRequestTask

`Gallop.CircleUserCancelJoinRequestTask$Deserialize @0x59e435c` | 模式：? | key 数：0

## CircleUserCancelScoutRequest

`Gallop.MsgPack.Formatters.CircleUserCancelScoutRequestFormatter$Deserialize @0x59e5e50` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_viewer_id |

读类型：int64, nested, int32

## CircleUserCancelScoutResponse

`Gallop.MsgPack.Formatters.CircleUserCancelScoutResponseFormatter$Deserialize @0x59e7108` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserCancelScoutResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserCancelScoutResponse_CommonResponseFormatter$Deserialize @0x59e76f8` | 模式：Map | key 数：0

## CircleUserCancelScoutTask

`Gallop.CircleUserCancelScoutTask$Deserialize @0x59e8220` | 模式：? | key 数：0

## CircleUserChangeLeaderRequest

`Gallop.MsgPack.Formatters.CircleUserChangeLeaderRequestFormatter$Deserialize @0x59e9d14` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_viewer_id |

读类型：int64, nested, int32

## CircleUserChangeLeaderResponse

`Gallop.MsgPack.Formatters.CircleUserChangeLeaderResponseFormatter$Deserialize @0x59eafcc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## CircleUserChangeLeaderResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserChangeLeaderResponse_CommonResponseFormatter$Deserialize @0x59eb768` | 模式：Map | key 数：0

读类型：nested

## CircleUserChangeLeaderTask

`Gallop.CircleUserChangeLeaderTask$Deserialize @0x59ec380` | 模式：? | key 数：0

## CircleUserChangeSubLeaderRequest

`Gallop.MsgPack.Formatters.CircleUserChangeSubLeaderRequestFormatter$Deserialize @0x59edf34` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_viewer_id |
| 1 | is_set |

读类型：int64, nested, int32

## CircleUserChangeSubLeaderResponse

`Gallop.MsgPack.Formatters.CircleUserChangeSubLeaderResponseFormatter$Deserialize @0x59ef294` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserChangeSubLeaderResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserChangeSubLeaderResponse_CommonResponseFormatter$Deserialize @0x59ef884` | 模式：Map | key 数：0

## CircleUserChangeSubLeaderTask

`Gallop.CircleUserChangeSubLeaderTask$Deserialize @0x59f03ac` | 模式：? | key 数：0

## CircleUserCheckedRequestRequest

`Gallop.MsgPack.Formatters.CircleUserCheckedRequestRequestFormatter$Deserialize @0x59f1de0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CircleUserCheckedRequestResponse

`Gallop.MsgPack.Formatters.CircleUserCheckedRequestResponseFormatter$Deserialize @0x59f3020` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserCheckedRequestResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserCheckedRequestResponse_CommonResponseFormatter$Deserialize @0x59f370c` | 模式：Map | key 数：0

读类型：int64

## CircleUserCheckedRequestTask

`Gallop.CircleUserCheckedRequestTask$Deserialize @0x59f4290` | 模式：? | key 数：1

## CircleUserDeclineJoinRequestRequest

`Gallop.MsgPack.Formatters.CircleUserDeclineJoinRequestRequestFormatter$Deserialize @0x59f6548` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_viewer_id |

读类型：int64, nested, int32

## CircleUserDeclineJoinRequestResponse

`Gallop.MsgPack.Formatters.CircleUserDeclineJoinRequestResponseFormatter$Deserialize @0x59f7800` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserDeclineJoinRequestResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserDeclineJoinRequestResponse_CommonResponseFormatter$Deserialize @0x59f7df0` | 模式：Map | key 数：0

## CircleUserDeclineJoinRequestTask

`Gallop.CircleUserDeclineJoinRequestTask$Deserialize @0x59f8918` | 模式：? | key 数：0

## SingleModeVenusRaceEndTask

`Gallop.SingleModeVenusRaceEndTask$Deserialize @0x59fa4ac` | 模式：? | key 数：0

## SingleModeVenusRaceEntryRequest

`Gallop.MsgPack.Formatters.SingleModeVenusRaceEntryRequestFormatter$Deserialize @0x59fc060` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusRaceEntryResponse

`Gallop.MsgPack.Formatters.SingleModeVenusRaceEntryResponseFormatter$Deserialize @0x59fd318` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusRaceEntryResponse_CommonResponseFormatter$Deserialize @0x59fe030` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusRaceEntryTask

`Gallop.SingleModeVenusRaceEntryTask$Deserialize @0x59fef84` | 模式：? | key 数：0

## SingleModeVenusRaceHistory

`Gallop.MsgPack.Formatters.SingleModeVenusRaceHistoryFormatter$Deserialize @0x59ff5f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |
| 1 | turn |
| 2 | result_rank |

读类型：int32

## SingleModeVenusRaceOutRequest

`Gallop.MsgPack.Formatters.SingleModeVenusRaceOutRequestFormatter$Deserialize @0x5a01220` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusRaceOutResponse

`Gallop.MsgPack.Formatters.SingleModeVenusRaceOutResponseFormatter$Deserialize @0x5a024a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusRaceOutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusRaceOutResponse_CommonResponseFormatter$Deserialize @0x5a03060` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusRaceOutTask

`Gallop.SingleModeVenusRaceOutTask$Deserialize @0x5a03edc` | 模式：? | key 数：0

## SingleModeVenusRaceStartRequest

`Gallop.MsgPack.Formatters.SingleModeVenusRaceStartRequestFormatter$Deserialize @0x5a05a90` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_short |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusRaceStartResponse

`Gallop.MsgPack.Formatters.SingleModeVenusRaceStartResponseFormatter$Deserialize @0x5a06d48` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusRaceStartResponse_CommonResponseFormatter$Deserialize @0x5a07648` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusRaceStartTask

`Gallop.SingleModeVenusRaceStartTask$Deserialize @0x5a0832c` | 模式：? | key 数：2

读类型：nested

## SingleModeVenusSpiritHistoryInfo

`Gallop.MsgPack.Formatters.SingleModeVenusSpiritHistoryInfoFormatter$Deserialize @0x5a08afc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | set_id |
| 1 | spirit_info_array |
| 2 | venus_spirit_active_effect_info_array |

读类型：int32, nested

## SingleModeVenusSpiritInfo

`Gallop.MsgPack.Formatters.SingleModeVenusSpiritInfoFormatter$Deserialize @0x5a093b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | spirit_num |
| 1 | spirit_id |
| 2 | effect_group_id |

读类型：int32

## SingleModeVenusSpiritUseRequest

`Gallop.MsgPack.Formatters.SingleModeVenusSpiritUseRequestFormatter$Deserialize @0x5a0afe0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

## SingleModeVenusSpiritUseResponse

`Gallop.MsgPack.Formatters.SingleModeVenusSpiritUseResponseFormatter$Deserialize @0x5a0c268` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeVenusSpiritUseResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusSpiritUseResponse_CommonResponseFormatter$Deserialize @0x5a0ccc8` | 模式：? | key 数：0

## SingleModeVenusSpiritUseTask

`Gallop.SingleModeVenusSpiritUseTask$Deserialize @0x5a0da84` | 模式：? | key 数：0

## SingleModeVenusStartRequest

`Gallop.MsgPack.Formatters.SingleModeVenusStartRequestFormatter$Deserialize @0x5a0f9cc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | start_chara |
| 1 | tp_info |
| 2 | current_money |
| 3 | use_tp |
| 4 | current_succession_rank_point |

读类型：nested, int32

## SingleModeVenusStartResponse

`Gallop.MsgPack.Formatters.SingleModeVenusStartResponseFormatter$Deserialize @0x5a10e5c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusStartResponse_CommonResponseFormatter$Deserialize @0x5a1175c` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusStartTask

`Gallop.SingleModeVenusStartTask$Deserialize @0x5a12440` | 模式：? | key 数：0

## SingleModeVenusVenusRaceContinueRequest

`Gallop.MsgPack.Formatters.SingleModeVenusVenusRaceContinueRequestFormatter$Deserialize @0x5a13f50` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | continue_type |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusExecCommandResponse

`Gallop.MsgPack.Formatters.SingleModeVenusExecCommandResponseFormatter$Deserialize @0x5a16208` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusExecCommandResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusExecCommandResponse_CommonResponseFormatter$Deserialize @0x5a17330` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusExecCommandTask

`Gallop.SingleModeVenusExecCommandTask$Deserialize @0x5a1856c` | 模式：? | key 数：0

## SingleModeVenusFactorLotteryRequest

`Gallop.MsgPack.Formatters.SingleModeVenusFactorLotteryRequestFormatter$Deserialize @0x5a1a414` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |
| 1 | tp_info |
| 2 | use_tp |
| 3 | request_lottery_type |
| 4 | use_coin |

读类型：int32, nested

## SingleModeVenusFactorLotteryResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFactorLotteryResponseFormatter$Deserialize @0x5a1b834` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeVenusFactorLotteryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFactorLotteryResponse_CommonResponseFormatter$Deserialize @0x5a1bfd0` | 模式：? | key 数：0

## SingleModeVenusFactorLotteryTask

`Gallop.SingleModeVenusFactorLotteryTask$Deserialize @0x5a1cbe8` | 模式：? | key 数：2

## SingleModeVenusFactorReloadRequest

`Gallop.MsgPack.Formatters.SingleModeVenusFactorReloadRequestFormatter$Deserialize @0x5a1e6dc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |

## SingleModeVenusFactorReloadResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFactorReloadResponseFormatter$Deserialize @0x5a1f964` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusFactorReloadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFactorReloadResponse_CommonResponseFormatter$Deserialize @0x5a20100` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusFactorReloadTask

`Gallop.SingleModeVenusFactorReloadTask$Deserialize @0x5a20d18` | 模式：? | key 数：0

## SingleModeVenusFactorRelotteryEndRequest

`Gallop.MsgPack.Formatters.SingleModeVenusFactorRelotteryEndRequestFormatter$Deserialize @0x5a2274c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeVenusFactorRelotteryEndResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFactorRelotteryEndResponseFormatter$Deserialize @0x5a2398c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusFactorRelotteryEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFactorRelotteryEndResponse_CommonResponseFormatter$Deserialize @0x5a23f7c` | 模式：Map | key 数：0

## SingleModeVenusFactorRelotteryEndTask

`Gallop.SingleModeVenusFactorRelotteryEndTask$Deserialize @0x5a24aa4` | 模式：? | key 数：0

## SingleModeVenusFactorSelectRequest

`Gallop.MsgPack.Formatters.SingleModeVenusFactorSelectRequestFormatter$Deserialize @0x5a2686c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |
| 1 | skill_id_array |
| 2 | gain_skill_upgrade_info_array |

读类型：int32, nested, int64

## SingleModeVenusFactorSelectResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFactorSelectResponseFormatter$Deserialize @0x5a27cc4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusFactorSelectResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFactorSelectResponse_CommonResponseFormatter$Deserialize @0x5a28460` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusFactorSelectTask

`Gallop.SingleModeVenusFactorSelectTask$Deserialize @0x5a29078` | 模式：? | key 数：0

## SingleModeVenusFinishClawCraneRequest

`Gallop.MsgPack.Formatters.SingleModeVenusFinishClawCraneRequestFormatter$Deserialize @0x5a2accc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | plushies |
| 1 | current_turn |

读类型：nested

## SingleModeVenusFinishClawCraneResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFinishClawCraneResponseFormatter$Deserialize @0x5a2c05c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeVenusFinishClawCraneResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusFinishClawCraneResponse_CommonResponseFormatter$Deserialize @0x5a2cc34` | 模式：? | key 数：0

## SingleModeVenusFinishClawCraneTask

`Gallop.SingleModeVenusFinishClawCraneTask$Deserialize @0x5a2dacc` | 模式：? | key 数：0

## SingleModeVenusFinishRequest

`Gallop.MsgPack.Formatters.SingleModeVenusFinishRequestFormatter$Deserialize @0x5a2f6b0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_force_delete |
| 1 | current_turn |
| 2 | factor_lottery_id |

读类型：int32, nested, int64

## SingleModeArcArcRaceAnalyzeRequest

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceAnalyzeRequestFormatter$Deserialize @0x5a32c6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeArcArcRaceAnalyzeResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceAnalyzeResponseFormatter$Deserialize @0x5a33ef8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcArcRaceAnalyzeResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceAnalyzeResponse_CommonResponseFormatter$Deserialize @0x5a34694` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcArcRaceAnalyzeTask

`Gallop.SingleModeArcArcRaceAnalyzeTask$Deserialize @0x5a35354` | 模式：? | key 数：0

## SingleModeArcArcRaceContinueRequest

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceContinueRequestFormatter$Deserialize @0x5a36f08` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | continue_type |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeArcArcRaceContinueResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceContinueResponseFormatter$Deserialize @0x5a381c0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcArcRaceContinueResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceContinueResponse_CommonResponseFormatter$Deserialize @0x5a38ed8` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcArcRaceContinueTask

`Gallop.SingleModeArcArcRaceContinueTask$Deserialize @0x5a39e2c` | 模式：? | key 数：0

## SingleModeArcArcRaceEndRequest

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceEndRequestFormatter$Deserialize @0x5a3b920` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

## SingleModeArcArcRaceEndResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceEndResponseFormatter$Deserialize @0x5a3cba8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeArcArcRaceEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceEndResponse_CommonResponseFormatter$Deserialize @0x5a3da18` | 模式：? | key 数：2

## SingleModeArcArcRaceEndTask

`Gallop.SingleModeArcArcRaceEndTask$Deserialize @0x5a3ea3c` | 模式：? | key 数：0

## SingleModeArcArcRaceEntryRequest

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceEntryRequestFormatter$Deserialize @0x5a40530` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeArcArcRaceEntryResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceEntryResponseFormatter$Deserialize @0x5a417b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcArcRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceEntryResponse_CommonResponseFormatter$Deserialize @0x5a42218` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcArcRaceEntryTask

`Gallop.SingleModeArcArcRaceEntryTask$Deserialize @0x5a42fd4` | 模式：? | key 数：0

## SingleModeArcArcRaceOutRequest

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceOutRequestFormatter$Deserialize @0x5a44ac8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeArcArcRaceOutResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceOutResponseFormatter$Deserialize @0x5a45d50` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcArcRaceOutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceOutResponse_CommonResponseFormatter$Deserialize @0x5a467b0` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcArcRaceOutTask

`Gallop.SingleModeArcArcRaceOutTask$Deserialize @0x5a4756c` | 模式：? | key 数：0

## SingleModeArcArcRaceStartRequest

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceStartRequestFormatter$Deserialize @0x5a49120` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_short |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeArcArcRaceStartResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceStartResponseFormatter$Deserialize @0x5a4a3d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcArcRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcArcRaceStartResponse_CommonResponseFormatter$Deserialize @0x5a4af90` | 模式：? | key 数：0

## SingleModeArcArcRaceStartTask

`Gallop.SingleModeArcArcRaceStartTask$Deserialize @0x5a4be0c` | 模式：? | key 数：0

## SingleModeLiveFactorRelotteryEndResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFactorRelotteryEndResponseFormatter$Deserialize @0x5a4c51c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeLiveFactorRelotteryEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFactorRelotteryEndResponse_CommonResponseFormatter$Deserialize @0x5a4cb0c` | 模式：? | key 数：0

## SingleModeLiveFactorRelotteryEndTask

`Gallop.SingleModeLiveFactorRelotteryEndTask$Deserialize @0x5a4d6dc` | 模式：? | key 数：2

## SingleModeLiveFactorSelectRequest

`Gallop.MsgPack.Formatters.SingleModeLiveFactorSelectRequestFormatter$Deserialize @0x5a4f4a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |
| 1 | skill_id_array |
| 2 | gain_skill_upgrade_info_array |

读类型：int32, nested, int64

## SingleModeLiveFactorSelectResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFactorSelectResponseFormatter$Deserialize @0x5a508fc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveFactorSelectResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFactorSelectResponse_CommonResponseFormatter$Deserialize @0x5a51098` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveFactorSelectTask

`Gallop.SingleModeLiveFactorSelectTask$Deserialize @0x5a51cb0` | 模式：? | key 数：0

## SingleModeLiveFinishClawCraneRequest

`Gallop.MsgPack.Formatters.SingleModeLiveFinishClawCraneRequestFormatter$Deserialize @0x5a53904` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | plushies |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeLiveFinishClawCraneResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFinishClawCraneResponseFormatter$Deserialize @0x5a54c94` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveFinishClawCraneResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFinishClawCraneResponse_CommonResponseFormatter$Deserialize @0x5a5586c` | 模式：Map | key 数：0

读类型：nested, int32, bool

## SingleModeLiveFinishClawCraneTask

`Gallop.SingleModeLiveFinishClawCraneTask$Deserialize @0x5a56704` | 模式：? | key 数：0

## SingleModeLiveFinishRequest

`Gallop.MsgPack.Formatters.SingleModeLiveFinishRequestFormatter$Deserialize @0x5a5838c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_force_delete |
| 1 | factor_lottery_id |
| 2 | current_turn |

读类型：int32, nested, int64

## SingleModeLiveFinishResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFinishResponseFormatter$Deserialize @0x5a59718` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveFinishResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveFinishResponse_CommonResponseFormatter$Deserialize @0x5a59eb4` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveFinishTask

`Gallop.SingleModeLiveFinishTask$Deserialize @0x5a5aacc` | 模式：? | key 数：0

## SingleModeLiveGainSkillsRequest

`Gallop.MsgPack.Formatters.SingleModeLiveGainSkillsRequestFormatter$Deserialize @0x5a5c720` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | gain_skill_info_array |
| 1 | current_turn |

## SingleModeLiveGainSkillsResponse

`Gallop.MsgPack.Formatters.SingleModeLiveGainSkillsResponseFormatter$Deserialize @0x5a5dab0` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeLiveGainSkillsResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveGainSkillsResponse_CommonResponseFormatter$Deserialize @0x5a5e510` | 模式：? | key 数：0

## SingleModeLiveGainSkillsTask

`Gallop.SingleModeLiveGainSkillsTask$Deserialize @0x5a5f2cc` | 模式：? | key 数：0

## SingleModeLiveGetChoiceRewardRequest

`Gallop.MsgPack.Formatters.SingleModeLiveGetChoiceRewardRequestFormatter$Deserialize @0x5a60dc0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |

读类型：int32, nested, int64

## SingleModeLiveGetChoiceRewardResponse

`Gallop.MsgPack.Formatters.SingleModeLiveGetChoiceRewardResponseFormatter$Deserialize @0x5a62048` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeLiveGetChoiceRewardResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeLiveGetChoiceRewardResponse_CommonResponseFormatter$Deserialize @0x5a627e4` | 模式：Map | key 数：0

读类型：nested

## SingleModeLiveGetChoiceRewardTask

`Gallop.SingleModeLiveGetChoiceRewardTask$Deserialize @0x5a633fc` | 模式：Map | key 数：0

## SingleModeLiveInfo

`Gallop.MsgPack.Formatters.SingleModeLiveInfoFormatter$Deserialize @0x5a638f8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | live_id |

读类型：int32

## SingleModeLiveLiveResult

`Gallop.MsgPack.Formatters.SingleModeLiveLiveResultFormatter$Deserialize @0x5a63f40` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | live_type |
| 1 | result_state |

读类型：int32

## SingleModeLiveLiveStartRequest

`Gallop.MsgPack.Formatters.SingleModeLiveLiveStartRequestFormatter$Deserialize @0x5a65a70` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |

读类型：int32, nested, int64

## SingleModeFreeFactorLotteryTask

`Gallop.SingleModeFreeFactorLotteryTask$Deserialize @0x5a6817c` | 模式：? | key 数：0

## SingleModeFreeFactorReloadRequest

`Gallop.MsgPack.Formatters.SingleModeFreeFactorReloadRequestFormatter$Deserialize @0x5a69c70` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |

读类型：int32, nested, int64

## SingleModeFreeFactorReloadResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFactorReloadResponseFormatter$Deserialize @0x5a6aef8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeFreeFactorReloadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFactorReloadResponse_CommonResponseFormatter$Deserialize @0x5a6b694` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeFactorReloadTask

`Gallop.SingleModeFreeFactorReloadTask$Deserialize @0x5a6c2ac` | 模式：? | key 数：0

## SingleModeFreeFactorRelotteryEndRequest

`Gallop.MsgPack.Formatters.SingleModeFreeFactorRelotteryEndRequestFormatter$Deserialize @0x5a6dce0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeFreeFactorRelotteryEndResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFactorRelotteryEndResponseFormatter$Deserialize @0x5a6ef20` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeFreeFactorRelotteryEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFactorRelotteryEndResponse_CommonResponseFormatter$Deserialize @0x5a6f510` | 模式：Map | key 数：0

## SingleModeFreeFactorRelotteryEndTask

`Gallop.SingleModeFreeFactorRelotteryEndTask$Deserialize @0x5a70038` | 模式：? | key 数：0

## SingleModeFreeFactorSelectRequest

`Gallop.MsgPack.Formatters.SingleModeFreeFactorSelectRequestFormatter$Deserialize @0x5a71e00` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | current_turn |
| 1 | skill_id_array |
| 2 | gain_skill_upgrade_info_array |

读类型：int32, nested, int64

## SingleModeFreeFactorSelectResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFactorSelectResponseFormatter$Deserialize @0x5a73258` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeFactorSelectResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFactorSelectResponse_CommonResponseFormatter$Deserialize @0x5a739f4` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeFactorSelectTask

`Gallop.SingleModeFreeFactorSelectTask$Deserialize @0x5a7460c` | 模式：? | key 数：0

## SingleModeFreeFinishClawCraneRequest

`Gallop.MsgPack.Formatters.SingleModeFreeFinishClawCraneRequestFormatter$Deserialize @0x5a76260` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | plushies |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeFreeFinishClawCraneResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFinishClawCraneResponseFormatter$Deserialize @0x5a775f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeFinishClawCraneResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFinishClawCraneResponse_CommonResponseFormatter$Deserialize @0x5a781c8` | 模式：Map | key 数：0

读类型：nested, int32, bool

## SingleModeFreeFinishClawCraneTask

`Gallop.SingleModeFreeFinishClawCraneTask$Deserialize @0x5a79060` | 模式：? | key 数：0

## SingleModeFreeFinishRequest

`Gallop.MsgPack.Formatters.SingleModeFreeFinishRequestFormatter$Deserialize @0x5a7ace8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_force_delete |
| 1 | current_turn |
| 2 | factor_lottery_id |

读类型：int32, nested

## SingleModeFreeFinishResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFinishResponseFormatter$Deserialize @0x5a7c074` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeFinishResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeFinishResponse_CommonResponseFormatter$Deserialize @0x5a7c810` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeFinishTask

`Gallop.SingleModeFreeFinishTask$Deserialize @0x5a7d428` | 模式：? | key 数：0

## SingleModeFreeGainSkillsRequest

`Gallop.MsgPack.Formatters.SingleModeFreeGainSkillsRequestFormatter$Deserialize @0x5a7f07c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gain_skill_info_array |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeFreeGainSkillsResponse

`Gallop.MsgPack.Formatters.SingleModeFreeGainSkillsResponseFormatter$Deserialize @0x5a8040c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeGainSkillsResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeGainSkillsResponse_CommonResponseFormatter$Deserialize @0x5a80e6c` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeGainSkillsTask

`Gallop.SingleModeFreeGainSkillsTask$Deserialize @0x5a81c28` | 模式：? | key 数：0

## SingleModeArcChangeRunningStyleRequest

`Gallop.MsgPack.Formatters.SingleModeArcChangeRunningStyleRequestFormatter$Deserialize @0x5a848b0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | running_style |
| 2 | current_turn |

读类型：int32, nested, int64

## SingleModeArcChangeRunningStyleResponse

`Gallop.MsgPack.Formatters.SingleModeArcChangeRunningStyleResponseFormatter$Deserialize @0x5a85bf8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcChangeRunningStyleResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcChangeRunningStyleResponse_CommonResponseFormatter$Deserialize @0x5a861e8` | 模式：Map | key 数：0

## SingleModeArcChangeRunningStyleTask

`Gallop.SingleModeArcChangeRunningStyleTask$Deserialize @0x5a86d10` | 模式：? | key 数：0

## SingleModeArcChangeShortCutRequest

`Gallop.MsgPack.Formatters.SingleModeArcChangeShortCutRequestFormatter$Deserialize @0x5a88998` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | short_cut_state |
| 1 | current_turn |
| 2 | is_non_short_cut_unchecked_event |

读类型：int32, nested, int64

## SingleModeArcChangeShortCutResponse

`Gallop.MsgPack.Formatters.SingleModeArcChangeShortCutResponseFormatter$Deserialize @0x5a89ce0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcChangeShortCutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcChangeShortCutResponse_CommonResponseFormatter$Deserialize @0x5a8a740` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcChangeShortCutTask

`Gallop.SingleModeArcChangeShortCutTask$Deserialize @0x5a8b4fc` | 模式：? | key 数：0

## SingleModeArcCheckEventRequest

`Gallop.MsgPack.Formatters.SingleModeArcCheckEventRequestFormatter$Deserialize @0x5a8d244` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | chara_id |
| 2 | choice_number |
| 3 | current_turn |

## SingleModeArcCheckEventResponse

`Gallop.MsgPack.Formatters.SingleModeArcCheckEventResponseFormatter$Deserialize @0x5a8e5b8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeArcCheckEventResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcCheckEventResponse_CommonResponseFormatter$Deserialize @0x5a8f900` | 模式：Map | key 数：0

读类型：nested, int32

## SingleModeArcCheckEventTask

`Gallop.SingleModeArcCheckEventTask$Deserialize @0x5a90bd0` | 模式：? | key 数：2

## SingleModeArcCommandInfo

`Gallop.MsgPack.Formatters.SingleModeArcCommandInfoFormatter$Deserialize @0x5a913b8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | params_inc_dec_info_array |
| 3 | add_global_exp |

读类型：int32, nested

## SingleModeArcContinueRequest

`Gallop.MsgPack.Formatters.SingleModeArcContinueRequestFormatter$Deserialize @0x5a93178` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | continue_type |
| 1 | current_turn |

读类型：int32, nested, int64

## SingleModeArcContinueResponse

`Gallop.MsgPack.Formatters.SingleModeArcContinueResponseFormatter$Deserialize @0x5a94430` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcContinueResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcContinueResponse_CommonResponseFormatter$Deserialize @0x5a952a0` | 模式：Map | key 数：0

读类型：nested

## SingleModeArcContinueTask

`Gallop.SingleModeArcContinueTask$Deserialize @0x5a962c4` | 模式：? | key 数：2

## SingleModeArcDataSet

`Gallop.MsgPack.Formatters.SingleModeArcDataSetFormatter$Deserialize @0x5a971fc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | arc_info |
| 1 | arc_rival_array |
| 2 | rival_race_info_array |
| 3 | selection_info |
| 4 | race_history_array |
| 5 | command_info_array |
| 6 | evaluation_info_array |
| 7 | not_up_arc_parameter_info |

读类型：nested

## SingleModeArcExecCommandRequest

`Gallop.MsgPack.Formatters.SingleModeArcExecCommandRequestFormatter$Deserialize @0x5a9976c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | command_group_id |
| 3 | select_id |
| 4 | current_turn |
| 5 | current_vital |

读类型：int32, nested, int64

## SingleModeArcExecCommandResponse

`Gallop.MsgPack.Formatters.SingleModeArcExecCommandResponseFormatter$Deserialize @0x5a9ab38` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeArcExecCommandResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeArcExecCommandResponse_CommonResponseFormatter$Deserialize @0x5a9bc60` | 模式：? | key 数：0

## SingleModeArcExecCommandTask

`Gallop.SingleModeArcExecCommandTask$Deserialize @0x5a9cdf4` | 模式：? | key 数：2

## SingleModeVenusActiveSpiritEffect

`Gallop.MsgPack.Formatters.SingleModeVenusActiveSpiritEffectFormatter$Deserialize @0x5a9d51c` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | effect_group_id |
| 2 | begin_turn |
| 3 | end_turn |

## SingleModeVenusChangeRunningStyleRequest

`Gallop.MsgPack.Formatters.SingleModeVenusChangeRunningStyleRequestFormatter$Deserialize @0x5a9f324` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | running_style |
| 2 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusChangeRunningStyleResponse

`Gallop.MsgPack.Formatters.SingleModeVenusChangeRunningStyleResponseFormatter$Deserialize @0x5aa066c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusChangeRunningStyleResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusChangeRunningStyleResponse_CommonResponseFormatter$Deserialize @0x5aa0c5c` | 模式：Map | key 数：0

## SingleModeVenusChangeRunningStyleTask

`Gallop.SingleModeVenusChangeRunningStyleTask$Deserialize @0x5aa1784` | 模式：? | key 数：0

## SingleModeVenusChangeShortCutRequest

`Gallop.MsgPack.Formatters.SingleModeVenusChangeShortCutRequestFormatter$Deserialize @0x5aa340c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | short_cut_state |
| 1 | current_turn |
| 2 | is_non_short_cut_unchecked_event |

读类型：int32, nested, int64

## SingleModeVenusChangeShortCutResponse

`Gallop.MsgPack.Formatters.SingleModeVenusChangeShortCutResponseFormatter$Deserialize @0x5aa4754` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusChangeShortCutResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusChangeShortCutResponse_CommonResponseFormatter$Deserialize @0x5aa51b4` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusChangeShortCutTask

`Gallop.SingleModeVenusChangeShortCutTask$Deserialize @0x5aa5f70` | 模式：? | key 数：2

## SingleModeVenusCharaCommandInfo

`Gallop.MsgPack.Formatters.SingleModeVenusCharaCommandInfoFormatter$Deserialize @0x5aa6698` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | spirit_id |
| 3 | is_boost |

读类型：int32

## SingleModeVenusCharaInfo

`Gallop.MsgPack.Formatters.SingleModeVenusCharaInfoFormatter$Deserialize @0x5aa6dc8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | venus_level |

读类型：int32

## SingleModeVenusCheckEventRequest

`Gallop.MsgPack.Formatters.SingleModeVenusCheckEventRequestFormatter$Deserialize @0x5aa8bf0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | chara_id |
| 2 | choice_number |
| 3 | current_turn |

读类型：int32, nested, int64

## SingleModeVenusCheckEventResponse

`Gallop.MsgPack.Formatters.SingleModeVenusCheckEventResponseFormatter$Deserialize @0x5aa9f64` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusCheckEventResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusCheckEventResponse_CommonResponseFormatter$Deserialize @0x5aab36c` | 模式：? | key 数：0

## SingleModeVenusCheckEventTask

`Gallop.SingleModeVenusCheckEventTask$Deserialize @0x5aac650` | 模式：? | key 数：0

## SingleModeVenusCommandInfo

`Gallop.MsgPack.Formatters.SingleModeVenusCommandInfoFormatter$Deserialize @0x5aacd70` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | params_inc_dec_info_array |

## SingleModeVenusContinueRequest

`Gallop.MsgPack.Formatters.SingleModeVenusContinueRequestFormatter$Deserialize @0x5aaeae0` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | continue_type |
| 1 | current_turn |

## SingleModeVenusContinueResponse

`Gallop.MsgPack.Formatters.SingleModeVenusContinueResponseFormatter$Deserialize @0x5aafd98` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeVenusContinueResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeVenusContinueResponse_CommonResponseFormatter$Deserialize @0x5ab0c08` | 模式：Map | key 数：0

读类型：nested

## SingleModeVenusContinueTask

`Gallop.SingleModeVenusContinueTask$Deserialize @0x5ab1c2c` | 模式：? | key 数：2

## SingleModeVenusDataSet

`Gallop.MsgPack.Formatters.SingleModeVenusDataSetFormatter$Deserialize @0x5ab3044` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_start_info |
| 1 | race_scenario |
| 2 | command_info_array |
| 3 | evaluation_info_array |
| 4 | spirit_info_array |
| 5 | venus_spirit_active_effect_info_array |
| 6 | venus_chara_info_array |
| 7 | venus_chara_command_info_array |
| 8 | venus_race_condition |
| 9 | venus_race_history_array |
| 10 | race_reward_info |
| 11 | live_item_id |

读类型：nested, int32

## SingleModeVenusEvaluationInfo

`Gallop.MsgPack.Formatters.SingleModeVenusEvaluationInfoFormatter$Deserialize @0x5ab3ffc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_id |
| 1 | chara_id |
| 2 | member_state |

读类型：int32

## SingleModeVenusExecCommandRequest

`Gallop.MsgPack.Formatters.SingleModeVenusExecCommandRequestFormatter$Deserialize @0x5ab5f58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | command_group_id |
| 3 | select_id |
| 4 | current_turn |
| 5 | current_vital |

读类型：int32, nested, int64

## DailyLegendRaceIndexResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceIndexResponseFormatter$Deserialize @0x5ab8324` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyLegendRaceIndexResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceIndexResponse_CommonResponseFormatter$Deserialize @0x5ab8c24` | 模式：Map | key 数：0

读类型：nested

## DailyLegendRaceIndexTask

`Gallop.DailyLegendRaceIndexTask$Deserialize @0x5ab99b0` | 模式：? | key 数：2

## DailyLegendRacePlayingInfo

`Gallop.MsgPack.Formatters.DailyLegendRacePlayingInfoFormatter$Deserialize @0x5aba198` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | state |
| 1 | trained_chara_id |
| 2 | daily_legend_race_record |
| 3 | new_flag |

读类型：int32, nested

## DailyLegendRaceRaceEntryRequest

`Gallop.MsgPack.Formatters.DailyLegendRaceRaceEntryRequestFormatter$Deserialize @0x5abbf58` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | daily_legend_race_id |
| 1 | trained_chara_id |

## DailyLegendRaceRaceEntryResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceRaceEntryResponseFormatter$Deserialize @0x5abd210` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## DailyLegendRaceRaceEntryResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceRaceEntryResponse_CommonResponseFormatter$Deserialize @0x5abded8` | 模式：? | key 数：0

## DailyLegendRaceRaceEntryTask

`Gallop.DailyLegendRaceRaceEntryTask$Deserialize @0x5abeccc` | 模式：? | key 数：0

## DailyLegendRaceRaceStartRequest

`Gallop.MsgPack.Formatters.DailyLegendRaceRaceStartRequestFormatter$Deserialize @0x5ac0880` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | running_style |
| 1 | is_short |

读类型：int32, nested, int64

## DailyLegendRaceRaceStartResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceRaceStartResponseFormatter$Deserialize @0x5ac1b38` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyLegendRaceRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceRaceStartResponse_CommonResponseFormatter$Deserialize @0x5ac2458` | 模式：Map | key 数：0

读类型：nested, int32

## DailyLegendRaceRaceStartTask

`Gallop.DailyLegendRaceRaceStartTask$Deserialize @0x5ac3100` | 模式：? | key 数：0

## DailyLegendRaceReflectItemEffectRequest

`Gallop.MsgPack.Formatters.DailyLegendRaceReflectItemEffectRequestFormatter$Deserialize @0x5ac4c94` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id_array |

读类型：nested, int64, int32

## DailyLegendRaceReflectItemEffectResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceReflectItemEffectResponseFormatter$Deserialize @0x5ac5fd8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyLegendRaceReflectItemEffectResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceReflectItemEffectResponse_CommonResponseFormatter$Deserialize @0x5ac6b10` | 模式：Map | key 数：0

读类型：int32, nested

## DailyLegendRaceReflectItemEffectTask

`Gallop.DailyLegendRaceReflectItemEffectTask$Deserialize @0x5ac78cc` | 模式：? | key 数：0

## DailyLegendRaceReplayCheckRequest

`Gallop.MsgPack.Formatters.DailyLegendRaceReplayCheckRequestFormatter$Deserialize @0x5ac9300` | 模式：Map | key 数：0

读类型：int64, nested, int32

## DailyLegendRaceReplayCheckResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceReplayCheckResponseFormatter$Deserialize @0x5aca540` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyLegendRaceReplayCheckResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceReplayCheckResponse_CommonResponseFormatter$Deserialize @0x5acb910` | 模式：? | key 数：2

## DailyLegendRaceReplayCheckTask

`Gallop.DailyLegendRaceReplayCheckTask$Deserialize @0x5accbc4` | 模式：? | key 数：2

## DailyLegendRaceResetRequest

`Gallop.MsgPack.Formatters.DailyLegendRaceResetRequestFormatter$Deserialize @0x5ace5f8` | 模式：? | key 数：0

## DailyLegendRaceResetResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceResetResponseFormatter$Deserialize @0x5acf838` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyLegendRaceResetResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyLegendRaceResetResponse_CommonResponseFormatter$Deserialize @0x5acff24` | 模式：Map | key 数：0

读类型：int32

## DailyLegendRaceResetTask

`Gallop.DailyLegendRaceResetTask$Deserialize @0x5ad0aa8` | 模式：? | key 数：0

## DailyLegendRaceResumeRequest

`Gallop.MsgPack.Formatters.DailyLegendRaceResumeRequestFormatter$Deserialize @0x5ad2438` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ChampionsFinalRaceStartTask

`Gallop.ChampionsFinalRaceStartTask$Deserialize @0x5ad4afc` | 模式：? | key 数：0

## ChampionsFinalRoundEndRequest

`Gallop.MsgPack.Formatters.ChampionsFinalRoundEndRequestFormatter$Deserialize @0x5ad65f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_present |

读类型：int32, nested, int64

## ChampionsFinalRoundEndResponse

`Gallop.MsgPack.Formatters.ChampionsFinalRoundEndResponseFormatter$Deserialize @0x5ad7878` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsFinalRoundEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsFinalRoundEndResponse_CommonResponseFormatter$Deserialize @0x5ad8238` | 模式：Map | key 数：0

读类型：nested, int32

## ChampionsFinalRoundEndTask

`Gallop.ChampionsFinalRoundEndTask$Deserialize @0x5ad8f6c` | 模式：? | key 数：0

## ChampionsGetNewsInfoRequest

`Gallop.MsgPack.Formatters.ChampionsGetNewsInfoRequestFormatter$Deserialize @0x5adaa60` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |

读类型：int32, nested, int64

## ChampionsGetNewsInfoResponse

`Gallop.MsgPack.Formatters.ChampionsGetNewsInfoResponseFormatter$Deserialize @0x5adbce8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## ChampionsGetNewsInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsGetNewsInfoResponse_CommonResponseFormatter$Deserialize @0x5adc8a0` | 模式：? | key 数：0

## ChampionsGetNewsInfoTask

`Gallop.ChampionsGetNewsInfoTask$Deserialize @0x5add71c` | 模式：? | key 数：0

## ChampionsGetNewsWinInfoRequest

`Gallop.MsgPack.Formatters.ChampionsGetNewsWinInfoRequestFormatter$Deserialize @0x5adf210` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |

读类型：int32, nested, int64

## ChampionsGetNewsWinInfoResponse

`Gallop.MsgPack.Formatters.ChampionsGetNewsWinInfoResponseFormatter$Deserialize @0x5ae0498` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsGetNewsWinInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsGetNewsWinInfoResponse_CommonResponseFormatter$Deserialize @0x5ae0d98` | 模式：Map | key 数：0

读类型：nested

## ChampionsGetNewsWinInfoTask

`Gallop.ChampionsGetNewsWinInfoTask$Deserialize @0x5ae1a7c` | 模式：? | key 数：0

## ChampionsGetRaceHistoryInfoRequest

`Gallop.MsgPack.Formatters.ChampionsGetRaceHistoryInfoRequestFormatter$Deserialize @0x5ae34b0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## ChampionsGetRaceHistoryInfoResponse

`Gallop.MsgPack.Formatters.ChampionsGetRaceHistoryInfoResponseFormatter$Deserialize @0x5ae46f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsGetRaceHistoryInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsGetRaceHistoryInfoResponse_CommonResponseFormatter$Deserialize @0x5ae4ff0` | 模式：Map | key 数：0

读类型：nested

## ChampionsGetRaceHistoryInfoTask

`Gallop.ChampionsGetRaceHistoryInfoTask$Deserialize @0x5ae5cd4` | 模式：? | key 数：0

## ChampionsGetRaceResultChartRequest

`Gallop.MsgPack.Formatters.ChampionsGetRaceResultChartRequestFormatter$Deserialize @0x5ae77c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_num |

读类型：int32, nested, int64

## ChampionsGetRaceResultChartResponse

`Gallop.MsgPack.Formatters.ChampionsGetRaceResultChartResponseFormatter$Deserialize @0x5ae8a50` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsGetRaceResultChartResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsGetRaceResultChartResponse_CommonResponseFormatter$Deserialize @0x5ae94b0` | 模式：Map | key 数：0

读类型：nested

## ChampionsGetRaceResultChartTask

`Gallop.ChampionsGetRaceResultChartTask$Deserialize @0x5aea26c` | 模式：? | key 数：0

## ChampionsGetRankingCharaInfoRequest

`Gallop.MsgPack.Formatters.ChampionsGetRankingCharaInfoRequestFormatter$Deserialize @0x5aebe20` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_viewer_id |
| 1 | team_member_id |

读类型：int64, nested, int32

## ChampionsGetRankingCharaInfoResponse

`Gallop.MsgPack.Formatters.ChampionsGetRankingCharaInfoResponseFormatter$Deserialize @0x5aed12c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## ChampionsGetRankingCharaInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.ChampionsGetRankingCharaInfoResponse_CommonResponseFormatter$Deserialize @0x5aed8c8` | 模式：Map | key 数：0

读类型：nested

## ChampionsGetRankingCharaInfoTask

`Gallop.ChampionsGetRankingCharaInfoTask$Deserialize @0x5aee4e0` | 模式：? | key 数：2

读类型：nested

## SingleModeSportFinishClawCraneResponse

`Gallop.MsgPack.Formatters.SingleModeSportFinishClawCraneResponseFormatter$Deserialize @0x5aeebf0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportFinishClawCraneResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportFinishClawCraneResponse_CommonResponseFormatter$Deserialize @0x5aef7c8` | 模式：Map | key 数：0

读类型：nested, int32, bool

## SingleModeSportFinishClawCraneTask

`Gallop.SingleModeSportFinishClawCraneTask$Deserialize @0x5af0708` | 模式：? | key 数：0

## SingleModeSportFinishRequest

`Gallop.MsgPack.Formatters.SingleModeSportFinishRequestFormatter$Deserialize @0x5af2390` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_force_delete |
| 1 | factor_lottery_id |
| 2 | current_turn |

读类型：int32, nested, int64

## SingleModeSportFinishResponse

`Gallop.MsgPack.Formatters.SingleModeSportFinishResponseFormatter$Deserialize @0x5af371c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportFinishResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportFinishResponse_CommonResponseFormatter$Deserialize @0x5af3eb8` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportFinishTask

`Gallop.SingleModeSportFinishTask$Deserialize @0x5af4ad0` | 模式：? | key 数：2

## SingleModeSportGainRank

`Gallop.MsgPack.Formatters.SingleModeSportGainRankFormatter$Deserialize @0x5af5080` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_id |
| 1 | gain_rank |

读类型：int32

## SingleModeSportGainSkillsRequest

`Gallop.MsgPack.Formatters.SingleModeSportGainSkillsRequestFormatter$Deserialize @0x5af6db4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | gain_skill_info_array |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeSportGainSkillsResponse

`Gallop.MsgPack.Formatters.SingleModeSportGainSkillsResponseFormatter$Deserialize @0x5af8144` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportGainSkillsResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportGainSkillsResponse_CommonResponseFormatter$Deserialize @0x5af8ba4` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportGainSkillsTask

`Gallop.SingleModeSportGainSkillsTask$Deserialize @0x5af9960` | 模式：? | key 数：0

## SingleModeSportGetChoiceRewardRequest

`Gallop.MsgPack.Formatters.SingleModeSportGetChoiceRewardRequestFormatter$Deserialize @0x5afb454` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |

读类型：int32, nested, int64

## SingleModeSportGetChoiceRewardResponse

`Gallop.MsgPack.Formatters.SingleModeSportGetChoiceRewardResponseFormatter$Deserialize @0x5afc6dc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportGetChoiceRewardResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportGetChoiceRewardResponse_CommonResponseFormatter$Deserialize @0x5afce78` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportGetChoiceRewardTask

`Gallop.SingleModeSportGetChoiceRewardTask$Deserialize @0x5afda90` | 模式：? | key 数：0

## SingleModeSportLoadRequest

`Gallop.MsgPack.Formatters.SingleModeSportLoadRequestFormatter$Deserialize @0x5aff4c4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeSportLoadResponse

`Gallop.MsgPack.Formatters.SingleModeSportLoadResponseFormatter$Deserialize @0x5b00704` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportLoadResponse_CommonResponseFormatter$Deserialize @0x5b01004` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportLoadTask

`Gallop.SingleModeSportLoadTask$Deserialize @0x5b01ce8` | 模式：? | key 数：0

## SingleModeSportMultiRaceReserveRequest

`Gallop.MsgPack.Formatters.SingleModeSportMultiRaceReserveRequestFormatter$Deserialize @0x5b0387c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | single_mode_multi_race_reserve_request_common |

读类型：nested, int64, int32

## SingleModeSportMultiRaceReserveResponse

`Gallop.MsgPack.Formatters.SingleModeSportMultiRaceReserveResponseFormatter$Deserialize @0x5b04bc0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeSportMultiRaceReserveResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeSportMultiRaceReserveResponse_CommonResponseFormatter$Deserialize @0x5b0535c` | 模式：Map | key 数：0

读类型：nested

## SingleModeSportMultiRaceReserveTask

`Gallop.SingleModeSportMultiRaceReserveTask$Deserialize @0x5b05f74` | 模式：? | key 数：0

## SingleModeSportRaceAnalyzeRequest

`Gallop.MsgPack.Formatters.SingleModeSportRaceAnalyzeRequestFormatter$Deserialize @0x5b07a84` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## DailyRaceRaceStartResponse

`Gallop.MsgPack.Formatters.DailyRaceRaceStartResponseFormatter$Deserialize @0x5b09d3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyRaceRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyRaceRaceStartResponse_CommonResponseFormatter$Deserialize @0x5b0a65c` | 模式：Map | key 数：0

读类型：nested, int32

## DailyRaceRaceStartTask

`Gallop.DailyRaceRaceStartTask$Deserialize @0x5b0b3ac` | 模式：? | key 数：0

## DailyRaceRecoveryTicketRequest

`Gallop.MsgPack.Formatters.DailyRaceRecoveryTicketRequestFormatter$Deserialize @0x5b0cea0` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | client_coin_num |

## DailyRaceRecoveryTicketResponse

`Gallop.MsgPack.Formatters.DailyRaceRecoveryTicketResponseFormatter$Deserialize @0x5b0e128` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## DailyRaceRecoveryTicketResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyRaceRecoveryTicketResponse_CommonResponseFormatter$Deserialize @0x5b0eae8` | 模式：? | key 数：2

## DailyRaceRecoveryTicketTask

`Gallop.DailyRaceRecoveryTicketTask$Deserialize @0x5b0f81c` | 模式：? | key 数：0

## DailyRaceReflectItemEffectRequest

`Gallop.MsgPack.Formatters.DailyRaceReflectItemEffectRequestFormatter$Deserialize @0x5b113b0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id_array |

读类型：nested, int64, int32

## DailyRaceReflectItemEffectResponse

`Gallop.MsgPack.Formatters.DailyRaceReflectItemEffectResponseFormatter$Deserialize @0x5b126f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyRaceReflectItemEffectResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyRaceReflectItemEffectResponse_CommonResponseFormatter$Deserialize @0x5b1322c` | 模式：Map | key 数：0

读类型：int32, nested

## DailyRaceReflectItemEffectTask

`Gallop.DailyRaceReflectItemEffectTask$Deserialize @0x5b13fe8` | 模式：? | key 数：0

## DailyRaceReplayCheckRequest

`Gallop.MsgPack.Formatters.DailyRaceReplayCheckRequestFormatter$Deserialize @0x5b15b7c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | race_result_array |

读类型：nested, int64, int32

## DailyRaceReplayCheckResponse

`Gallop.MsgPack.Formatters.DailyRaceReplayCheckResponseFormatter$Deserialize @0x5b16ec0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyRaceReplayCheckResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyRaceReplayCheckResponse_CommonResponseFormatter$Deserialize @0x5b18108` | 模式：Map | key 数：0

读类型：int32, nested

## DailyRaceReplayCheckTask

`Gallop.DailyRaceReplayCheckTask$Deserialize @0x5b192fc` | 模式：? | key 数：0

## DailyRaceResetRequest

`Gallop.MsgPack.Formatters.DailyRaceResetRequestFormatter$Deserialize @0x5b1ad30` | 模式：Map | key 数：0

读类型：int64, nested

## DailyRaceResetResponse

`Gallop.MsgPack.Formatters.DailyRaceResetResponseFormatter$Deserialize @0x5b1bf70` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## DailyRaceResetResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyRaceResetResponse_CommonResponseFormatter$Deserialize @0x5b1c65c` | 模式：? | key 数：0

## DailyRaceResetTask

`Gallop.DailyRaceResetTask$Deserialize @0x5b1d1e0` | 模式：? | key 数：0

## DailyRaceResumeRequest

`Gallop.MsgPack.Formatters.DailyRaceResumeRequestFormatter$Deserialize @0x5b1ec14` | 模式：? | key 数：0

## DailyRaceResumeResponse

`Gallop.MsgPack.Formatters.DailyRaceResumeResponseFormatter$Deserialize @0x5b1fe54` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DailyRaceResumeResponse_CommonResponse

`Gallop.MsgPack.Formatters.DailyRaceResumeResponse_CommonResponseFormatter$Deserialize @0x5b20d3c` | 模式：Map | key 数：0

读类型：nested, int32

## DailyRaceResumeTask

`Gallop.DailyRaceResumeTask$Deserialize @0x5b21c44` | 模式：? | key 数：0

## DailyRaceSkipRequest

`Gallop.MsgPack.Formatters.DailyRaceSkipRequestFormatter$Deserialize @0x5b239fc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | daily_race_id |
| 1 | trained_chara_id |
| 2 | race_skip_count |
| 3 | client_own_num |
| 4 | running_style |

读类型：int32, nested, int64

## SingleModeEventInfo

`Gallop.MsgPack.Formatters.SingleModeEventInfoFormatter$Deserialize @0x5b261e8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | chara_id |
| 2 | story_id |
| 3 | play_timing |
| 4 | event_contents_info |
| 5 | succession_event_info |
| 6 | minigame_result |

读类型：int32, nested

## SingleModeExecCommand

`Gallop.MsgPack.Formatters.SingleModeExecCommandFormatter$Deserialize @0x5b26d00` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | sub_id |
| 3 | command_num |

读类型：int32

## SingleModeExecCommandRequest

`Gallop.MsgPack.Formatters.SingleModeExecCommandRequestFormatter$Deserialize @0x5b28d48` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | command_type |
| 1 | command_id |
| 2 | command_group_id |
| 3 | select_id |
| 4 | current_turn |
| 5 | current_vital |

读类型：int32, nested, int64

## SingleModeExecCommandResponse

`Gallop.MsgPack.Formatters.SingleModeExecCommandResponseFormatter$Deserialize @0x5b2a114` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeExecCommandResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeExecCommandResponse_CommonResponseFormatter$Deserialize @0x5b2b23c` | 模式：? | key 数：0

## SingleModeExecCommandTask

`Gallop.SingleModeExecCommandTask$Deserialize @0x5b2c3d0` | 模式：? | key 数：0

## SingleModeFactorDecideCommon

`Gallop.MsgPack.Formatters.SingleModeFactorDecideCommonFormatter$Deserialize @0x5b2cba8` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_remain_num |
| 1 | lottery_count |
| 2 | select_lottery_id |
| 3 | factor_select_info_array |

## SingleModeFactorLotteryCommon

`Gallop.MsgPack.Formatters.SingleModeFactorLotteryCommonFormatter$Deserialize @0x5b2dc6c` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | tp_info |
| 1 | lottery_remain_num |
| 2 | lottery_count |
| 3 | select_lottery_id |
| 4 | factor_select_info_array |
| 5 | factor_relottery_info_array |
| 6 | next_lottery_info |
| 7 | coin_info |
| 8 | user_item |

## SingleModeFactorLotteryRequest

`Gallop.MsgPack.Formatters.SingleModeFactorLotteryRequestFormatter$Deserialize @0x5b30118` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |
| 1 | tp_info |
| 2 | use_tp |
| 3 | request_lottery_type |
| 4 | use_coin |

读类型：int32, nested

## SingleModeFactorLotteryResponse

`Gallop.MsgPack.Formatters.SingleModeFactorLotteryResponseFormatter$Deserialize @0x5b31538` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFactorLotteryResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFactorLotteryResponse_CommonResponseFormatter$Deserialize @0x5b31cd4` | 模式：Map | key 数：0

读类型：nested

## SingleModeFactorLotteryTask

`Gallop.SingleModeFactorLotteryTask$Deserialize @0x5b328ec` | 模式：? | key 数：0

## SingleModeFactorReloadRequest

`Gallop.MsgPack.Formatters.SingleModeFactorReloadRequestFormatter$Deserialize @0x5b349a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | lottery_count |

读类型：int32, nested, int64

## SingleModeFactorReloadResponse

`Gallop.MsgPack.Formatters.SingleModeFactorReloadResponseFormatter$Deserialize @0x5b35c30` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFactorReloadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFactorReloadResponse_CommonResponseFormatter$Deserialize @0x5b363cc` | 模式：Map | key 数：0

读类型：nested

## SingleModeFactorReloadTask

`Gallop.SingleModeFactorReloadTask$Deserialize @0x5b36fe4` | 模式：? | key 数：0

## SingleModeFactorRelotteryEndRequest

`Gallop.MsgPack.Formatters.SingleModeFactorRelotteryEndRequestFormatter$Deserialize @0x5b38a18` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeFactorRelotteryEndResponse

`Gallop.MsgPack.Formatters.SingleModeFactorRelotteryEndResponseFormatter$Deserialize @0x5b39c58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFactorRelotteryEndResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFactorRelotteryEndResponse_CommonResponseFormatter$Deserialize @0x5b3a248` | 模式：Map | key 数：0

## SingleModeFactorRelotteryEndTask

`Gallop.SingleModeFactorRelotteryEndTask$Deserialize @0x5b3ad70` | 模式：? | key 数：0

## SingleModeFactorReserchDataSet

`Gallop.MsgPack.Formatters.SingleModeFactorReserchDataSetFormatter$Deserialize @0x5b3b3e0` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | factor_research_gauge_info |
| 1 | is_boost |

## SingleModeFactorSelectCommon

`Gallop.MsgPack.Formatters.SingleModeFactorSelectCommonFormatter$Deserialize @0x5b3c168` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | rank_score |
| 1 | rank |
| 2 | lottery_remain_num |
| 3 | lottery_count |
| 4 | select_lottery_id |
| 5 | factor_select_info_array |
| 6 | factor_relottery_info_array |
| 7 | next_lottery_info |

## SingleModeFactorSelectRequest

`Gallop.MsgPack.Formatters.SingleModeFactorSelectRequestFormatter$Deserialize @0x5b3e2a8` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | current_turn |
| 1 | skill_id_array |
| 2 | gain_skill_upgrade_info_array |

## SingleModeFreeItemEffect

`Gallop.MsgPack.Formatters.SingleModeFreeItemEffectFormatter$Deserialize @0x5b40ac8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | use_id |
| 1 | item_id |
| 2 | effect_type |
| 3 | effect_value_1 |
| 4 | effect_value_2 |
| 5 | effect_value_3 |
| 6 | effect_value_4 |
| 7 | begin_turn |
| 8 | end_turn |

读类型：int32

## SingleModeFreeLoadRequest

`Gallop.MsgPack.Formatters.SingleModeFreeLoadRequestFormatter$Deserialize @0x5b427c4` | 模式：Map | key 数：0

读类型：int64, nested, int32

## SingleModeFreeLoadResponse

`Gallop.MsgPack.Formatters.SingleModeFreeLoadResponseFormatter$Deserialize @0x5b43a04` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeLoadResponse_CommonResponseFormatter$Deserialize @0x5b44304` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeLoadTask

`Gallop.SingleModeFreeLoadTask$Deserialize @0x5b44fe8` | 模式：? | key 数：0

## SingleModeFreeMultiItemExchange2Request

`Gallop.MsgPack.Formatters.SingleModeFreeMultiItemExchange2RequestFormatter$Deserialize @0x5b46c3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | exchange_item_info_array |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeFreeMultiItemExchange2Response

`Gallop.MsgPack.Formatters.SingleModeFreeMultiItemExchange2ResponseFormatter$Deserialize @0x5b47fcc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeMultiItemExchange2Response_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeMultiItemExchange2Response_CommonResponseFormatter$Deserialize @0x5b48a2c` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeMultiItemExchange2Task

`Gallop.SingleModeFreeMultiItemExchange2Task$Deserialize @0x5b497e8` | 模式：? | key 数：0

## SingleModeFreeMultiItemExchangeRequest

`Gallop.MsgPack.Formatters.SingleModeFreeMultiItemExchangeRequestFormatter$Deserialize @0x5b4b43c` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | exchange_item_info_array |
| 1 | current_turn |

## SingleModeFreeMultiItemExchangeResponse

`Gallop.MsgPack.Formatters.SingleModeFreeMultiItemExchangeResponseFormatter$Deserialize @0x5b4c7cc` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## SingleModeFreeMultiItemExchangeResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeMultiItemExchangeResponse_CommonResponseFormatter$Deserialize @0x5b4d22c` | 模式：? | key 数：2

## SingleModeFreeMultiItemExchangeTask

`Gallop.SingleModeFreeMultiItemExchangeTask$Deserialize @0x5b4dfe8` | 模式：? | key 数：0

## SingleModeFreeMultiItemUseRequest

`Gallop.MsgPack.Formatters.SingleModeFreeMultiItemUseRequestFormatter$Deserialize @0x5b4fc3c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | use_item_info_array |
| 1 | current_turn |

读类型：nested, int64, int32

## SingleModeFreeMultiItemUseResponse

`Gallop.MsgPack.Formatters.SingleModeFreeMultiItemUseResponseFormatter$Deserialize @0x5b50fcc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeMultiItemUseResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeMultiItemUseResponse_CommonResponseFormatter$Deserialize @0x5b51b84` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeMultiItemUseTask

`Gallop.SingleModeFreeMultiItemUseTask$Deserialize @0x5b52a00` | 模式：? | key 数：0

## SingleModeFreeMultiRaceReserveRequest

`Gallop.MsgPack.Formatters.SingleModeFreeMultiRaceReserveRequestFormatter$Deserialize @0x5b54594` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | single_mode_multi_race_reserve_request_common |

读类型：nested, int64, int32

## SingleModeFreeMultiRaceReserveResponse

`Gallop.MsgPack.Formatters.SingleModeFreeMultiRaceReserveResponseFormatter$Deserialize @0x5b558d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## SingleModeFreeMultiRaceReserveResponse_CommonResponse

`Gallop.MsgPack.Formatters.SingleModeFreeMultiRaceReserveResponse_CommonResponseFormatter$Deserialize @0x5b56074` | 模式：Map | key 数：0

读类型：nested

## SingleModeFreeMultiRaceReserveTask

`Gallop.SingleModeFreeMultiRaceReserveTask$Deserialize @0x5b56c8c` | 模式：? | key 数：2

## SingleModeFreePickUpItem

`Gallop.MsgPack.Formatters.SingleModeFreePickUpItemFormatter$Deserialize @0x5b575ec` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | shop_item_id |
| 1 | item_id |
| 2 | coin_num |
| 3 | original_coin_num |
| 4 | item_buy_num |
| 5 | limit_buy_count |
| 6 | limit_turn |

读类型：int32

## SingleModeFreeRaceAnalyzeRequest

`Gallop.MsgPack.Formatters.SingleModeFreeRaceAnalyzeRequestFormatter$Deserialize @0x5b59340` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | program_id |
| 1 | current_turn |

读类型：int32, nested, int64

## CircleUser

`Gallop.MsgPack.Formatters.CircleUserFormatter$Deserialize @0x5b5a940` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | circle_id |
| 2 | membership |
| 3 | join_time |
| 4 | penalty_end_time |
| 5 | item_request_end_time |

读类型：int64, nested, int32

## CircleUserGetProfileCardInfoRequest

`Gallop.MsgPack.Formatters.CircleUserGetProfileCardInfoRequestFormatter$Deserialize @0x5b5c6e0` | 模式：? | key 数：0

## CircleUserGetProfileCardInfoResponse

`Gallop.MsgPack.Formatters.CircleUserGetProfileCardInfoResponseFormatter$Deserialize @0x5b5d920` | 模式：? | key 数：2

| key | 字段名 |
|---|---|
| 0 | data |

## CircleUserGetProfileCardInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserGetProfileCardInfoResponse_CommonResponseFormatter$Deserialize @0x5b5e0bc` | 模式：? | key 数：0

## CircleUserGetProfileCardInfoTask

`Gallop.CircleUserGetProfileCardInfoTask$Deserialize @0x5b5ecd4` | 模式：? | key 数：0

## CircleUserGetProfileRequest

`Gallop.MsgPack.Formatters.CircleUserGetProfileRequestFormatter$Deserialize @0x5b60708` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CircleUserGetProfileResponse

`Gallop.MsgPack.Formatters.CircleUserGetProfileResponseFormatter$Deserialize @0x5b61948` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserGetProfileResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserGetProfileResponse_CommonResponseFormatter$Deserialize @0x5b625d8` | 模式：Map | key 数：0

读类型：nested, int32

## CircleUserGetProfileTask

`Gallop.CircleUserGetProfileTask$Deserialize @0x5b63468` | 模式：? | key 数：0

## CircleUserKickRequest

`Gallop.MsgPack.Formatters.CircleUserKickRequestFormatter$Deserialize @0x5b64f5c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_viewer_id |

读类型：int64, nested, int32

## CircleUserKickResponse

`Gallop.MsgPack.Formatters.CircleUserKickResponseFormatter$Deserialize @0x5b66214` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserKickResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserKickResponse_CommonResponseFormatter$Deserialize @0x5b66804` | 模式：Map | key 数：0

## CircleUserKickTask

`Gallop.CircleUserKickTask$Deserialize @0x5b6732c` | 模式：? | key 数：0

## CircleUserLeaveRequest

`Gallop.MsgPack.Formatters.CircleUserLeaveRequestFormatter$Deserialize @0x5b68d60` | 模式：Map | key 数：0

读类型：int64, nested, int32

## CircleUserLeaveResponse

`Gallop.MsgPack.Formatters.CircleUserLeaveResponseFormatter$Deserialize @0x5b69fa0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserLeaveResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserLeaveResponse_CommonResponseFormatter$Deserialize @0x5b6a73c` | 模式：Map | key 数：0

读类型：nested

## CircleUserLeaveTask

`Gallop.CircleUserLeaveTask$Deserialize @0x5b6b354` | 模式：? | key 数：0

## CircleUserScoutRequest

`Gallop.MsgPack.Formatters.CircleUserScoutRequestFormatter$Deserialize @0x5b6ce48` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_viewer_id |

读类型：int64, nested, int32

## CircleUserScoutResponse

`Gallop.MsgPack.Formatters.CircleUserScoutResponseFormatter$Deserialize @0x5b6e100` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserScoutResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserScoutResponse_CommonResponseFormatter$Deserialize @0x5b6e7ec` | 模式：Map | key 数：0

读类型：int32, bool

## CircleUserScoutTask

`Gallop.CircleUserScoutTask$Deserialize @0x5b6f3cc` | 模式：? | key 数：0

## CircleUserSetProfileCardInfoRequest

`Gallop.MsgPack.Formatters.CircleUserSetProfileCardInfoRequestFormatter$Deserialize @0x5b70f60` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | profile_card_info |

读类型：nested, int64, int32

## CircleUserSetProfileCardInfoResponse

`Gallop.MsgPack.Formatters.CircleUserSetProfileCardInfoResponseFormatter$Deserialize @0x5b722a4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## CircleUserSetProfileCardInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.CircleUserSetProfileCardInfoResponse_CommonResponseFormatter$Deserialize @0x5b72894` | 模式：Map | key 数：0

## CircleUserSetProfileCardInfoTask

`Gallop.CircleUserSetProfileCardInfoTask$Deserialize @0x5b733bc` | 模式：? | key 数：0

## CircleUserSetProfileRequest

`Gallop.MsgPack.Formatters.CircleUserSetProfileRequestFormatter$Deserialize @0x5b750d8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | bg_id |
| 2 | recruit_comment |
| 3 | dress_id |

读类型：int32, nested, int64

## RoomMatchEnterWaitingRoomResponse

`Gallop.MsgPack.Formatters.RoomMatchEnterWaitingRoomResponseFormatter$Deserialize @0x5b774c8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchEnterWaitingRoomResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchEnterWaitingRoomResponse_CommonResponseFormatter$Deserialize @0x5b77e88` | 模式：Map | key 数：0

读类型：nested, int32

## RoomMatchEnterWaitingRoomTask

`Gallop.RoomMatchEnterWaitingRoomTask$Deserialize @0x5b78c64` | 模式：? | key 数：2

## RoomMatchEntryChara

`Gallop.MsgPack.Formatters.RoomMatchEntryCharaFormatter$Deserialize @0x5b792d4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | trained_chara_id |
| 1 | running_style |
| 2 | member_id |

读类型：int32

## RoomMatchEntryRoomRequest

`Gallop.MsgPack.Formatters.RoomMatchEntryRoomRequestFormatter$Deserialize @0x5b7b060` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |
| 1 | entry_chara_array |

## RoomMatchEntryRoomResponse

`Gallop.MsgPack.Formatters.RoomMatchEntryRoomResponseFormatter$Deserialize @0x5b7c3b4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchEntryRoomResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchEntryRoomResponse_CommonResponseFormatter$Deserialize @0x5b7ccb4` | 模式：Map | key 数：0

读类型：nested

## RoomMatchEntryRoomTask

`Gallop.RoomMatchEntryRoomTask$Deserialize @0x5b7d998` | 模式：? | key 数：0

## RoomMatchForceRaceStartRequest

`Gallop.MsgPack.Formatters.RoomMatchForceRaceStartRequestFormatter$Deserialize @0x5b7f48c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |

读类型：int32, nested, int64

## RoomMatchForceRaceStartResponse

`Gallop.MsgPack.Formatters.RoomMatchForceRaceStartResponseFormatter$Deserialize @0x5b80714` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchForceRaceStartResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchForceRaceStartResponse_CommonResponseFormatter$Deserialize @0x5b80eb0` | 模式：Map | key 数：0

读类型：nested

## RoomMatchForceRaceStartTask

`Gallop.RoomMatchForceRaceStartTask$Deserialize @0x5b81ac8` | 模式：? | key 数：0

## RoomMatchGetEntryRoomListRequest

`Gallop.MsgPack.Formatters.RoomMatchGetEntryRoomListRequestFormatter$Deserialize @0x5b834fc` | 模式：Map | key 数：0

读类型：int64, nested, int32

## RoomMatchGetEntryRoomListResponse

`Gallop.MsgPack.Formatters.RoomMatchGetEntryRoomListResponseFormatter$Deserialize @0x5b8473c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchGetEntryRoomListResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchGetEntryRoomListResponse_CommonResponseFormatter$Deserialize @0x5b8503c` | 模式：Map | key 数：0

读类型：nested

## RoomMatchGetEntryRoomListTask

`Gallop.RoomMatchGetEntryRoomListTask$Deserialize @0x5b85d20` | 模式：? | key 数：0

## RoomMatchGetFriendListRequest

`Gallop.MsgPack.Formatters.RoomMatchGetFriendListRequestFormatter$Deserialize @0x5b87814` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | room_id |

读类型：int32, nested, int64

## RoomMatchGetFriendListResponse

`Gallop.MsgPack.Formatters.RoomMatchGetFriendListResponseFormatter$Deserialize @0x5b88a9c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## RoomMatchGetFriendListResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchGetFriendListResponse_CommonResponseFormatter$Deserialize @0x5b89238` | 模式：Map | key 数：0

读类型：nested

## RoomMatchGetFriendListTask

`Gallop.RoomMatchGetFriendListTask$Deserialize @0x5b89e50` | 模式：? | key 数：0

## RoomMatchGetSavedRaceResultListRequest

`Gallop.MsgPack.Formatters.RoomMatchGetSavedRaceResultListRequestFormatter$Deserialize @0x5b8b884` | 模式：? | key 数：2

## RoomMatchGetSavedRaceResultListResponse

`Gallop.MsgPack.Formatters.RoomMatchGetSavedRaceResultListResponseFormatter$Deserialize @0x5b8cac4` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## RoomMatchGetSavedRaceResultListResponse_CommonResponse

`Gallop.MsgPack.Formatters.RoomMatchGetSavedRaceResultListResponse_CommonResponseFormatter$Deserialize @0x5b8d3c4` | 模式：? | key 数：0

## RoomMatchGetSavedRaceResultListTask

`Gallop.RoomMatchGetSavedRaceResultListTask$Deserialize @0x5b8e0a8` | 模式：? | key 数：0

## RoomMatchGetSavedRaceResultRequest

`Gallop.MsgPack.Formatters.RoomMatchGetSavedRaceResultRequestFormatter$Deserialize @0x5b8fbb8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | saved_room_id |
| 1 | register_id |

读类型：int32, nested, int64, uint64

## RoomMatchGetSavedRaceResultResponse

`Gallop.MsgPack.Formatters.RoomMatchGetSavedRaceResultResponseFormatter$Deserialize @0x5b90e88` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceDeletePartnerRequest

`Gallop.MsgPack.Formatters.PracticeRaceDeletePartnerRequestFormatter$Deserialize @0x5b93c14` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_trained_chara_id_array |

读类型：nested, int64, int32

## PracticeRaceDeletePartnerResponse

`Gallop.MsgPack.Formatters.PracticeRaceDeletePartnerResponseFormatter$Deserialize @0x5b94f58` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceDeletePartnerResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceDeletePartnerResponse_CommonResponseFormatter$Deserialize @0x5b956f4` | 模式：Map | key 数：0

读类型：nested

## PracticeRaceDeletePartnerTask

`Gallop.PracticeRaceDeletePartnerTask$Deserialize @0x5b9630c` | 模式：? | key 数：0

## PracticeRaceDeleteRaceRequest

`Gallop.MsgPack.Formatters.PracticeRaceDeleteRaceRequestFormatter$Deserialize @0x5b97e00` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | practice_race_id |

读类型：int32, nested, int64

## PracticeRaceDeleteRaceResponse

`Gallop.MsgPack.Formatters.PracticeRaceDeleteRaceResponseFormatter$Deserialize @0x5b99088` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceDeleteRaceResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceDeleteRaceResponse_CommonResponseFormatter$Deserialize @0x5b99774` | 模式：Map | key 数：0

读类型：int32

## PracticeRaceDeleteRaceTask

`Gallop.PracticeRaceDeleteRaceTask$Deserialize @0x5b9a2f8` | 模式：? | key 数：2

## PracticeRaceEntryChara

`Gallop.MsgPack.Formatters.PracticeRaceEntryCharaFormatter$Deserialize @0x5b9aa20` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | viewer_id |
| 1 | trained_chara_id |
| 2 | running_style |
| 3 | entry_id |

读类型：int64, int32

## PracticeRaceEntryInfo

`Gallop.MsgPack.Formatters.PracticeRaceEntryInfoFormatter$Deserialize @0x5b9b150` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | entry_id |
| 1 | frame_order |

## PracticeRaceGetFollowUserDataRequest

`Gallop.MsgPack.Formatters.PracticeRaceGetFollowUserDataRequestFormatter$Deserialize @0x5b9cc64` | 模式：? | key 数：2

## PracticeRaceGetFollowUserDataResponse

`Gallop.MsgPack.Formatters.PracticeRaceGetFollowUserDataResponseFormatter$Deserialize @0x5b9dea4` | 模式：? | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## PracticeRaceGetFollowUserDataResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceGetFollowUserDataResponse_CommonResponseFormatter$Deserialize @0x5b9e7a4` | 模式：? | key 数：0

## PracticeRaceGetFollowUserDataTask

`Gallop.PracticeRaceGetFollowUserDataTask$Deserialize @0x5b9f488` | 模式：? | key 数：0

## PracticeRaceGetPartnerIdRequest

`Gallop.MsgPack.Formatters.PracticeRaceGetPartnerIdRequestFormatter$Deserialize @0x5ba0f7c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | target_trained_chara_id |

读类型：int32, nested, int64

## PracticeRaceGetPartnerIdResponse

`Gallop.MsgPack.Formatters.PracticeRaceGetPartnerIdResponseFormatter$Deserialize @0x5ba2204` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceGetPartnerIdResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceGetPartnerIdResponse_CommonResponseFormatter$Deserialize @0x5ba2d54` | 模式：Map | key 数：0

读类型：int32, nested

## PracticeRaceGetPartnerIdTask

`Gallop.PracticeRaceGetPartnerIdTask$Deserialize @0x5ba3ac4` | 模式：? | key 数：0

## PracticeRaceGetPartnerInfoRequest

`Gallop.MsgPack.Formatters.PracticeRaceGetPartnerInfoRequestFormatter$Deserialize @0x5ba56f0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | partner_id |
| 1 | register_time |

读类型：int32, nested, int64

## PracticeRaceGetPartnerInfoResponse

`Gallop.MsgPack.Formatters.PracticeRaceGetPartnerInfoResponseFormatter$Deserialize @0x5ba6a2c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceGetPartnerInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceGetPartnerInfoResponse_CommonResponseFormatter$Deserialize @0x5ba732c` | 模式：Map | key 数：0

读类型：nested

## PracticeRaceGetPartnerInfoTask

`Gallop.PracticeRaceGetPartnerInfoTask$Deserialize @0x5ba8010` | 模式：? | key 数：0

## PracticeRaceGetPresetArrayRequest

`Gallop.MsgPack.Formatters.PracticeRaceGetPresetArrayRequestFormatter$Deserialize @0x5ba9a44` | 模式：Map | key 数：0

读类型：int64, nested, int32

## PracticeRaceGetPresetArrayResponse

`Gallop.MsgPack.Formatters.PracticeRaceGetPresetArrayResponseFormatter$Deserialize @0x5baac84` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PracticeRaceGetPresetArrayResponse_CommonResponse

`Gallop.MsgPack.Formatters.PracticeRaceGetPresetArrayResponse_CommonResponseFormatter$Deserialize @0x5bab420` | 模式：? | key 数：0

## PracticeRaceGetPresetArrayTask

`Gallop.PracticeRaceGetPresetArrayTask$Deserialize @0x5bac038` | 模式：? | key 数：0

## DebugRaceSimulateRequest

`Gallop.MsgPack.Formatters.DebugRaceSimulateRequestFormatter$Deserialize @0x5baf990` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | simulator_version |
| 1 | simulate_resource_version |
| 2 | race_instance_id |
| 3 | random_seed |
| 4 | season |
| 5 | weather |
| 6 | ground_condition |
| 7 | race_horse_data |
| 8 | race_type |
| 9 | self_evaluate |
| 10 | opponent_evaluate |
| 11 | score_calc_team_id |
| 12 | win_count |
| 13 | support_card_bonus |
| 14 | challenge_match_difficulty |
| 15 | challenge_match_retry_count |
| 16 | unlock_flags |
| 17 | is_record_interval_simulate |

读类型：nested, int32

## DebugRaceSimulateResponse

`Gallop.MsgPack.Formatters.DebugRaceSimulateResponseFormatter$Deserialize @0x5bb1230` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugRaceSimulateResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugRaceSimulateResponse_CommonResponseFormatter$Deserialize @0x5bb1c90` | 模式：Map | key 数：0

读类型：nested

## DebugRaceSimulateTask

`Gallop.DebugRaceSimulateTask$Deserialize @0x5bb2a4c` | 模式：? | key 数：0

## DebugSetMaxSupportCardRequest

`Gallop.MsgPack.Formatters.DebugSetMaxSupportCardRequestFormatter$Deserialize @0x5bb4540` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_max |

读类型：int32, nested, int64

## DebugSetMaxSupportCardResponse

`Gallop.MsgPack.Formatters.DebugSetMaxSupportCardResponseFormatter$Deserialize @0x5bb5858` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugSetMaxSupportCardResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugSetMaxSupportCardResponse_CommonResponseFormatter$Deserialize @0x5bb5e48` | 模式：Map | key 数：0

## DebugSetMaxSupportCardTask

`Gallop.DebugSetMaxSupportCardTask$Deserialize @0x5bb6970` | 模式：? | key 数：0

## DebugSetMaxUserCardRequest

`Gallop.MsgPack.Formatters.DebugSetMaxUserCardRequestFormatter$Deserialize @0x5bb8464` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | is_max |

读类型：int32, nested, int64

## DebugSetMaxUserCardResponse

`Gallop.MsgPack.Formatters.DebugSetMaxUserCardResponseFormatter$Deserialize @0x5bb977c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugSetMaxUserCardResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugSetMaxUserCardResponse_CommonResponseFormatter$Deserialize @0x5bb9d6c` | 模式：Map | key 数：0

## DebugSetMaxUserCardTask

`Gallop.DebugSetMaxUserCardTask$Deserialize @0x5bba894` | 模式：? | key 数：0

## DebugSetParamMaxAllRequest

`Gallop.MsgPack.Formatters.DebugSetParamMaxAllRequestFormatter$Deserialize @0x5bbc2c8` | 模式：Map | key 数：0

读类型：int64, nested, int32

## DebugSetParamMaxAllResponse

`Gallop.MsgPack.Formatters.DebugSetParamMaxAllResponseFormatter$Deserialize @0x5bbd508` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugSetParamMaxAllResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugSetParamMaxAllResponse_CommonResponseFormatter$Deserialize @0x5bbdaf8` | 模式：Map | key 数：0

## DebugSetParamMaxAllTask

`Gallop.DebugSetParamMaxAllTask$Deserialize @0x5bbe620` | 模式：? | key 数：0

## DebugSetTrainedParamRequest

`Gallop.MsgPack.Formatters.DebugSetTrainedParamRequestFormatter$Deserialize @0x5bc0114` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | param_id |

读类型：int32, nested, int64

## DebugSetTrainedParamResponse

`Gallop.MsgPack.Formatters.DebugSetTrainedParamResponseFormatter$Deserialize @0x5bc139c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugSetTrainedParamResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugSetTrainedParamResponse_CommonResponseFormatter$Deserialize @0x5bc198c` | 模式：Map | key 数：0

## DebugSetTrainedParamTask

`Gallop.DebugSetTrainedParamTask$Deserialize @0x5bc24b4` | 模式：? | key 数：0

## DebugSingleModeStoryDirectRequest

`Gallop.MsgPack.Formatters.DebugSingleModeStoryDirectRequestFormatter$Deserialize @0x5bc413c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_contents_id |
| 1 | card_id |
| 2 | choice_number |

读类型：int32, nested, int64

## DebugSingleModeStoryDirectResponse

`Gallop.MsgPack.Formatters.DebugSingleModeStoryDirectResponseFormatter$Deserialize @0x5bc5484` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugSingleModeStoryDirectResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugSingleModeStoryDirectResponse_CommonResponseFormatter$Deserialize @0x5bc5d84` | 模式：Map | key 数：0

读类型：nested

## DebugSingleModeStoryDirectTask

`Gallop.DebugSingleModeStoryDirectTask$Deserialize @0x5bc6a68` | 模式：? | key 数：0

## UserItem

`Gallop.MsgPack.Formatters.UserItemFormatter$Deserialize @0x5bc8018` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | item_id |
| 1 | number |

读类型：int32

## UserLoadRealFanfareRequest

`Gallop.MsgPack.Formatters.UserLoadRealFanfareRequestFormatter$Deserialize @0x5bc9b2c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## UserLoadRealFanfareResponse

`Gallop.MsgPack.Formatters.UserLoadRealFanfareResponseFormatter$Deserialize @0x5bcad6c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## UserLoadRealFanfareResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserLoadRealFanfareResponse_CommonResponseFormatter$Deserialize @0x5bcb35c` | 模式：Map | key 数：0

## UserLoadRealFanfareTask

`Gallop.UserLoadRealFanfareTask$Deserialize @0x5bcbe84` | 模式：? | key 数：2

## UserMission

`Gallop.MsgPack.Formatters.UserMissionFormatter$Deserialize @0x5bcc4f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | mission_id |
| 1 | mission_status |
| 2 | exec_count |

读类型：int32

## UserMusic

`Gallop.MsgPack.Formatters.UserMusicFormatter$Deserialize @0x5bccc8c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | music_id |
| 1 | acquisition_time |

读类型：int32, nested

## UserNoticeData

`Gallop.MsgPack.Formatters.UserNoticeDataFormatter$Deserialize @0x5bcd66c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | event_id |
| 1 | notice_title |
| 2 | notice_text |
| 3 | button_type |

读类型：int32, nested

## UserProfileCardInfo

`Gallop.MsgPack.Formatters.UserProfileCardInfoFormatter$Deserialize @0x5bcea38` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | chara_id |
| 1 | dress_id |
| 2 | bg_id |
| 3 | card_bg_id |
| 4 | theme_id |
| 5 | support_card_id |
| 6 | illustration_type |
| 7 | comment |
| 8 | is_trainer_info_aligned_right |
| 9 | show_back_side |
| 10 | show_trainer_id |
| 11 | image_offset_x |
| 12 | image_offset_y |
| 13 | image_rotate |
| 14 | image_scale |
| 15 | image_file_hash |

读类型：int32, nested

## UserResetAllCardDressRequest

`Gallop.MsgPack.Formatters.UserResetAllCardDressRequestFormatter$Deserialize @0x5bd0ad8` | 模式：Map | key 数：0

读类型：int64, nested, int32

## UserResetAllCardDressResponse

`Gallop.MsgPack.Formatters.UserResetAllCardDressResponseFormatter$Deserialize @0x5bd1d18` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UserResetAllCardDressResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserResetAllCardDressResponse_CommonResponseFormatter$Deserialize @0x5bd2308` | 模式：Map | key 数：0

## UserResetAllCardDressTask

`Gallop.UserResetAllCardDressTask$Deserialize @0x5bd2e30` | 模式：? | key 数：0

## UserResetCardDressRequest

`Gallop.MsgPack.Formatters.UserResetCardDressRequestFormatter$Deserialize @0x5bd4924` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | card_id |

读类型：int32, nested, int64

## UserResetCardDressResponse

`Gallop.MsgPack.Formatters.UserResetCardDressResponseFormatter$Deserialize @0x5bd5bac` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UserResetCardDressResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserResetCardDressResponse_CommonResponseFormatter$Deserialize @0x5bd619c` | 模式：Map | key 数：0

## UserResetCardDressTask

`Gallop.UserResetCardDressTask$Deserialize @0x5bd6cc4` | 模式：? | key 数：0

## UserSetBirthDayRequest

`Gallop.MsgPack.Formatters.UserSetBirthDayRequestFormatter$Deserialize @0x5bd8830` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | birth_day |

读类型：nested, int64, int32

## UserSetBirthDayResponse

`Gallop.MsgPack.Formatters.UserSetBirthDayResponseFormatter$Deserialize @0x5bd9b5c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UserSetBirthDayResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserSetBirthDayResponse_CommonResponseFormatter$Deserialize @0x5bda2f8` | 模式：Map | key 数：0

读类型：nested

## UserSetBirthDayTask

`Gallop.UserSetBirthDayTask$Deserialize @0x5bdaf10` | 模式：? | key 数：0

## UserSetProfileCardInfoRequest

`Gallop.MsgPack.Formatters.UserSetProfileCardInfoRequestFormatter$Deserialize @0x5bdce30` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | profile_card_info |
| 1 | image_file |
| 2 | trained_chara_id |
| 3 | support_card_id |
| 4 | honor_id |

读类型：nested, int32

## UserSetProfileCardInfoResponse

`Gallop.MsgPack.Formatters.UserSetProfileCardInfoResponseFormatter$Deserialize @0x5bde2a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## UserSetProfileCardInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.UserSetProfileCardInfoResponse_CommonResponseFormatter$Deserialize @0x5bdea44` | 模式：Map | key 数：0

读类型：nested

## UserSetProfileCardInfoTask

`Gallop.UserSetProfileCardInfoTask$Deserialize @0x5bdf65c` | 模式：? | key 数：2

## UserSupportCardAtFriend

`Gallop.MsgPack.Formatters.UserSupportCardAtFriendFormatter$Deserialize @0x5bdfcd4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | support_card_id |
| 1 | exp |
| 2 | limit_break_count |

读类型：int32

## UserSupportCardDeckForUpdateParty

`Gallop.MsgPack.Formatters.UserSupportCardDeckForUpdatePartyFormatter$Deserialize @0x5be067c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | deck_id |
| 1 | support_card_id_array |
| 2 | auto_deck_flag |
| 3 | campaign_rental_support_card_id_array |

读类型：int32, nested

## UserSupportCardDeck

`Gallop.MsgPack.Formatters.UserSupportCardDeckFormatter$Deserialize @0x5be11f4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | deck_id |
| 1 | name |
| 2 | support_card_id_array |
| 3 | campaign_rental_support_card_id_array |

读类型：int32, nested

## DebugAddAllMusicResponse

`Gallop.MsgPack.Formatters.DebugAddAllMusicResponseFormatter$Deserialize @0x5be2c10` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugAddAllMusicResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugAddAllMusicResponse_CommonResponseFormatter$Deserialize @0x5be3200` | 模式：Map | key 数：0

## DebugAddAllMusicTask

`Gallop.DebugAddAllMusicTask$Deserialize @0x5be3dd0` | 模式：? | key 数：0

## DebugAddTrainedCharaRandomRequest

`Gallop.MsgPack.Formatters.DebugAddTrainedCharaRandomRequestFormatter$Deserialize @0x5be5804` | 模式：Map | key 数：0

读类型：int64, nested, int32

## DebugAddTrainedCharaRandomResponse

`Gallop.MsgPack.Formatters.DebugAddTrainedCharaRandomResponseFormatter$Deserialize @0x5be6a44` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugAddTrainedCharaRandomResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugAddTrainedCharaRandomResponse_CommonResponseFormatter$Deserialize @0x5be7034` | 模式：Map | key 数：0

## DebugAddTrainedCharaRandomTask

`Gallop.DebugAddTrainedCharaRandomTask$Deserialize @0x5be7b5c` | 模式：? | key 数：0

## DebugAddTrophyRequest

`Gallop.MsgPack.Formatters.DebugAddTrophyRequestFormatter$Deserialize @0x5be9590` | 模式：Map | key 数：0

读类型：int64, nested, int32

## DebugAddTrophyResponse

`Gallop.MsgPack.Formatters.DebugAddTrophyResponseFormatter$Deserialize @0x5bea7d0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugAddTrophyResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugAddTrophyResponse_CommonResponseFormatter$Deserialize @0x5beadc0` | 模式：Map | key 数：0

## DebugAddTrophyTask

`Gallop.DebugAddTrophyTask$Deserialize @0x5beb8e8` | 模式：? | key 数：0

## DebugBUMASignupRequest

`Gallop.MsgPack.Formatters.DebugBUMASignupRequestFormatter$Deserialize @0x5bed810` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | buma_uid |
| 1 | buma_access_token |
| 2 | buma_sdk_udid |
| 3 | buma_login_type |

读类型：nested, int64

## DebugBUMASignupResponse

`Gallop.MsgPack.Formatters.DebugBUMASignupResponseFormatter$Deserialize @0x5beed14` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

## DebugBUMASignupResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugBUMASignupResponse_CommonResponseFormatter$Deserialize @0x5bef574` | 模式：Map | key 数：0

读类型：int32, nested

## DebugBUMASignupTask

`Gallop.DebugBUMASignupTask$Deserialize @0x5bf01d0` | 模式：? | key 数：0

## DebugClearOpRaceRequest

`Gallop.MsgPack.Formatters.DebugClearOpRaceRequestFormatter$Deserialize @0x5bf1d9c` | 模式：Map | key 数：0

读类型：int64, nested, int32

## DebugClearOpRaceResponse

`Gallop.MsgPack.Formatters.DebugClearOpRaceResponseFormatter$Deserialize @0x5bf2fdc` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugClearOpRaceResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugClearOpRaceResponse_CommonResponseFormatter$Deserialize @0x5bf35cc` | 模式：Map | key 数：0

## DebugClearOpRaceTask

`Gallop.DebugClearOpRaceTask$Deserialize @0x5bf40f4` | 模式：? | key 数：0

## DebugRaceInfoLoadRequest

`Gallop.MsgPack.Formatters.DebugRaceInfoLoadRequestFormatter$Deserialize @0x5bf5b28` | 模式：Map | key 数：0

读类型：int64, nested, int32

## DebugRaceInfoLoadResponse

`Gallop.MsgPack.Formatters.DebugRaceInfoLoadResponseFormatter$Deserialize @0x5bf6d68` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugRaceInfoLoadResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugRaceInfoLoadResponse_CommonResponseFormatter$Deserialize @0x5bf7504` | 模式：Map | key 数：0

读类型：nested

## DebugRaceInfoLoadTask

`Gallop.DebugRaceInfoLoadTask$Deserialize @0x5bf811c` | 模式：? | key 数：0

## DebugRaceSimulateDirectRequest

`Gallop.MsgPack.Formatters.DebugRaceSimulateDirectRequestFormatter$Deserialize @0x5bf9f0c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | simulator_version |
| 1 | simulate_resource_version |
| 2 | simulate_data |

读类型：nested, int64, int32

## DebugRaceSimulateDirectResponse

`Gallop.MsgPack.Formatters.DebugRaceSimulateDirectResponseFormatter$Deserialize @0x5bfb35c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## DebugRaceSimulateDirectResponse_CommonResponse

`Gallop.MsgPack.Formatters.DebugRaceSimulateDirectResponse_CommonResponseFormatter$Deserialize @0x5bfbc5c` | 模式：Map | key 数：0

读类型：nested

## DebugRaceSimulateDirectTask

`Gallop.DebugRaceSimulateDirectTask$Deserialize @0x5bfc940` | 模式：? | key 数：2

## PaymentDummyFinishParam

`Gallop.MsgPack.Formatters.PaymentDummyFinishParamFormatter$Deserialize @0x5bfd4a0` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | agegroup |
| 1 | signature |
| 2 | original_receipt |
| 3 | currency_code |
| 4 | price |
| 5 | purchase_id |

读类型：int32, nested

## PaymentDummyRequest

`Gallop.MsgPack.Formatters.PaymentDummyRequestFormatter$Deserialize @0x5bff490` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | payment |

读类型：nested, int64, int32

## PaymentDummyResponse

`Gallop.MsgPack.Formatters.PaymentDummyResponseFormatter$Deserialize @0x5c007d4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PaymentDummyResponse_CommonResponse

`Gallop.MsgPack.Formatters.PaymentDummyResponse_CommonResponseFormatter$Deserialize @0x5c01c1c` | 模式：Map | key 数：0

读类型：int32, nested

## PaymentDummyTask

`Gallop.PaymentDummyTask$Deserialize @0x5c02f0c` | 模式：? | key 数：2

## PaymentFinishParam

`Gallop.MsgPack.Formatters.PaymentFinishParamFormatter$Deserialize @0x5c03c64` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | agegroup |
| 1 | signature |
| 2 | original_receipt |
| 3 | currency_code |
| 4 | price |
| 5 | purchase_id |
| 6 | product_id |
| 7 | dmm_point_balance |

读类型：int32, nested

## PaymentFinishRequest

`Gallop.MsgPack.Formatters.PaymentFinishRequestFormatter$Deserialize @0x5c05d20` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | payment |

读类型：nested, int64, int32

## PaymentFinishResponse

`Gallop.MsgPack.Formatters.PaymentFinishResponseFormatter$Deserialize @0x5c07064` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PaymentFinishResponse_CommonResponse

`Gallop.MsgPack.Formatters.PaymentFinishResponse_CommonResponseFormatter$Deserialize @0x5c084ac` | 模式：Map | key 数：0

读类型：int32, nested

## PaymentFinishTask

`Gallop.PaymentFinishTask$Deserialize @0x5c0979c` | 模式：? | key 数：0

## PaymentGetCoinBreakDownInfoRequest

`Gallop.MsgPack.Formatters.PaymentGetCoinBreakDownInfoRequestFormatter$Deserialize @0x5c0b1d0` | 模式：Map | key 数：0

读类型：int64, nested, int32

## PaymentGetCoinBreakDownInfoResponse

`Gallop.MsgPack.Formatters.PaymentGetCoinBreakDownInfoResponseFormatter$Deserialize @0x5c0c410` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PaymentGetCoinBreakDownInfoResponse_CommonResponse

`Gallop.MsgPack.Formatters.PaymentGetCoinBreakDownInfoResponse_CommonResponseFormatter$Deserialize @0x5c0cbac` | 模式：Map | key 数：0

读类型：nested

## PaymentGetCoinBreakDownInfoTask

`Gallop.PaymentGetCoinBreakDownInfoTask$Deserialize @0x5c0d7c4` | 模式：? | key 数：0

## PaymentItemListRequest

`Gallop.MsgPack.Formatters.PaymentItemListRequestFormatter$Deserialize @0x5c0f368` | 模式：Map | key 数：0

读类型：int64, nested, int32

## PaymentItemListResponse

`Gallop.MsgPack.Formatters.PaymentItemListResponseFormatter$Deserialize @0x5c105a8` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | data |

读类型：nested

## PaymentItemListResponse_CommonResponse

`Gallop.MsgPack.Formatters.PaymentItemListResponse_CommonResponseFormatter$Deserialize @0x5c11220` | 模式：Map | key 数：0

读类型：nested, int32

## PaymentItemListTask

`Gallop.PaymentItemListTask$Deserialize @0x5c120f8` | 模式：? | key 数：2

## PaymentPurchaseItemParam

`Gallop.MsgPack.Formatters.PaymentPurchaseItemParamFormatter$Deserialize @0x5c13350` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | id |
| 1 | store_product_id |
| 2 | name |
| 3 | disp_order |
| 4 | price |
| 5 | formatted_price |
| 6 | charge_num |
| 7 | free_num |
| 8 | limit_num |
| 9 | limit_type |
| 10 | item_pack_id |
| 11 | recommended_flag |
| 12 | start_time |
| 13 | end_time |
| 14 | number_of_product_purchased |
| 15 | buma_notice |

读类型：int32, float64, int64, nested

## PaymentPurchaseTimesData

`Gallop.MsgPack.Formatters.PaymentPurchaseTimesDataFormatter$Deserialize @0x5c1412c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | product_id |
| 1 | number_of_product_purchased |
| 2 | limit_of_product_purchased |

读类型：nested, int32

## PaymentPurchasedTimes

`Gallop.MsgPack.Formatters.PaymentPurchasedTimesFormatter$Deserialize @0x5c14b90` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | product_id |
| 1 | num_of_purchases |
| 2 | limit_type |
| 3 | item_pack_id |
| 4 | limit |

读类型：nested, int32

## PaymentSeasonPackInfo

`Gallop.MsgPack.Formatters.PaymentSeasonPackInfoFormatter$Deserialize @0x5c1550c` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | product_master_id |
| 1 | season_end_time |
| 2 | repurchase_time |
| 3 | notice_status |

读类型：int32

## PaymentSeasonPackTpInfo

`Gallop.MsgPack.Formatters.PaymentSeasonPackTpInfoFormatter$Deserialize @0x5c15db4` | 模式：Map | key 数：0

| key | 字段名 |
|---|---|
| 0 | product_master_id |
| 1 | season_end_time |
| 2 | repurchase_time |
| 3 | notice_status |

读类型：int32

