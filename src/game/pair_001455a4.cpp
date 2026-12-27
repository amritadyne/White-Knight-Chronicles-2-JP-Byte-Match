#include "wkc2.h"
extern "C" { bool fn_000fde80(void*, int, int, int, void*, int, int); struct D { char p[2012]; u32 f; char q[18916]; int k; }; struct M { char p[856012]; char* d; }; struct G { char p[128]; M* m; }; extern G* g_014a54b8;
extern "C" int fn_001455a4() { if (g_014a54b8->m) { if (g_014a54b8->m->d) { D* d = (D*)(g_014a54b8->m->d + 21216); if (d) { int l = 0; if (!(d->f & 2)) return 0; return fn_000fde80(g_014a54b8->m, 0, 4124, 4, &l, 2, d->k); } } } return 0; } }
