import sys,os,itertools
import nc2; from nc2 import *
B={k:[body(s) for l,s in v] for k,v in F.items()}
F.clear()
from mam import main
def L(T,d,s,n): return 'for (%s i = 0; i < %s; i++) %s = %s;'%(T,n,d,s)
CX=lambda LEN: 'typedef unsigned char u8; typedef unsigned short u16;\nstruct Cx { u32 h[%s]; u16 len, done; u64 total; u8 b[64]; };\n'%LEN
P=[]
for rT,lT,o1,e2,t0 in itertools.product(('u32','int'),('u32','u16','int',''),('c->len + i','i + c->len','l + i'),(0,1),('n + c->len','c->len + n')):
  l1='%s l = c->len; '%lT if lT else ''
  if not lT and 'l + i' ==o1: continue
  if lT and o1!='l + i': continue
  L0='l' if lT else 'c->len'
  s=SA+CX(5)+'extern "C" { static __attribute__((noinline)) void fn(Cx* c, u8* p) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, const u8* p, u32 n) { if (!c || !p) return 0x80f00001; if (c->done) return 0x80f00007; '
  s+='c->total += n; u32 t = %s; while (t >= 64) { if (c->len) { %s%s r = 64 - %s; %s p += r; c->len = 0; } else { %s p += 64; } t -= 64; fn(c, c->b); } '%(t0,l1,rT,L0,L('u32','c->b[%s]'%o1,'p[i]','r'),L('u32','c->b[i]','p[i]','64'))
  if e2: s+='if (t) { %s%s r = t - %s; %s } '%(l1,rT,L0,L('u32','c->b[%s]'%o1,'p[i]','r'))
  else: s+='if (t) { %s%s } '%(l1,L('u32','c->b[%s]'%o1,'p[i]','t - %s'%L0))
  P.append(s+'c->len = t; return 0; }')
C('00b8ae2c','P2CxPKhj',*P)
P=[]
for rT,o1,i1,e2,t0,z in itertools.product(('u32','int'),('c->len + i',),('int','u32','u16'),(0,1),('n + c->len','c->len + n'),('c->len','l')):
  s=SA+CX(9)+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, const u8* p, u32 n) { u8 w[64]; if (!c || !p) return 0x80f00001; if (c->done) return 0x80f00007; '
  s+='c->total += n; u32 t = %s; while (t >= 64) { if (c->len) { %s r = 64 - c->len; %s%s %s p += r; c->len = 0; } else { %s p += 64; } t -= 64; fn(w, c); } '%(t0,rT,'u16 l = c->len; ' if z=='l' else '',L(i1,'w[i]','c->b[i]',z),L('u32','w[%s]'%o1,'p[i]','r'),L('u32','w[i]','p[i]','64'))
  if e2: s+='if (t) { %s r = t - c->len; %s } '%(rT,L('u32','c->b[%s]'%o1,'p[i]','r'))
  else: s+='if (t) { %s } '%(L('u32','c->b[%s]'%o1,'p[i]','t - c->len'))
  P.append(s+'c->len = t; return 0; }')
C('00b8a748','P2CxPKhj',*P)
P=[]
for ln,k,fi,i2,dw in itertools.product(('int','u32'),('int','u32'),('int','u32'),('int','u32'),(0,1,2)):
  s=SA+CX(9)+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, u8* o) { '+('u32 v[16]; ' if dw==0 else 'u8 w[64]; ')+'if (!c || !o) return 0x80f00001; if (!c->done) { '+('u8* w = (u8*)v; ' if dw==0 else 'u32* v = (u32*)w; ' if dw==1 else '')
  V='v' if dw<2 else '((u32*)w)'
  s+='%s n = c->len; %s %s w[n] = 0x80; if (n >= 56) { fn(w, c); %s } %s fn(w, c); c->done = 1; %s } %s return 0; }'%(ln,L(k,V+'[i]','0','16'),L('u32','w[i]','c->b[i]','n'),L(k,V+'[i]','0','16'),'for (%s i = 0; i < 8; i++) w[56 + i] = (u8)((c->total << 3) >> (56 - i * 8));'%fi,L('u32','c->b[i]','0','64'),L(i2,'o[i]','((u8*)c->h)[i]','32'))
  P.append(s)
C('00b8a930','P2CxPh',*P)
if __name__=='__main__': main()
