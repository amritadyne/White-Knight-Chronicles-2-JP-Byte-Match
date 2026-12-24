extern "C" void stub_any();
#include "wkc2.h"
extern "C" float fn_00bcd260(char*); extern "C" int fn_00bc9020(char*);
struct Nd { char x[7]; signed char k0; }; struct Dt { signed char a0, a1; signed char ty; char p[5]; u8 b[4]; char q[32]; float u, v; int tail[4]; }; struct Bk { int x[7]; char* d; }; struct Tb { int x[6]; Bk** b; }; struct Ix { Tb* t; int b; int i; }; struct En { char x[68]; };
int f(char* s, int n, Ix** x) { Bk* k = (*x)->t->b[(*x)->b]; Dt* d = (Dt*)(k->d + (*x)->i * 68); if (n > 0) d->b[0] = fn_00bc9020(s); if (n > 1) d->b[1] = fn_00bc9020(s + 8); if (n > 2) d->b[2] = fn_00bc9020(s + 16); if (n > 3) d->b[3] = fn_00bc9020(s + 24); return 1; }
// as ._Z1fPciPP2Ix 00b241a4
