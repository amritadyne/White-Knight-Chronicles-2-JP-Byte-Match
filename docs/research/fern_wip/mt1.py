from mab import *; F.clear()
from mam import main
import itertools as it
CB='struct Cb { int x[2]; u32* p; %s};\nstruct __attribute__((aligned(128))) T { char x[80]; int a[256]; };\nstruct Hv { u8 i; signed char n; u8 t, o; };\n'
BO=[]
SM=['s << 8 & 0xff00','((s & 255) << 8)']
N='((h->n << 4) & 0xff0)'
V1=['(%s) | (%s | h->t)'%(SM[1],N),'%s | h->t | (%s)'%(N,SM[1]),'%s | (h->t | (%s))'%(N,SM[1])]
V2=['((o & 0x7fffffff) + h->o) | (o & 0x80000000)','(o & 0x80000000) | (h->o + (o & 0x7fffffff))']
SS='t->a[h->i + 128] = 1; t->a[h->i + 144] = 0; '
for a in V1:
 for b in V2:
  D=dict(v1='u32 v1 = %s;'%a,v2='u32 v2 = %s;'%b,r1='u32 r1 = (h->i * 4 + 5952) | 0x40000;',r2='u32 r2 = (h->i * 4 + 5760) | 0x40000;')
  for pm in it.permutations(D):
   if pm[0]=='r2' and pm[1]=='v2': continue
   for w in ('u32* p = c->p; u32* q = p + 2; c->p = q + 2; p[1] = v1; p[0] = r1; q[1] = v2; q[0] = r2;','u32* p = c->p; p[0] = r1; p[1] = v1; p += 2; p[0] = r2; p[1] = v2; c->p = p + 2;'):
    BO.append(CB%''+'void f(T* t, Cb* c, Hv* h, u32 s, u32 o) { %s %s %s }'%(SS,' '.join(D[x] for x in pm),w))
  for cw in ('q[1] = b; q[0] = a; p = q + 2;','q[0] = a; q[1] = b; p = q + 2;','p = q + 2; q[0] = a; q[1] = b;','p = q + 2; q[1] = b; q[0] = a;'):
   for od in (0,1):
    c2='inline void w(u32 a, u32 b) { u32* q = p; %s } '%cw
    BO.append(CB%c2+'void f(T* t, Cb* c, Hv* h, u32 s, u32 o) { %s c->w((h->i * 4 + 5952) | 0x40000, %s); c->w((h->i * 4 + 5760) | 0x40000, %s); }'%(SS,a,b))
    BO.append(CB%''+'struct Cl { u32* p; %s};\nvoid f(T* t, Cb* c, Hv* h, u32 s, u32 o) { %s Cl l; l.p = c->p; l.w((h->i * 4 + 5952) | 0x40000, %s); l.w((h->i * 4 + 5760) | 0x40000, %s); c->p = l.p; }'%(c2,SS,a,b))
C('00b40f7c','P1TP2CbP2Hvjj',*BO)
if __name__=='__main__': main()
