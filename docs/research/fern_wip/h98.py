from h69 import *
W='#include "wkc2.h"\n'
T={}
for pt,ft,tt,(i,b),r in itertools.product(('int','short','u32'),('u16','s16'),('void*','u32','X*'),enumerate(['if (a->flag) { a->flag = 0; A1 A2 a->e4 = 0; }','if (!a->flag) return; a->flag = 0; A1 A2 a->e4 = 0;']),(0,1,2)):
  A1='fn_0004e4d4(w, t, a->cc, a->o->x, a->o->y);'; A2='fn_000506a0(w, t, a->cc, a->x, a->y, 0.15f, 8);'
  if r==1: A1='O* o = a->o; '+A1.replace('a->o->','o->')
  if r==2: A1=A1.replace('a->o->x','(short)a->o->x').replace('a->o->y','(short)a->o->y'); A2=A2.replace('a->x','(short)a->x').replace('a->y','(short)a->y')
  T[f'{pt[0]}{ft[0]}{tt[0]}{i}{r}']=W+f'struct X; struct W {{ char p[404]; {tt} t; }}; struct O {{ char p[15180]; {ft} x, y; }}; struct A {{ char p[36]; O* o; char q[164]; u32 cc; char r[12]; {ft} x, y; u32 z; u32 e4; bool flag; }};\nextern "C" {{ void fn_0004e4d4(W*, {tt}, u32, {pt}, {pt}); void fn_000506a0(W*, {tt}, u32, {pt}, {pt}, float, int);\nvoid fn_00797db0(A* a, W* w) {{ {tt} t = w->t; '+b.replace('A1',A1).replace('A2',A2)+' } }\n'
sv(0x797db0,T,6)
