extern "C" void stub_any();
#include "wkc2.h"
extern "C" float fn_00bcd260(char*); extern "C" int fn_00bc9020(char*);
struct Nd_00b2429c { char x[7]; signed char k0; }; struct Dt_00b2429c { signed char a0, a1; signed char ty; char p[5]; u8 b[4]; char q[32]; float u, v; int tail[4]; }; struct Bk_00b2429c { int x[7]; char* d; }; struct Tb_00b2429c { int x[6]; Bk_00b2429c** b; }; struct Ix_00b2429c { Tb_00b2429c* t; int b; int i; }; struct En_00b2429c { char x[68]; };
extern "C" int fn_00bcdc80(const char*, ...); extern char er[] __asm__("lbl_0120b2d8");
int f_00b2429c(char* s, int n, Ix_00b2429c** x) { Bk_00b2429c* k = (*x)->t->b[(*x)->b]; Dt_00b2429c* d = (Dt_00b2429c*)(k->d + (*x)->i * 68); if (d->ty == 1) { d->u = fn_00bcd260(s); d->v = fn_00bcd260(s + 8); return 1; } if (d->ty == 2) { fn_00bcdc80(er); return 0; } return 0; }
// as ._Z10f_00b2429cPciPP11Ix_00b2429c 00b2429c
