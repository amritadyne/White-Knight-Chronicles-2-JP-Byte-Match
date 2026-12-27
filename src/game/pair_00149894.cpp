#include "wkc2.h"
#include "wkc2.h"
struct S { int st; bool on; char z[3]; int k; }; struct V { int a, b; }; extern "C" { int fn_01058668(V*, void (*)(), S*); void fn_00be7bcc(); }
extern "C" int fn_00149894(S* s) { if (s->st == 1 || s->st == 3) { union { u64 q; V v; } u; u.q = 0; u.v.a = 8; u.v.b = -1; if (fn_01058668(&u.v, fn_00be7bcc, s) < 0) return 0; s->st = 2; s->on = 1; s->k = 0; return 1; } return 0; }
