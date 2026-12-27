#include "wkc2.h"
struct P { char p[13206]; u8 f; }; struct S { char q[588]; P* p; char r[206]; u8 g; char t[11]; u8 h; }; extern "C" u8 fn_006abce0(P*); 
extern "C" int fn_006e63b4(S* s, u8* o) { P* p = s->p; if (!p->f || s->g) *o = 1; if (fn_006abce0(p)) *o = 1; if (s->h) *o = 1; return 1; }
