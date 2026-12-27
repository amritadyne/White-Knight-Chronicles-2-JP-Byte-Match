extern "C" void stub_any();
#include "wkc2.h"
template <class T_00ca5b50> struct Ar_00ca5b50 { T_00ca5b50* d; int n; int cap; T_00ca5b50& operator[](int i) { return d[i]; } };
struct Sa_00ca5b50 { u8 l, f; u16 p; u32 a; int z[2]; };
struct T_00ca5b50 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void cl(); int z[7]; int s; };
extern "C" { void fn_00c86b30(void*, int, int); int fn_010585e8(const char*); int fn_01058528(int, int, int); int fn_01058488(int, Sa_00ca5b50*, int); }
enum R { OK, BAD };
extern "C" R fn_00ca5b50(T_00ca5b50* t, const char* h, int p) { Sa_00ca5b50 a; fn_00c86b30(&a, 0, 16); a.f = 2; a.p = p; char c = *h; if ((u32)(c - 48) <= 9) a.a = fn_010585e8(h); if (t->s == -1) { t->cl(); t->s = fn_01058528(2, 1, 0); if (t->s == -1) return BAD; } if (fn_01058488(t->s, &a, 16) == -1) { t->cl(); return BAD; } return OK; }
// as .fn_00ca5b50 00ca5b50
