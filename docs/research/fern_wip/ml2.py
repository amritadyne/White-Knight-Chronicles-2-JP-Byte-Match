import ml1; from ml1 import cb; from mk2 import c
from mab import *; F.clear()
from mam import main
import itertools as it
def fl(e,v):
  return []
P=[];Q=[]
CB=lambda o: cb(o).split(' struct X')[0]+'\nstruct S { int y; int v4; int v; int z; }; struct T; union Hv { int v; u8 b[4]; u16 s; };\n'
AT=('S* z = (S*)t + i; z += 21;','S* z = (S*)((char*)t + i * 16 + 336);','S* z = (S*)((char*)((S*)t + i) + 336);')
for o in (0,1):
 for a in AT:
  for e in it.permutations(('k->b[0]','(k->b[1] << 8 & 0xff00)','(k->b[2] << 16 & 0xff0000)','(k->b[3] << 12 & 0xff000)')):
   P.append(CB(o)+'void f(T* t, Cb* c, u32 i, Hv* k) { %s if (z->v == k->v) return; z->v = k->v; c->w(((i & 255) * 32 + 6664) | 0x40000, %s); }'%(a,' | '.join(e)))
  for e in it.permutations(('(k->s | 0x2000)','(k->b[2] << 16 & 0xff0000)','(k->b[3] << 24 & 0xff000000)')):
   Q.append(CB(o)+'void f(T* t, Cb* c, u32 i, Hv* k) { %s if (z->v4 == k->v) return; z->v4 = k->v; c->w(((i & 255) * 32 + 6676) | 0x40000, %s); }'%(a,' | '.join(e)))
C('00b45e64','P1TP2CbjP2Hv',*P); C('00b45ed8','P1TP2CbjP2Hv',*Q)
for a,k,m in (('00b23834',8,5),('00b23960',3,2)):
 C(a,'P1T',*['struct I { int x[3]; int k; int y[9]; u32 id; }; struct G { int x[5]; u32 n; I** p; }; struct T { int x[7]; u32 n; G** p; int y; u32 c[%d]; };\nvoid f(T* t) { %s }'%(m,b.replace('KK',str(k)).replace('ADD',q.replace('MM',str(m)))) for q in ('u32 i = q->id; u32* z = (u32*)t + i; z += 10; if (i < MM) ++*z;','u32* z = (u32*)t + q->id; z += 10; if (q->id < MM) ++*z;') for b in ('u32 n = t->n; G** p = t->p; for (u32 i = 0; i != n; i++, p++) { G* g = *p; for (u32 j = 0; j < g->n; j++) { I* q = g->p[j]; if (q->k == KK) { ADD } } }','for (u32 i = 0; i != t->n; i++) { G* g = t->p[i]; for (u32 j = 0; j < g->n; j++) { I* q = g->p[j]; if (q->k == KK) { ADD } } }','G** p = t->p; for (u32 i = 0; i != t->n; i++) { G* g = p[i]; for (u32 j = 0; j < g->n; j++) { I* q = g->p[j]; if (q->k == KK) { ADD } } }')])
# 416c4: fog/alpha
P=[]
for o in (0,1):
 for e in ('(u32)(k->a * S8) << 8 | k->b[3]','k->b[3] | (u32)(k->a * S8) << 8'):
  P.append(cb(o)+'union Cl { struct { float a; }; struct { int z; u8 b[4]; }; };\nvoid f(void* o, char* s, X* x) { Cl* k = (Cl*)(s + 16); x->cb()->w(0x41d8c, %s); }'%e.replace('S8','16777215.0f'))
C('00b416c4','PvPcP1X',*P)
# 40ca8/42020: scissor
W='struct R4 { u16 x, y, w, h; }; struct Q { char x[1936]; bool b1; char y[19]; char z[720]; bool d; char w[11]; R4 r; };\n'
P=[];P2=[]
for o in (0,1):
 for q in ('t->q.r.x = x; t->q.r.y = y; t->q.r.w = w; t->q.r.h = h;','t->q.r.h = h; t->q.r.x = x; t->q.r.y = y; t->q.r.w = w;'):
  for r in ('t->s.x = x; t->s.y = y; t->s.w = w; t->s.h = h;','t->s.h = h; t->s.x = x; t->s.y = y; t->s.w = w;'):
   for od in ('Q1 Q2 W B','W Q1 B Q2','Q2 W Q1 B','Q1 B Q2 W','Q2 Q1 B W','W Q2 Q1 B'):
    body=od.replace('Q1',q).replace('Q2',r).replace('B','t->q.d = true;').replace('W','x_->cb()->w3(0x808c0, w << 16 | x, h << 16 | y);')
    st=W.replace('char x[1936]; bool b1; char y[19]; char z[720]','char x[2676]')
    P.append(cb(o)+st+'struct T { char p[68]; R4 s; char z[644]; Q q; };\nvoid f(T* t, X* x_, int x, int y, int w, int h) { %s }'%body)
C('00b40ca8','P1TP1Xiiii',*P)
if __name__=='__main__': main()
