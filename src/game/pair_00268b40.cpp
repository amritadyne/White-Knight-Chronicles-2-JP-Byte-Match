#include "wkc2.h"
inline bool Bx(int v) { return v; } struct E { u16 id; char p[6]; u8 st; char q[55]; u64 a:9; u64 f1:1; u64 f2:1; u64 y:2; u64 f3:1; u64 b:50; char r[68]; u16 nx; u16 e; }; struct LL { u16 h; u16 z; u32 y[2]; E** t; E* at(u16 i) { if (i == 0) return 0; return &(*t)[i - 1]; } E* first() { return at(h); } }; struct S { char p[176]; LL l; };
extern "C" {
int fn_00268b40(S* s, u16 id) { for (E* e = s->l.first(); e; e = s->l.at(e->nx)) { if (e->id != id) continue; if (e->st & 1) continue; if (Bx(e->f2) || Bx(e->f1) || Bx(e->f3)) return 1; } return 0; }
}
