extern "C" void stub_any();
#include "wkc2.h"
extern "C" { bool fn_00c5eb48(void*); u32 fn_00bc8710(const char*); }
struct Al_00ac8128 { virtual void* v0(u32, u32, int, int); };
struct SG_00ac8128 { u32 z[2]; Al_00ac8128* al; u16 mx; }; extern SG_00ac8128 sg __asm__("lbl_0141c5d8");
extern "C" char lbl_01365ff0[];
struct M_00ac8128 { u64 z[5]; }; struct B4_00ac8128 { u32 z[3]; }; struct E_00ac8128 { char* p; u32 a, b, c; };
struct In_00ac8128 { u64 z[6]; };
struct T_00ac8128 { u32 vt; union { B4_00ac8128 b4; struct { u32 q4; u32 magic; }; }; M_00ac8128 m; u32 a56, a60, a64, a68; u64 a72; u32 n, c; E_00ac8128* a; u32 a92, a96; In_00ac8128 in; };
extern "C" void fn_00ab6c68(void*);
extern "C" void fn_00adf308(M_00ac8128*, const char*);
extern "C" void fn_00ac7a50(char*, const char*, u32);
static inline void* al2(Al_00ac8128* al, u32 n) { return al->v0(n, 0x10020100, 0, 0); }
void f_00ac8128(T_00ac8128* t, const char* s) { fn_00ab6c68(&t->b4); t->vt = (u32)lbl_01365ff0; fn_00adf308(&t->m, "media.m_objectLock"); t->a56 = 0; t->a60 = 0; t->a64 = 0; t->a68 = 0; t->a72 = 0; t->n = 1; t->c = 4; t->a = 0; t->a92 = 0; t->a96 = 0; fn_00c5eb48(t); t->magic = 0x6d646961; __builtin_memset(&t->in, 0, 48); t->a = (E_00ac8128*)sg.al->v0(16, 0x10010102, 0, 0); if (t->a) __builtin_memset(t->a, 0, 16); if (s) { u32 n; Al_00ac8128* al = sg.al; n = fn_00bc8710(s); char* q = t->a->p = (char*)al->v0(n + 1, 0x10020100, 0, 0); if (q) { u32 k = fn_00bc8710(s) + 1; fn_00ac7a50(t->a->p, s, k); } } }
// as ._Z10f_00ac8128P10T_00ac8128PKc 00ac8128
