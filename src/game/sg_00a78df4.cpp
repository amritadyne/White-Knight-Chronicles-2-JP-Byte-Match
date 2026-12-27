#include "wkc2.h"
static const u16 mk_[16] = { 0x0, 0x1, 0x3, 0x7, 0xf, 0x1f, 0x3f, 0x7f, 0xff, 0x1ff, 0x3ff, 0x7ff, 0xfff, 0x1fff, 0x3fff, 0x7fff };
static const u32 sb_[4] = { 3, 2, 1, 0 };
short f_00a78df4(double* px, short n) { u16* p = (u16*)px; u16 f1; short e = (p[0] & 0x7ff0) >> 4; if (e == 2047) { if ((p[0] & 0xf) == 0 && p[1] == 0 && p[2] == 0 && p[3] == 0) return 1; else return 2; } else { if ((p[0] & ~0x8000) == 0 && p[1] == 0 && p[2] == 0 && p[3] == 0) return 0; else { e = -e - n + 1075; if (e <= 0) return 0; if (52 < e) { p[0] &= 0x8000; p[1] = 0; p[2] = 0; p[3] = 0; return -1; } f1 = mk_[e & 15]; e >>= 4; u16* q = &p[sb_[e]]; f1 &= *q; *q ^= f1; switch (e) { case 3: f1 |= p[1]; p[1] = 0; case 2: f1 |= p[2]; p[2] = 0; case 1: f1 |= p[3]; p[3] = 0; } return (f1 != 0 ? -1 : 0); } } }
// as ._Z10f_00a78df4Pds 00a78df4
