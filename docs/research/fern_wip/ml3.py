import ml1; from ml1 import cb
from mab import *; F.clear()
from mam import main
import itertools as it
P=[];Q=[]
CB=lambda o,h: cb(o).split(' struct X')[0]+'\nstruct S { int y; int v4; int v; int z; }; struct T; %s\n'%h
A='S* z = (S*)t + i; z += 21;'
H1='union Hv { int v; u8 b[4]; struct { u32 f0 : 8, f1 : 8, f2 : 8, f3 : 8; } f; u16 s; };'
H2='union Hv { int v; u8 b[4]; struct { u32 a : 8, b : 8, c : 8, d : 8; } f; u16 s; };\nstatic inline u32 m(u32 v, u32 s) { return (v & 255) << s; }'
H3='union Hv { int v; signed char b[4]; u16 s; };'
for o in (0,1):
 for h,fm in ((H1,'k->f.f%d << %d'),(H2,'m(k->b[%d], %d)'),(H3,'(u8)k->b[%d] << %d'),(H3,'(k->b[%d] & 255) << %d'),(H1,'(u32)k->f.f%d << %d')):
  for tail in range(2):
   for e in it.permutations((0,1,2,3)):
    t={0:'k->b[0]' if h!=H3 else '(u8)k->b[0]',1:fm%(1,8),2:fm%(2,16),3:fm%(3,12)}
    ex='%s | %s | %s | %s'%tuple(t[i] for i in e) if not tail else '(%s | %s) | (%s | %s)'%tuple(t[i] for i in e)
    P.append(CB(o,h)+'void f(T* t, Cb* c, u32 i, Hv* k) { %s if (z->v == k->v) return; z->v = k->v; c->w(((i & 255) * 32 + 6664) | 0x40000, %s); }'%(A,ex))
  for e in ('(k->s | 0x2000) | %s | %s'%(fm%(2,16),fm%(3,24)),'%s | (k->s | 0x2000) | %s'%(fm%(2,16),fm%(3,24))):
   Q.append(CB(o,h)+'void f(T* t, Cb* c, u32 i, Hv* k) { %s if (z->v4 == k->v) return; z->v4 = k->v; c->w(((i & 255) * 32 + 6676) | 0x40000, %s); }'%(A,e))
C('00b45e64','P1TP2CbjP2Hv',*P); C('00b45ed8','P1TP2CbjP2Hv',*Q)
if __name__=='__main__': main()
