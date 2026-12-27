# Hachimi 生态穷举与理论方法学习报告

日期：2026-12-27。动机：用户指示"穷举搜索 hachimi 仓库，学习他们的结果和理论和方法"（附 Fuwachimi 群三图情报：hachimi 原作者把 Cygames crackproof 商业壳"草烂了"）。

## 一、生态穷举图谱（GitHub 全搜+逐仓鉴定）

### 真身（赛马娘 mod，两家同源）

| 仓 | 星 | 鉴定 |
|---|---|---|
| **Hachimi-Hachimi/Hachimi** | ⭐245 | **根仓/原作者**（2024-03 起，Rust，fork from 无=根） |
| **kairusds/Hachimi-Edge** | ⭐187 | 活跃延续版（Cutting edge），Edge 插件生态的宿主 |

### 周边生态（真身相关）

| 仓 | 星 | 内容 |
|---|---|---|
| LeadRDRK/UmaPatcher | ⭐84 | Hachimi 的 APK 打包工具（免 root 安装线） |
| UmaTL/hachimi-tl-en、AorsiniYT/hachimi-tl-es | 39/395 | 英/西翻译源仓（翻译数据生态） |
| jalbarrang/honse-tracker | 6 | Edge 插件：训练分析+比赛 HUD |
| datpham17903/tracen-lens | 2 | Edge 插件：亲缘性/体力条（越南作者） |
| delightedMaster/uma-so-cross | 私有 | **Festa(matsuri) 剧本 AI 自动玩插件（Android）**——与本组 matsuri 线直接同路，仓已私有/删除，clone 失败 |
| kairusds/umamusu-utils | 5 | UM:PD 文件工具（Python） |
| stellarica/uma-coach-overlay | 0 | 育成教练 overlay（Edge 插件+本地数据分析） |

### 撞名清洗（全部排除，不是赛马娘）

- ck2739046/HachimiDX ⭐163 = **maimai 舞萌自动抄谱**；
- GzSakura1338/OpenHachimi = **Minecraft Fabric mod**（Hachimi-V2-crack.jar 字节码重建）；
- palmed123/hachimi-crk = 破解收费 mod 的 jar 分发（crk=crack 收费版，非 crackproof）；
- HachimiWorld、HachiMic、burpheart/hachimi（蜜网）= 完全无关同名。

### 祖师爷（三图情报里的 tlg）

README 特谢第一名 = **MinamiChiwa/Trainers-Legend-G**（tlg，C++ minhook 系，2 万行 hook.cpp 的那个）——hachimi 是 tg 系的 Rust 重写现代化。

## 二、核心理论（Hachimi 根仓源码实证）

### 方法论五件套（src/android/hook.rs + il2cpp/api.rs）

1. **Zygisk 注入**（src/android/zygisk）：以 Magisk/Zygisk 模块身份进进程，不碰游戏 APK；
2. **hook linker 的 do_dlopen**：A8+ 用 `__dl__Z9do_dlopenPKciPK17android_dlextinfoPKv` 符号（linker64），拦所有 so 加载 → 等 Unity/libil2cpp 加载完成的**运行时明文态**；
3. **il2cpp API 全运行时 dlsym**（src/il2cpp/api.rs，头注释 `generated for 2022.3.20f1`）：`il2cpp_class_from_name` / `il2cpp_domain_get` 等全部走 dlsym——**libil2cpp.so 的导出表永远明文**（壳保护的是内部符号+数据，导出函数剥不得——剥了游戏自己就跑不了）；
4. **按名解析 hook 目标**：业务 hook（src/il2cpp/hook/）先 class_from_name 拿类再按方法名取地址——**零静态偏移表，游戏更新零维护**；
5. **自研 Rust Interceptor**（内联 hook + trampoline），Windows/Android 双实现。

### cp（crackproof）应对哲学——"草烂"的真义

**不破壳、纯运行时。** crackproof 加密 metadata/保护 so 内部——但游戏运行时必须自己解密到内存才能跑；导出函数（dlsym 面）永远是明文。Hachimi 等游戏自解密完成后在明文态操作，**壳的存在对其完全透明**。静态破解（解 so/metadata）从来不是他们的路线。

### 其他工程要点

- **JNI RegisterNatives hook** 抓 `nativeInjectEvent`（输入注入通道，GUI 模拟点击）；
- **GUI 全在游戏内**（配置编辑器/翻译热更新不重启）；
- 翻译管线覆盖 UI/master.mdb/剧情/歌词/贴图/atlas——**master.mdb 是文本翻译层**（说明日服 master=SQLite mdb 且客户端可读）；
- Waydroid 兼容（force_hook_dlopen 检测 /vendor/waydroid.prop）。

## 三、对本组国服线的映射（学以致用）

1. **cn-ura 的"74 getter 全按名"路线被十年生态验证**：hachimi 全系零偏移表、全运行时按名——我们 festa 仓 cn_summary 模块的方法论与此完全同构，**方向正确不用改**；
2. **国服 cp 的正确姿势=运行时（hachimi 理论）而非静态破解**：
   - 国服 ACE+crackproof 与日服同厂——**BB 容器内跑 zygisk（Magisk-in-container）= 无 root 的 hachimi 同款注入**，与既有 BB 容器方案（12-26 已拍板不 root）吻合；
   - **UmaPatcher 的 APK 重打包路线在国服死路**（lib 完整性校验 fail-closed，已实证）——hachimi 生态的免 root 线对国服不适用，容器是唯一路；
3. **静态还原（本组 Il2CppDumper 修复版全链）与运行时（hachimi 系）互补**：静态产出=结构字典/协议序/RVA 表（供人读+设计 getter）；运行时按名=实际 hook 实现——两线拼图完整；
4. **master 侧线索**：hachimi 翻译管线含 master.mdb 层——日服 master 在客户端可读（SQLite）；国服 master 已证"服务器下载不在包内"（APK 2830 件全 UI），**落盘后同读**；
5. **festa AI 参考（uma-so-cross 已私有化）**：Edge 插件族（honse-tracker/tracen-lens/coach-overlay）证明**训练分析+比赛 HUD+自动玩在 hachimi 插件体系内可完整实现**——uma-so-cross（Festa 自动玩）的存在本身即路线可行性证据。

## 四、待办（吸收落地）

- [ ] 把 hachimi 的 do_dlopen 时序图抄进 cn-ura 插件骨架（等 libil2cpp 加载完再装 hook 的等待逻辑）；
- [ ] 对照 src/il2cpp/api.rs 的 2022.3.20f1 导出表与国服 Unity 版本（国服 2.0.5=Unity 2020.3 系）——导出面差异清单；
- [ ] master.mdb 落盘后按 hachimi sql.rs 的读法接国服。

---
*来源：Hachimi-Hachimi/Hachimi 源码（src/android/hook.rs、zygisk/、il2cpp/api.rs、symbols_impl.rs）+ README + GitHub 全量搜索穷举（crackproof 搜索零命中=该词是群内黑话，公开生态不出现）。生态结论=公开仓实证；对国服的映射为工程推演，涉及国服行为处待实机验证。*
