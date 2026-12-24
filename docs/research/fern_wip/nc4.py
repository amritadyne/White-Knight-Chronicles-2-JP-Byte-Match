import sys,os,itertools
import nc3; from nc3 import *
B={k:[body(s) for l,s in v] for k,v in F.items()}
F.clear()
from mam import main
P=[]
CPX={'a':'static inline void cpo(u8* d, u32 o, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[o + i] = s[i]; }\n',
'b':'static inline void cpo(u8* d, u32 o, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) (d + o)[i] = s[i]; }\n',
'c':'static inline void cpo(u8* d, u32 o, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) *(d + o + i) = *(s + i); }\n',
'd':'static inline void cpo(u8* d, u16 o, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[o + i] = s[i]; }\n',
'e':'static inline void cpy(u8* d, const u8* s, u32 n) { u32 i = 0; while (i < n) { d[i] = s[i]; i++; } }\n#define cpo(d,o,s,n) { u32 nn = n; if (nn) cpy((d) + (o), s, nn); }\n',
'f':'#define cpo(d,o,s,n) { u32 nn = n; if (nn) { u8* dd = (d) + (o); const u8* ss = s; for (u32 i = 0; i < nn; i++) dd[i] = ss[i]; } }\n'}
for h,z,b0,t0,e2 in itertools.product(CPX.values(),('0','no'),('','b'),('n + c->len','c->len + n'),(0,1)):
  bb='b' if b0 else 'c->b'
  s=SA+CX(5)+h+'static inline void cp(u8* d, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[i] = s[i]; }\n'+'extern "C" { static __attribute__((noinline)) void fn(Cx* c, u8* p) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, const u8* p, u32 n) { if (!c || !p) return 0x80f00001; if (c->done) return 0x80f00007; '
  s+='%sc->total += n; u32 t = %s; while (t >= 64) { if (c->len) { u32 r = 64 - c->len; cpo(%s, c->len, p, r); p += r; c->len = 0; } else { %s p += 64; } t -= 64; fn(c, %s); } '%('u8* b = c->b; ' if b0 else '',t0,bb,'cpo(%s, 0, p, 64);'%bb if z=='0' else 'cp(%s, p, 64);'%bb,bb)
  s+='if (t) { u32 r = t - c->len; cpo(c->b, c->len, p, r); } ' if e2 else 'if (t) { cpo(c->b, c->len, p, t - c->len); } '
  P.append(s+'c->len = t; return 0; }')
C('00b8ae2c','P2CxPKhj',*P)
P=[]
for h,i1,z,b0,t0,e2 in itertools.product(CPX.values(),(0,1,2),('0','no'),('','b'),('n + c->len','c->len + n'),(0,1)):
  bb='b' if b0 else 'w'
  s=SA+CX(9)+h+'static inline void cp(u8* d, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[i] = s[i]; }\nstatic inline void cpi(u8* d, const u8* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }\nstatic inline void cps(u8* d, const u8* s, u16 n) { for (u16 i = 0; i < n; i++) d[i] = s[i]; }\n'+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, const u8* p, u32 n) { u8 w[64]; if (!c || !p) return 0x80f00001; if (c->done) return 0x80f00007; '
  s+='%sc->total += n; u32 t = %s; while (t >= 64) { if (c->len) { u32 r = 64 - c->len; %s(%s, c->b, c->len); cpo(%s, c->len, p, r); p += r; c->len = 0; } else { %s p += 64; } t -= 64; fn(%s, c); } '%('u8* b = w; ' if b0 else '',t0,('cpi','cps','cp')[i1],bb,bb,'cpo(%s, 0, p, 64);'%bb if z=='0' else 'cp(%s, p, 64);'%bb,bb)
  s+='if (t) { u32 r = t - c->len; cpo(c->b, c->len, p, r); } ' if e2 else 'if (t) { cpo(c->b, c->len, p, t - c->len); } '
  P.append(s+'c->len = t; return 0; }')
C('00b8a748','P2CxPKhj',*P)
if __name__=='__main__': main()
