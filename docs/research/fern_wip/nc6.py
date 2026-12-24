import sys,os,itertools
import nc5; from nc5 import *
F.clear()
from mam import main
P=[]
two=[]
for ot in ('u16','u32','int'):
  two+=['%s o = c->len; if (r) cpy(w + o, p, r);'%ot,'%s o = c->len; cpy(w + o, p, r);'%ot,'%s o = c->len; for (u32 i = 0; i < r; i++) w[o + i] = p[i];'%ot,'%s o = c->len; for (u32 i = 0; i < r; i++) (w + o)[i] = p[i];'%ot,'%s o = c->len; if (r) { u8* d = w + o; for (u32 i = 0; i < r; i++) d[i] = p[i]; }'%ot,'cq%s(w, c->len, p, r);'%ot]
thr=['{ u8* d = w; for (u32 i = 0; i < 64; i++) d[i] = p[i]; }','{ u8* d = w; const u8* s = p; for (u32 i = 0; i < 64; i++) *(d + i) = *(s + i); }','cp(w, p, 64);','cpo(w, 0, p, 64);','for (int i = 0; i < 64; i++) w[i] = p[i];','cqint(w, 0, p, 64);','cqu32(w, 0, p, 64);']
one=['{ u32 k = c->len; u8* d = w; const u8* s = c->b; for (u32 i = 0; i < k; i++) *d++ = *s++; }','{ u8* d = w; const u8* s = c->b; for (u32 i = 0; i < c->len; i++) *d++ = *s++; }','{ u16 k = c->len; u8* d = w; const u8* s = c->b; for (u16 i = 0; i < k; i++) *d++ = *s++; }','{ u16 k = c->len; u8* d = w; const u8* s = c->b; for (int i = 0; i < k; i++) *d++ = *s++; }','u8* d = w; { const u8* s = c->b; for (u32 i = 0; i < c->len; i++) *d++ = *s++; }']
for a,b,z in itertools.product(one,two,thr):
  s=SA+CX(9)+E_+'static inline void cp(u8* d, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[i] = s[i]; }\n'+''.join('static inline void cq%s(u8* d, %s o, const u8* s, u32 n) { if (n) { for (u32 i = 0; i < n; i++) d[o + i] = s[i]; } }\n'%(t,t) for t in ('u16','u32','int'))+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, const u8* p, u32 n) { u8 w[64]; if (!c || !p) return 0x80f00001; if (c->done) return 0x80f00007; '
  s+='c->total += n; u32 t = n + c->len; while (t >= 64) { if (c->len) { u32 r = 64 - c->len; %s %s p += r; c->len = 0; } else { %s p += 64; } t -= 64; fn(w, c); } '%(a,b,z)
  s+='if (t) { cpo(c->b, c->len, p, t - c->len); } '
  P.append(s+'c->len = t; return 0; }')
C('00b8a748','P2CxPKhj',*P)
P=[]
for lt,c1,o1,z1,dw,zz in itertools.product(('u32','u16'),('u8* d = w; cp(d, c->b, n);','const u8* s = c->b; cp(w, s, n);','const u8* s = c->b; u8* d = w; cp(d, s, n);','const u8* s = c->b; u8* d = w; for (u32 i = 0; i < n; i++) d[i] = s[i];','cpe(w, c->b, n);','cpo(w, 0, c->b, n);','cqu32(w, 0, c->b, n);'),('cp(o, (u8*)c->h, 32);',),('zr(v, 16);','zi(v, 16);'),(0,1),('for (int i = 0; i < 64; i++) c->b[i] = 0;','for (u32 i = 0; i < 64; i++) c->b[i] = 0;','{ u8* q = c->b; for (int i = 0; i < 64; i++) q[i] = 0; }','for (int i = 0; i < 64; i++) ((u8*)c)[48 + i] = 0;')):
  s=SA+CX(9)+CPS+E_+'static inline void cqu32(u8* d, u32 o, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[o + i] = s[i]; }\n'+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, u8* o) { '+('u32 v[16]; ' if dw==0 else 'u8 w[64]; ')+'if (!c || !o) return 0x80f00001; if (!c->done) { '
  if dw==0: c1_=c1.replace('(w,','((u8*)v,').replace('= w;','= (u8*)v;'); z=z1; w='((u8*)v)'
  else: c1_=c1; z=z1.replace('(v,','((u32*)w,'); w='w'
  s+='%s n = c->len; %s %s %s[n] = 0x80; if (n >= 56) { fn(%s, c); %s } %s fn(%s, c); c->done = 1; %s } %s return 0; }'%(lt,z,c1_,w,w,z,'for (int i = 0; i < 8; i++) %s[56 + i] = (u8)((c->total << 3) >> (56 - i * 8));'%w,w,zz,o1)
  P.append(s)
C('00b8a930','P2CxPh',*P)
if __name__=='__main__': main()
