struct M { u64 z[5]; };
struct A_ { u32 n, c; char** a; };
struct T { void* vt; u32 b4[3]; M m; T* nx; u32 z2[5]; A_ A; };
struct Al { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); }; struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_0141c5d8"); extern u32 VT[] __asm__("lbl_01365ff0");
extern "C" bool fn_00c5eb48(T*);
extern "C" void fn_00adfe40(M*);
extern "C" void fn_00adfd88(M*);
extern "C" void fn_00bc80a0(void*, int, u32);
extern "C" void fn_00bc8580(void*, const void*, u32);
extern "C" u32 fn_00bc8710(const char*);
extern "C" void fn_00ac7a50(char*, const char*, u32) throw();
static inline void* al(Al* p, u32 n, u32 t) { return p->v0(n, t, 0, 0); }
struct T_tw : T {};
void f(T* t, volatile char* s_c) { const char* s = (const char*)s_c; T_tw* t_q = (T_tw*)t; fn_00c5eb48(t); if (s) { fn_00adfe40(&t->m); if (t->A.n + 1 > t->A.c) { u32 c = t->A.c + 4; char** o = t->A.a; char** q = (char**)sg.al->v0(c * 4, 0x10010100, 0, 0); if (q == 0) { fn_00adfd88(&t->m); return; } fn_00bc80a0(q, 0, c * 4); if (o) fn_00bc8580(q, o, t->A.n * 4); fn_00bc80a0((char**)((char*)q + t->A.n * 4), 0, (c - t->A.n) * 4); t->A.a = q; t->A.c = c; if (o) sg.al->v1(o, 0x10010100, 0, 0); } { char* d = (char*)al(sg.al, fn_00bc8710(s) + 1, 0x10020100); if (d) { fn_00ac7a50(d, s, fn_00bc8710(s) + 1); u32 i = t->A.n++; t->A.a[i] = d; } } fn_00adfd88(&t->m); } }