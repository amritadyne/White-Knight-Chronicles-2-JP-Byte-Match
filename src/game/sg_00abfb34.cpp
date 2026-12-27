#include "wkc2.h"
struct Al_00abfb34 { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap_00abfb34 { u32 a[2]; Al_00abfb34* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap_00abfb34 g_0141c5d8_;
struct Pl_00abfb34 { Al_00abfb34* a; u32 m_4; u32* m_8; u32 m_12[4]; u32* m_28; u32 m_32, m_36; }; struct Lc_00abfb34 { u32 m_0; u8 m_4; char z[295]; };
struct Da_00abfb34 { const void* vt; char z[148]; char m_152[24]; char m_176[64]; void* m_240; int m_244; char y[68]; int m_316; int x; char w[4]; char m_328[40]; char m_368[24]; int m_392; char v[96]; Pl_00abfb34 m_492; u32 pad; char m_536[40]; Lc_00abfb34 m_576[8]; };
extern "C" { extern void* const g_01365f98_[]; extern const char g_012072d0_[]; void fn_00adf308(void*, const char*); void fn_00ae022c(void*, const char*); }
static inline void ip(Pl_00abfb34* q) { q->a = g_0141c5d8_.m_8; q->m_4 = 0x10630102; q->m_8 = q->m_12; q->m_28 = q->m_12; q->m_32 = 4; q->m_36 = 0; }
static inline void ip2(Pl_00abfb34* q) { q->a = g_0141c5d8_.m_8; q->m_4 = 0x10630102; q->m_8 = q->m_12; q->m_36 = 0; q->m_32 = 4; q->m_28 = q->m_12; }
static inline void ic(Lc_00abfb34* q) { q->m_0 = 0; q->m_4 = 0; }
extern "C" void fn_00ac8550(void*, const char*, const char*);
extern "C" void fn_00adf134(void*, const char*, const char*, void*);
extern "C" { static void __attribute__((noinline)) stub_00abf44c(Da_00abfb34*, void*, void*, void*, void*) { __asm__ volatile ("" : : : "memory"); } }
void f_00abfb34(Da_00abfb34* p, const char* s, void* e, void* g, void* c, u8 d, void* k, void* l) { fn_00ac8550(p, "dearchiver", s); p->vt = g_01365f98_; fn_00ae022c(p->m_152, "dearchiver_rwlock"); fn_00adf308(p->m_176, "dearchiver_readgroup"); p->m_240 = c; p->m_244 = d; p->m_316 = 0; fn_00adf308(p->m_328, "dearchiver_bufferLock"); fn_00adf134(p->m_368, "dearchiver_bufferCond", g_012072d0_, p->m_328); ip(&p->m_492); fn_00adf308(p->m_536, "dearchiver_lookupCacheLock"); for (int i = 0; i < 8; i++) { Lc_00abfb34* q = &p->m_576[i]; q->m_0 = 0; q->m_4 = 0; } stub_00abf44c(p, e, g, k, l); }
// as ._Z10f_00abfb34P11Da_00abfb34PKcPvS3_S3_hS3_S3_ 00abfb34
