#include "wkc2.h"
extern "C" u32 fn_00b63da8(const char*);
struct Hd_00b63c9c { char z[16]; u32 m_16; char y[32]; u32 m_52; }; struct Ls_00b63c9c { char z[10]; u16 m_10; u32 y; u32 m_16; };
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const void* t, u32 b, u32 i) { return (char*)t + i + b; }
static inline char* f5(u32 i, const void* t, u32 b) { return (char*)(i + (u32)t + b); }
static inline u16 fd(const int* p, u16 n, const u32& id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fe(const int* p, u16 n, const u32& id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline u32 ff(const int* p, u32 n, const u32& id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fg(const int* p, int n, const u32& id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fh(const int* p, int n, const u32& id) { u16 i; for (i = 0; i != n; i++) if (p[i] == id) break; return i; }
static inline u16 fi(const int* p, int n, const u32& id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fj(const Hd_00b63c9c* t, const int* p, const u32& id) { u16 n = t->m_16; for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fk(const int* p, const u16& n, const u32& id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline u16 fm(const int* p, u32 n, const u32& id) { for (u32 i = 0; i < n; i++) if (p[i] == id) return i; return n; }
static inline int fn(const int* p, u16 n, const u32& id) { for (u32 i = 0; i < n; i++) if (p[i] == id) return (u16)i; return n; }
static inline u16 fo(const int* p, u16 n, const u32& id) { for (u32 i = 0; i < n; i++) if (p[i] == id) return i; return n; }
static inline u16 fp(const int* p, u32 n, const u32& id) { u32 i = 0; for (; i != n; i++) if (p[i] == id) return i; return n; }
static inline u16 fq(const int* p, u32 n, const u32& id) { u32 i = 0; for (; i < n; i++) if (p[i] == id) break; return i; }
static inline u32 fr(const int* p, u32 n, const u32& id) { for (u32 i = 0; i < n; i++) if (p[i] == id) return i; return n; }
static inline int in(const Hd_00b63c9c* t, const u32& id) { Ls_00b63c9c* l = t->m_52 ? (Ls_00b63c9c*)f3(t, t->m_52, t->m_16) : 0; if (!l) return 0; return fn((const int*)f3(t, l->m_16, t->m_16), l->m_10, id); }
u16 f_00b63c9c(const Hd_00b63c9c* t, const char* s) { u32 id = fn_00b63da8(s); return in(t, id); }
// as ._Z10f_00b63c9cPK11Hd_00b63c9cPKc 00b63c9c
