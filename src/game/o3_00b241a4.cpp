extern "C" void stub_any();
#include "wkc2.h"
extern "C" float fn_00bcd260(char*); extern "C" int fn_00bc9020(char*);
struct Nd_00b241a4 { char x[7]; signed char k0; }; struct Dt_00b241a4 { signed char a0, a1; signed char ty; char p[5]; u8 b[4]; char q[32]; float u, v; int tail[4]; }; struct Bk_00b241a4 { int x[7]; char* d; }; struct Tb_00b241a4 { int x[6]; Bk_00b241a4** b; }; struct Ix_00b241a4 { Tb_00b241a4* t; int b; int i; }; struct En_00b241a4 { char x[68]; };
int f_00b241a4(char* s, int n, Ix_00b241a4** x) { Bk_00b241a4* k = (*x)->t->b[(*x)->b]; Dt_00b241a4* d = (Dt_00b241a4*)(k->d + (*x)->i * 68); if (n > 0) d->b[0] = fn_00bc9020(s); if (n > 1) d->b[1] = fn_00bc9020(s + 8); if (n > 2) d->b[2] = fn_00bc9020(s + 16); if (n > 3) d->b[3] = fn_00bc9020(s + 24); return 1; }
// as ._Z10f_00b241a4PciPP11Ix_00b241a4 00b241a4
