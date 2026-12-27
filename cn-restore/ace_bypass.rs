// ACE (Anti-Cheat Expert) bypass for CN server (国服) umamusume.
//
// 依据：xf8410/uma-il2cpp-metadata cn-ace 2026-12-26 静态全破成果：
//   - ACE 上报/热更新域名簇（fail-open：断链游戏不崩，热更即停）
//   - libtersafe2.so 只在导出面（tp2_*/tss_*）与标准 socket API 上活动可拦
//   - 2.6.0 (11380) 与 2.0.5 (11220) 同引擎（仅 260 字节配置区差异），簇不变
//
// 双保险：
//   1. getaddrinfo 域名层拦（ACE 域名簇 → EAI_NONAME）
//   2. connect IP 层拦（ACE IP 段直连 → ECONNREFUSED）
// 原则：只断 ACE 簇，绝不碰 bilibiligame.net 网关与 B 站游戏 CDN。

use std::os::raw::{c_char, c_int, c_void};
use crate::core::{Error, Hachimi};

// ══════════ ACE 域名簇（12-26 实证，2.6.0 复核）══════════
const ACE_DOMAIN_SUFFIXES: &[&str] = &[
    ".anticheatexpert.com",  // ACE 主域（down./cschannel. 等子域全收）
    ".listdl.com",           // glcs.listdl.com（热更清单）
];

const ACE_DOMAIN_EXACT: &[&str] = &[
    "anticheatexpert.com",
    "glcs.listdl.com",
];

// ══════════ ACE IP 段（直连兜底）══════════
// 101.32.143.171 = ACE 下发节点（12-26 实测）
const ACE_IPV4_EXACT: &[u32] = &[0x65_20_8F_AB]; // 101.32.143.171 (host byte order)

fn is_ace_domain(name: &str) -> bool {
    let lower = name.to_ascii_lowercase();
    for d in ACE_DOMAIN_EXACT {
        if lower == *d { return true; }
    }
    for suf in ACE_DOMAIN_SUFFIXES {
        if lower.ends_with(suf) { return true; }
    }
    false
}

fn is_ace_ipv4(addr: *const c_void, family: c_int) -> bool {
    // AF_INET = 2
    if family != 2 { return false; }
    unsafe {
        // sockaddr: sa_family(2B) + port(2B) + addr(4B)
        let p = addr as *const u8;
        let ip = u32::from_be_bytes([*p.add(4), *p.add(5), *p.add(6), *p.add(7)]);
        let ip_host = ip.swap_bytes(); // 归一 host 序
        for &x in ACE_IPV4_EXACT {
            if ip_host == x { return true; }
        }
        false
    }
}

// ══════════ getaddrinfo hook ══════════
#[repr(C)]
struct AddrInfo {
    ai_flags: c_int,
    ai_family: c_int,
    ai_socktype: c_int,
    ai_protocol: c_int,
    ai_addrlen: usize,
    ai_canonname: *mut c_char,
    ai_addr: *mut c_void,
    ai_next: *mut AddrInfo,
}

type GetAddrInfoFn = extern "C" fn(
    node: *const c_char, service: *const c_char,
    hints: *const AddrInfo, res: *mut *mut AddrInfo,
) -> c_int;

extern "C" fn getaddrinfo(
    node: *const c_char, service: *const c_char,
    hints: *const AddrInfo, res: *mut *mut AddrInfo,
) -> c_int {
    let hachimi = Hachimi::instance();
    let orig_fn: GetAddrInfoFn = unsafe {
        std::mem::transmute(hachimi.interceptor.get_trampoline_addr(getaddrinfo as usize))
    };
    if !node.is_null() {
        let name = unsafe { std::ffi::CStr::from_ptr(node) }
            .to_str().unwrap_or_default();
        if is_ace_domain(name) {
            log_block("getaddrinfo", name);
            return 8; // EAI_NONAME —— ACE 域名不存在 → fail-open
        }
    }
    orig_fn(node, service, hints, res)
}

// ══════════ connect hook ══════════
type ConnectFn = extern "C" fn(fd: c_int, addr: *const c_void, len: c_int) -> c_int;

extern "C" fn connect(fd: c_int, addr: *const c_void, len: c_int) -> c_int {
    let hachimi = Hachimi::instance();
    let orig_fn: ConnectFn = unsafe {
        std::mem::transmute(hachimi.interceptor.get_trampoline_addr(connect as usize))
    };
    if !addr.is_null() {
        let family = unsafe { *(addr as *const i16) } as c_int;
        if is_ace_ipv4(addr, family) {
            log_block("connect", "101.32.143.171");
            return -1; // ECONNREFUSED —— IP 直连兜底
        }
    }
    orig_fn(fd, addr, len)
}

fn log_block(layer: &str, target: &str) {
    info!("ACE bypass [{}]: blocked {}", layer, target);
}

// ══════════ 安装 ══════════
pub fn install() -> Result<(), Error> {
    let hachimi = Hachimi::instance();

    let libc_handle = unsafe {
        libc::dlopen(b"libc.so\0".as_ptr() as *const c_char, 1 /* RTLD_LAZY */)
    } as *mut c_void;
    if libc_handle.is_null() {
        return Err(Error::RuntimeError("ACE bypass: dlopen libc.so failed".to_string()));
    }

    let getaddrinfo_addr = unsafe { crate::android::symbols_impl::dlsym(libc_handle, "getaddrinfo") };
    if getaddrinfo_addr != 0 {
        hachimi.interceptor.hook(getaddrinfo_addr, getaddrinfo as usize)?;
        info!("ACE bypass: getaddrinfo hooked @ {:#x}", getaddrinfo_addr);
    }

    let connect_addr = unsafe { crate::android::symbols_impl::dlsym(libc_handle, "connect") };
    if connect_addr != 0 {
        hachimi.interceptor.hook(connect_addr, connect as usize)?;
        info!("ACE bypass: connect hooked @ {:#x}", connect_addr);
    }

    info!("ACE bypass armed (CN clusters; game gateways untouched)");
    Ok(())
}
