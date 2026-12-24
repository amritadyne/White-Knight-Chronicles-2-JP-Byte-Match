extern "C" void stub_any();
#include "wkc2.h"
extern "C" float fn_00bcd260(char*); extern "C" int fn_00bc9020(char*);
struct Nd { char x[7]; signed char k0; }; struct Dt { signed char a0, a1; signed char ty; char p[5]; u8 b[4]; char q[32]; float u, v; int tail[4]; }; struct Bk { int x[7]; char* d; }; struct Tb { int x[6]; Bk** b; }; struct Ix { Tb* t; int b; int i; }; struct En { char x[68]; };
extern "C" int fn_00bcdc80(const char*, ...); extern char er[] __asm__("lbl_0120b2d8");
int f(char* s, int n, Ix** x) { Bk* k = (*x)->t->b[(*x)->b]; Dt* d = (Dt*)(k->d + (*x)->i * 68); if (d->ty == 1) { d->u = fn_00bcd260(s); d->v = fn_00bcd260(s + 8); return 1; } if (d->ty == 2) { fn_00bcdc80(er); return 0; } return 0; }
// as ._Z1fPciPP2Ix 00b2429c
