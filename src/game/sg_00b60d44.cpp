#include "wkc2.h"
struct Tm_00b60d44 { char z[16]; u32 m_16; char y[30]; u16 m_50; char x[12]; u32 m_64; u32 m_68; u32 m_72; };
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const void* t, u32 b, u32 i) { return (char*)t + i + b; }
static inline u16 fd(const int* p, u16 n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fe(const int* p, u16 n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline u32 ff(const int* p, u32 n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fg(const int* p, int n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fh(const int* p, int n, int id) { u16 i; for (i = 0; i != n; i++) if (p[i] == id) break; return i; }
static inline u16 fi(const int* p, int n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fj(const Tm_00b60d44* t, const int* p, int id) { u16 n = t->m_50; for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fk(const int* p, const u16& n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int one(const Tm_00b60d44* t, int id) { int n = t->m_50; return fe((const int*)f3(t, t->m_64, t->m_16), n, id); }
void f_00b60d44(const Tm_00b60d44* t, const int* ids, u16* o, u32 c) { for (u32 i = 0; i != c; i++) o[i] = one(t, ids[i]); }
// as ._Z10f_00b60d44PK11Tm_00b60d44PKiPtj 00b60d44
