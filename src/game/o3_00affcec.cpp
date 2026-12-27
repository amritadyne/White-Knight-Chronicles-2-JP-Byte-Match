extern "C" void stub_any();
#include "wkc2.h"
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
extern "C" void stub_any();
struct Tz_00affcec { u8 a0, a1, a2, a3, a4, a5; u8 a6, a7; u32 a8, a12, a16, a20; u32 a24, a28, a32, a36; u8 a40, a41; u32 a44, a48; u16 a52, a54, a56, a58; };
struct Sf_00affcec { u32 x; u8 b4, b5; u32 w8, w12; u16 h16, h18; u8 b20, b21; }; struct Or_00affcec { u32 x; void* s; };
extern "C" { void fn_00b7b00c(void*, u32, Sf_00affcec**); void fn_00b78d7c(void*, Sf_00affcec**); }
void f_00affcec(Tz_00affcec* t, const Or_00affcec* o) { void* s = o->s; Sf_00affcec* c; Sf_00affcec* z; fn_00b7b00c(s, 0, &c); fn_00b78d7c(s, &z); t->a0 = c->b21; t->a1 = c->b4; t->a2 = c->b5; t->a3 = 1; t->a4 = c->b20; t->a8 = c->w8; t->a24 = c->w12; t->a5 = 0; t->a12 = 0; t->a28 = 64; t->a6 = 0; t->a16 = 0; t->a32 = 64; t->a7 = 0; t->a20 = 0; t->a36 = 64;  if (z) { t->a40 = z->b5; t->a41 = z->b20; t->a44 = z->w8; t->a48 = z->w12; } else { t->a41 = 0; t->a40 = 2; t->a44 = 0; t->a48 = 64; }  t->a52 = c->h16; t->a54 = c->h18; t->a56 = 0; t->a58 = 0; }
// as ._Z10f_00affcecP11Tz_00affcecPK11Or_00affcec 00affcec
