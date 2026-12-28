import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e03570'; x=open(S+'/x9_%s.cpp'%a).read(); i=x.index('  const hkpCollisionDispatcher* disp'); h=x[:i]; J=[]
D='const hkpCollisionDispatcher* disp = t->world->disp; '; A='hkArray<hkpCollidable*>& det = t->det; '
CS=['(*col)','t->collidable','col[0]','(*t).collidable','(*(const hkpCollidable*)(u32)col)','(*(&t->collidable))','(*c2)']
for c1,c2 in itertools.product(CS,CS):
 for n in ('int n = det.n; for (int i = n - 1; i >= 0; i--) {','for (int i = det.n - 1; i >= 0; i--) {'):
  for b in ('const hkpCollidable* c = det[i]; Cast f = disp->getCast(C1.shape->type, c->shape->type); f(C2, *c, lin, cast, start);','const hkpCollidable* c = det[i]; disp->getCast(C1.shape->type, c->shape->type)(C2, *c, lin, cast, start);'):
     pre='const hkpCollidable* c2 = col; ' if 'c2' in c1+c2 else ''
     J.append((h+'  '+D+A+pre+n+' '+b.replace('C1',c1).replace('C2',c2)+' }\n}\n',(c1,c2,n[:12],b[30:60])))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
