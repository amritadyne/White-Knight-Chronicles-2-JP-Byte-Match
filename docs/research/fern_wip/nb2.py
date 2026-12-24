import sys
import nb1; from nb1 import *
F.clear()
from mam import main
# 00b60660
P=[]
Z='struct Rb { virtual void v0(); inline ~Rb() {} }; struct Rd : Rb { u32 z[35]; Rd(void* const&) __asm__("fn_00ae4b2c"); virtual void v0(); inline ~Rd() {} };\nstruct T; extern "C" { void* fn_00bcdf30(u32, u32); bool fn_00b604a0(T*, Rd*); }\n'
Z2=Z.replace('virtual void v0(); inline ~Rb() {}','virtual ~Rb() {}').replace('virtual void v0(); inline ~Rd() {}','virtual ~Rd() {}')
fl='bool ok; void* a4; u32 a8, a12, a16, a20, a24, a28, a32, a36; void* a40; u32 a44, a48, a52, a56;'
ini='ok(false), a4(0), a8(0), a12(0), a16(0), a20(0), a24(0), a28(0), a32(0), a36(0), a40(fn_00bcdf30(16, 16384)), a44(16384), a48(0), a52(0), a56(0)'
ini2='ok(false), a4(0), a8(0), a12(0), a16(0), a20(0), a24(0), a28(0), a32(0), a36(0), a44(16384), a52(0), a56(0)'
b2='a40 = fn_00bcdf30(16, 16384); a48 = 0; '
for z in (Z,Z2):
 for bd in ('Rd d(p); if (fn_00b604a0(this, &d)) { a4 = p; ok = true; a8 = x; } else ok = false;','Rd d(p); if (!fn_00b604a0(this, &d)) { ok = false; return; } a4 = p; ok = true; a8 = x;','Rd d(p); if (fn_00b604a0(this, &d)) { ok = true; a4 = p; a8 = x; } else ok = false;'):
  for i,pr in ((ini,''),(ini2,b2)):
    P.append(SA+z+'struct T { %s T(void* p, u32 x); };\nT::T(void* p, u32 x) : %s { %s%s }'%(fl,i,pr,bd))
P0660=P
K('00b60660','T','Pvj',*P); K('00b607b4','T','Pvj',*P)
# 00affcec
P=[]
W='''struct Tz { u8 a0, a1, a2, a3, a4, a5; u8 a6, a7; u32 a8, a12, a16, a20; u32 a24, a28, a32, a36; u8 a40, a41; u32 a44, a48; u16 a52, a54, a56, a58; };
struct Sf { u32 x; u8 b4, b5; u32 w8, w12; u16 h16, h18; u8 b20, b21; }; struct Or { u32 x; void* s; };
extern "C" { void fn_00b7b00c(void*, u32, Sf**); void fn_00b78d7c(void*, Sf**); }
'''
b='void* s = o->s; Sf* c; Sf* z; fn_00b7b00c(s, 0, &c); fn_00b78d7c(s, &z); t->a0 = c->b21; t->a1 = c->b4; t->a2 = c->b5; t->a3 = 1; t->a4 = c->b20; t->a8 = c->w8; t->a24 = c->w12; t->a5 = 0; t->a20 = 0; t->a6 = 0; t->a7 = 0; t->a12 = 0; t->a28 = 64; t->a16 = 0; t->a32 = 64; t->a36 = 64; '
for e in ('if (z) { t->a40 = z->b5; t->a41 = z->b20; t->a44 = z->w8; t->a48 = z->w12; } else { t->a41 = 0; t->a40 = 2; t->a44 = 0; t->a48 = 64; } ','if (!z) { t->a40 = 2; t->a41 = 0; t->a44 = 0; t->a48 = 64; } else { t->a40 = z->b5; t->a41 = z->b20; t->a44 = z->w8; t->a48 = z->w12; } '):
  for g in ('t->a52 = c->h16; t->a54 = c->h18; t->a56 = 0; t->a58 = 0;','t->a52 = c->h16; t->a56 = 0; t->a54 = c->h18; t->a58 = 0;'):
    P.append(SA+W+'void f(Tz* t, const Or* o) { %s %s %s }'%(b,e,g))
nb2_aff=P
C('00affcec','P2TzPK2Or',*P)
if __name__=='__main__': main()
