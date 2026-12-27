# 国服 2.6.0 拼包 + hachimi-ACE-bypass 交付记录

日期：2026-12-27 09:13-09:43。相关 Release：v0.16.0-syyjsn-2.6.0（APK+SO 包）、v0.15.0（SO pack 附件）。

## 一、2.6.0 拼包（三坑全记录）

六卷（z01-z05+zip，总 271,699,936B）拼合完整 APK（278,437,738B，6989 件，内部 CRC 全过）：

1. **z01 头 4 字节 PK\x07\x08 是合法前缀**——CD 声明 local header@4，不能砍（砍了全流错位）；
2. **外层 zip 的 CRC 字段是打包工具乱写的伪值**——testzip 必报"损坏"，但 APK 内部 6989 件自带 CRC 全过——**以外层 CRC 判完整性会被骗**；
3. 分卷顺序=z01→z05→zip 正序直接 inflate 即完整。

**关键件对照**：

| 件 | 2.0.5 (11220) | 2.6.0 (11380) | 变化 |
|---|---|---|---|
| libil2cpp.so | 129.6MB | 136,418,056 | **+6.8MB 游戏更新**（待还原） |
| libtersafe2.so | 5,285,264 | 5,285,264 | **仅 260 字节配置区差异（2 处：0x4b4030 附近 4B + 0x4b4350 区 0xFF）=ACE 引擎未变，域名簇不变** |
| global-metadata.dat | 32MB | 34,046,408 | +2MB（待解密对照） |

## 二、libhachimi-cn-ace.so 交付

hachimi 0.14.0（根仓）+ `src/android/ace_bypass.rs`：
- getaddrinfo 拦域名簇（*.anticheatexpert.com / glcs.listdl.com → EAI_NONAME）；
- connect 拦 IP 直连（101.32.143.171 → ECONNREFUSED）；
- 游戏网关白名单式排除（bilibiligame.net 不动）。

**编译三坑（复现必备）**：
1. python zipfile 解压 NDK 会把 symlink 展开成假文件（cat clang=`clang-18`）——需替换为真二进制副本（修复 13 个）；
2. NDK clang wrapper 传参链断——CC 直用真二进制 clang-18 + CFLAGS --target；
3. **LLVM 把定长字符串 ends_with 内联成立即数比较——域名常量不落 rodata（静态验证会假阴性）——`std::hint::black_box` 阻断后常量落地**。终验 PASS 清单：域名簇/日志串/IP 立即数全在，游戏网关串确认不在。

## 三、OLLVM 判定（用户问询记录）

- **libtersafe2（ACE）= 是**：CFF 分发器 267 处/4MB + 状态回写回跳 4140 处 + 字符串索引加密（100 套 K 解码器，12-26 全破）+ 自校验 kill——OLLVM 系（或腾讯定制变体）全家桶；
- **libil2cpp（游戏本体）= 否**：XOR97 是壳外页加密非混淆器，解密后 26 万函数干净标准 ARM64；
- bypass 不碰混淆本体（走导出面+域名层），OLLVM 对我们透明。

## 四、Buena 实机情报（09:16，QQ）

> "初始阶段 hachimi 是能注入的，不过 ace 发现 so 不对大约 10 秒内会杀游戏"

**定性**：注入时序成立；**so 完整性检测走本地 kill（~10 秒 ApkAbort 路径）**，不完全依赖上报链——域名阻断版可能拦不住本地这刀。

**两版计划**：
- V1（已交付）= 域名阻断——实测二选一：a) 仍 10 秒杀=本地 kill 独立；b) 不杀=kill 决策依赖云端策略下发。**两种结果都是有效情报**；
- V2（视 V1 结果）= hook `tp2_initEx`/`tss_*` 导出面——ACE 初始化"成功返回"但检测循环不跑（釜底抽薪，26 秒出包）。

## 五、可扒剩余（2.6.0 全量还原线）

libil2cpp +6.8MB / metadata +2MB 未还原——四工具链（Il2CppDumper 定制版+csdecomp+ILSpy+capstone）全链重跑即出新版全套（C# 源码/协议表/字典 diff 2.0.5）。ACE 字符串表用 ace_strtab.py 重跑对照 260 字节差异区。
