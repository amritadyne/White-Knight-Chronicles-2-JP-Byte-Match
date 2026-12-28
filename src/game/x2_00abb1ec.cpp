#include "wkc2.h"
struct Al_00abb1ec { virtual void* v0(void*, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap_00abb1ec { u32 a[2]; Al_00abb1ec* m_8; }; extern Ap_00abb1ec g_0141c5d8_; extern u8 g_0141c61c_;
struct stub_stub_RB_00abb1ec { stub_stub_RB_00abb1ec(int) __attribute__((noinline)); virtual ~stub_stub_RB_00abb1ec(); void nm(const char*) __attribute__((noinline)); };
struct Sq_00abb1ec; extern "C" { void* fn_00ad404c(u32, u32, void*); int fn_00aca6b4(void*, u64); void fn_00adfefc(void*); }
struct RC_00abb1ec : stub_stub_RB_00abb1ec { u32 z[70]; u32 m_284; u32 y[65]; void* m_548; void* m_552; u32 x; struct Mx_00abb1ec { char c[40]; ~Mx_00abb1ec() { fn_00adfefc(this); } } m_560; void* m_600; void* m_604; RC_00abb1ec(int); virtual ~RC_00abb1ec(); };
stub_stub_RB_00abb1ec::stub_stub_RB_00abb1ec(int) { __asm__ volatile ("" : : : "memory"); }
__attribute__((noinline)) stub_stub_RB_00abb1ec::~stub_stub_RB_00abb1ec() { __asm__ volatile ("" : : : "memory"); }
void stub_stub_RB_00abb1ec::nm(const char*) { __asm__ volatile ("" : : : "memory"); }
#define L(x) __builtin_expect((x) != 0, 1)
RC_00abb1ec::~RC_00abb1ec() { if (L(m_600)) { g_0141c5d8_.m_8->v4(m_600, 0x100d010c, 0, 0); m_600 = 0; } if (L(m_604)) { g_0141c5d8_.m_8->v4(m_604, 0x100d010c, 0, 0); m_604 = 0; } if (L(m_552)) { fn_00aca6b4(fn_00ad404c(m_284, 0, m_552), 0); m_552 = 0; } if (L(m_548)) { fn_00aca6b4(fn_00ad404c(m_284, 0, m_548), 0); m_548 = 0; } if (!g_0141c61c_) nm("Scheduler cache"); }
// as ._ZN11RC_00abb1ecD1Ev 00abb1ec
// as ._ZN11RC_00abb1ecD2Ev 00abb3ac
