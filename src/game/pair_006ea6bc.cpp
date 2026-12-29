#include "wkc2.h"
struct X; struct EE { char p[288]; struct K288* k288; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; }; extern W1* g_014a54b8; struct M { char p[112]; u64 q112; };
extern "C" M* fn_003c82b4(K288*, X*);
extern "C" u64 fn_0007bae4(u64);
extern "C" int fn_00bc2f30(void*, int, u32);
extern "C" int fn_0007bb7c(char*, int, u64, int, int);
struct N { char p[404]; u32 k404; };
extern "C" int fn_0004ee0c(N*, u32, int, int, char*, int);
extern "C" int fn_0004eb80(N*, u32, int, int, int, int);
struct S { char p[188]; char a[128], b[128]; };
extern "C" void fn_006ea6bc(S* s, N* n, X* x) { u32 y = n->k404; u64 v = fn_0007bae4(fn_003c82b4(g_014a54b8->k108->k8->k288, x)->q112); fn_00bc2f30(s->a, 0, 128); fn_00bc2f30(s->b, 0, 128); fn_0007bb7c(s->b, 128, v, 8, -1); fn_0004ee0c(n, y, 658, 0, s->b, 0x10000200); fn_0004eb80(n, y, 658, 0, 22, 22); fn_0007bb7c(s->a, 128, v, -1, 7); fn_0004ee0c(n, y, 679, 0, s->a, 0x10000200); fn_0004eb80(n, y, 679, 0, 22, 22); }
