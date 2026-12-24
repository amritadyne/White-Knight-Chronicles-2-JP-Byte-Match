import sys,os
import nb9; from nb9 import *
F.clear()
from mam import main
def sh(H,blk,LEN,md):
  # H hdr struct
  P=[]
  for t0 in ('u32 k = c->len; c->total += n; u32 t = n + k;','c->total += n; u32 t = n + c->len;','u32 t = c->len + n; c->total += n;'):
   for wh in ('while (t > 63)','while (t >= 64)','for (; t >= 64; )'):
    if md:
     bod='if (c->len) { u32 r = 64 - c->len; for (u32 i = 0; i < r; i++) c->b[c->len + i] = p[i]; p += r; c->len = 0; } else { for (u32 i = 0; i < 64; i++) c->b[i] = p[i]; p += 64; }'
     alt='if (c->len != 0) { u32 r = 64 - c->len; cp(c->b + c->len, p, r); p += r; c->len = 0; } else { cp(c->b, p, 64); p += 64; }'
     call='fn(c, c->b);'
    else:
     bod='if (c->len) { u32 r = 64 - c->len; for (u32 i = 0; i < c->len; i++) w[i] = c->b[i]; for (u32 i = 0; i < r; i++) w[c->len + i] = p[i]; p += r; c->len = 0; } else { for (u32 i = 0; i < 64; i++) w[i] = p[i]; p += 64; }'
     alt='if (c->len != 0) { u32 r = 64 - c->len; cp(w, c->b, c->len); cp(w + c->len, p, r); p += r; c->len = 0; } else { cp(w, p, 64); p += 64; }'
     call='fn(w, c);'
    for b in (bod,alt):
     for e in ('if (t != 0) cp(c->b + c->len, p, t - c->len); c->len = t; return 0;','if (t) { u32 r = t - c->len; for (u32 i = 0; i < r; i++) c->b[c->len + i] = p[i]; } c->len = t; return 0;','if (t) { u32 l = c->len; cp(c->b + l, p, t - l); } c->len = t; return 0;'):
      P.append(SA+'typedef unsigned char u8; typedef unsigned short u16;\nstruct Cx { u32 h[%s]; u16 len, done; u64 total; u8 b[64]; };\nstatic inline void cp(u8* d, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[i] = s[i]; }\nextern "C" { static __attribute__((noinline)) void fn(%s) { stub_any(); } }\nint f(Cx* c, const u8* p, u32 n) { %s if (!c) return 0x80f00001; if (!p) return 0x80f00001; if (c->done) return 0x80f00007; %s %s { %s t -= 64; %s } %s }'%(LEN,H,'' if md else 'u8 w[64];',t0,wh,b,call,e))
  return P
import re
a=sh('Cx* c, u8* p','',5,1); a=[x.replace('fn(Cx* c, u8* p) {','fn(Cx* c, u8* p) { __asm__("" : : "r"(c), "r"(p));') for x in a]
C('00b8ae2c','P2CxPKhj',*a)
a=sh('u8* p, Cx* c','',9,0); a=[x.replace('fn(u8* p, Cx* c) {','fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p));') for x in a]
C('00b8a748','P2CxPKhj',*a)
P=[]
SHH='typedef unsigned char u8; typedef unsigned short u16;\nstruct Cx { u32 h[9]; u16 len, done; u64 total; u8 b[64]; };\nstatic inline void cp(u8* d, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[i] = s[i]; }\nextern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\n'
for dw in ('union { u8 w[64]; u32 v[16]; } u;','u32 v[16]; u8* w = (u8*)v;'):
 for ln in ('int n = c->len;','u32 n = c->len;','u16 n = c->len;'):
  for z in ('for (int i = 0; i < 16; i++) V[i] = 0;','for (u32 i = 0; i < 16; i++) V[i] = 0;'):
   for l in ('for (int i = 0; i < 8; i++) W[56 + i] = (u8)((c->total << 3) >> (56 - i * 8));','for (int i = 0; i < 8; i++) W[56 + i] = (u8)((c->total * 8) >> ((7 - i) * 8));'):
    s=SA+SHH+'int f(Cx* c, u8* o) { %s if (!c) return 0x80f00001; if (!o) return 0x80f00001; if (!c->done) { %s %s for (u32 i = 0; i < n; i++) W[i] = c->b[i]; W[n] = 0x80; if (n >= 56) { fn(W, c); %s } %s fn(W, c); c->done = 1; for (int i = 0; i < 64; i++) c->b[i] = 0; } for (int i = 0; i < 32; i++) o[i] = ((u8*)c->h)[i]; return 0; }'%(dw,ln,z,z,l)
    P.append(s.replace('V[','u.v[' if 'union' in dw else 'v[').replace('W','u.w' if 'union' in dw else 'w'))
C('00b8a930','P2CxPh',*P)
if __name__=='__main__': main()
