# 对《ace国服分析-20261227 (2).md》的核对与补做（全单照收）

日期：2026-12-27 09:15。核对基准：国服原包实物（cn-ace/syyjsn_2.0.5.apk，251,850,328B）+ 12-26 ACE 静态全破成果（uma-il2cpp-metadata Release v0.14.0/v0.15.0）。

## 一、修正项（报告基于 11-15 旧状态，已过时）

| 报告原文 | 修正（12-26 起的实物状态） |
|---|---|
| "本地无国服安装包实物（只有日服 719/722 包）" | **过时**。国服原包已有（本仓 Release v0.14.0 整包 + 本地 cn-ace/syyjsn_2.0.5.apk），且 ACE 静态全破已完成：2894 条加密字符串全表（K=0..99 解码器公式）+更新链闭环+域名拦截清单+SIGKILL 边界 |
| 未知项2 "libtprt 类解码组件是否存在于国服包【未知】" | **已定性**：国服包 lib/ 含 libtprt（壳），lib 完整性校验 SIGKILL fail-closed 已证（无 root 改包判死，12-26 拍板） |
| 未知项2 "是否启用加固壳、启用到哪一档【未知】" | **已明**：启用档=代码加密（libil2cpp XOR97 段加密 1215 段/17.61MiB + global-metadata stringLiteral 抹除）+ 完整性校验（SIGKILL）两档；资源档=AB 无加密 |
| 未知项4 "上报字段的完整清单【未知】" | **大半已有**：ace-stringtable-full.txt 2894 条全表（字段名级）在仓（v0.14.0/v0.15.0 Release 附件） |

## 二、本轮补做项（报告"用户发包后可做"=包在，直接做完了）

### 1. Java 层接入核查【实物·新证据】

- **TP2Sdk 类存在**：`Lcom/tencent/tersafe2/TP2Sdk`（classes.dex + classes3.dex）——报告的【公开】推断升级为【实物】；
- **接口面全在**：`initEx` / `onUserLogin` / `onAppPause` / `onAppResume` / `TSS_INFO_TYPE_DETECT_RESULT` / `TSS_INFO_TYPE_HEARTBEAT` / `TSS_SDK_VERSION` 字符串全在 dex——**官方接入指引的三类接口本游戏全部接了**；
- **TssInfoPublisher$TssInfoReceiver 存在但未在 Manifest 注册**——动态注册/进程内回调模式（非静态组件）；
- **加载方式**：`loadLibrary("tersafe2")` 字面量在 dex（Java 层主动加载 native）；
- **Bugly 独立并存**：`com.tencent.bugly` 崩溃收集（classes.dex + libBugly_Native.so）与 ACE 是两套东西，勿混。

### 2. AndroidManifest 全量【实物·新证据】

- 包名 `com.bilibili.umamusu`，版本 2.0.5/11220；
- 权限 28 条**全常规**（网络/推送/OAID 厂商生态），**无任何安全检测类权限**——ACE 用户态 SDK 不申请额外权限，与"非驱动级"结论一致；
- **Manifest 里零 tencent 系组件注册**（接收器/服务/活动全无）——ACE 完全走动态注册+native 通道；
- 主活动 = `com.uo.sdk.SplashActivity`（B 服 SDK 启动壳）。

## 三、维持有效的项

- 四件事定性（验包/验环境/采集上报/处置）与 12-26 全破结论一致；
- "inline hook opcode 扫描落在检测面上"——成立（我们路线已据此改为 BB 容器+不 root）；
- 未知项1（新版包差异）保留——等新版实物；
- 未知项3（变速/虚拟环境检测开关阈值）保留——服务端策略，静态不可知；
- 未知项5（上报字段全清单）大半已有（见修正表）。

## 四、核对过程自纠记录

- 第一轮 dex 搜索 pattern 写漏 `tersafe`（搜了 `tss|tp2` 没搜 `tersafe2`），一度误报"无 ACE Java 层"——第二轮更正：**TP2Sdk 存在**。教训：腾讯系命名（tersafe2/tp/tss 三种前缀混用）搜索要全覆盖。

## 五、结论

报告框架正确、细节滞后：**它写于"只有日服包"的时代（11-15 基准），12-26 国服原包到手后 ACE 已静态全破（其未知项 2/4 大半已解决），本轮再把它的未知项 5（Java 层+Manifest）补完**。剩余真未知仅两条：新版包差异（等实物）、检测开关与阈值（服务端策略，实测才知道）。

*全流程可复验：Release v0.15.0-cn-restore 13 件 + 本报告（git）。*
