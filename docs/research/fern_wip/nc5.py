import sys,os,itertools
import nc4; from nc4 import *
F.clear()
from mam import main
P=[]
E_=CPX['e']
l1=[]
for T in ('int','u32','u16','u64','long'):
  l1+=['for (%s i = 0; i < c->len; i++) w[i] = c->b[i];'%T,'{ u8* d = w; const u8* s = c->b; for (%s i = 0; i < c->len; i++) *d++ = *s++; }'%T,'{ %s i = 0; do { w[i] = c->b[i]; } while (++i < c->len); }'%T]
  l1+=['{ %s k = c->len; u8* d = w; const u8* s = c->b; for (%s i = 0; i < k; i++) *d++ = *s++; }'%(T,T),'{ %s k = c->len; u8* d = w; const u8* s = c->b; do { *d++ = *s++; } while (--k); }'%T,'{ %s k = c->len; u8* d = w; const u8* s = c->b; while (k--) *d++ = *s++; }'%T,'{ %s k = c->len; u8* d = w; const u8* s = c->b; for (; k; k--) *d++ = *s++; }'%T]
  l1+=['cp%s(w, c->b, c->len);'%{'int':'i','u32':'','u16':'s','u64':'q','long':'l'}[T]]
for a,z,rr in itertools.product(l1,('cpo(w, 0, p, 64);','cp(w, p, 64);'),(0,1)):
  s=SA+CX(9)+E_+'static inline void cp(u8* d, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[i] = s[i]; }\n'+''.join('static inline void cp%s(u8* d, const u8* s, %s n) { for (%s i = 0; i < n; i++) d[i] = s[i]; }\n'%(k,t,t) for k,t in (('i','int'),('s','u16'),('q','u64'),('l','long')))+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, const u8* p, u32 n) { u8 w[64]; if (!c || !p) return 0x80f00001; if (c->done) return 0x80f00007; '
  s+='c->total += n; u32 t = n + c->len; while (t >= 64) { if (c->len) { %s cpo(w, c->len, p, r); p += r; c->len = 0; } else { %s p += 64; } t -= 64; fn(w, c); } '%('u32 r = 64 - c->len; '+a if rr else a+' u32 r = 64 - c->len;',z)
  s+='if (t) { cpo(c->b, c->len, p, t - c->len); } '
  P.append(s+'c->len = t; return 0; }')
C('00b8a748','P2CxPKhj',*P)
P=[]
CPS='static inline void cp(u8* d, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[i] = s[i]; }\nstatic inline void cpi(u8* d, const u8* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }\nstatic inline void zr(u32* d, u32 n) { for (u32 i = 0; i < n; i++) d[i] = 0; }\nstatic inline void zi(u32* d, int n) { for (int i = 0; i < n; i++) d[i] = 0; }\n#define cpe(d,s,n) { u32 nn = n; if (nn) cp(d, s, nn); }\n'
for lt,c1,o1,z1,dw in itertools.product(('int','u32','u16'),('cp(w, c->b, n);','cpi(w, c->b, n);','cpe(w, c->b, n);'),('cp(o, (u8*)c->h, 32);','cpi(o, (u8*)c->h, 32);','cp(o, (const u8*)c, 32);'),('zr(v, 16);','zi(v, 16);'),(0,1)):
  s=SA+CX(9)+CPS+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, u8* o) { '+('u32 v[16]; ' if dw==0 else 'u8 w[64]; ')+'if (!c || !o) return 0x80f00001; if (!c->done) { '
  if dw==0: c1_=c1.replace('(w,','((u8*)v,'); z=z1; w='((u8*)v)'
  else: c1_=c1; z=z1.replace('(v,','((u32*)w,'); w='w'
  s+='%s n = c->len; %s %s %s[n] = 0x80; if (n >= 56) { fn(%s, c); %s } %s fn(%s, c); c->done = 1; %s } %s return 0; }'%(lt,z,c1_,w,w,z,'for (int i = 0; i < 8; i++) %s[56 + i] = (u8)((c->total << 3) >> (56 - i * 8));'%w,w,'for (int i = 0; i < 64; i++) c->b[i] = 0;',o1)
  P.append(s)
C('00b8a930','P2CxPh',*P)
if __name__=='__main__': main()
