import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e03570'; x=open(S+'/x9_%s.cpp'%a).read(); i=x.index('  const hkpCollisionDispatcher* disp'); h=x[:i]; J=[]
D='const hkpCollisionDispatcher* disp = t->world->disp; '; A='hkArray<hkpCollidable*>& det = t->det; '
for pre in ('int n = det.n; ',''):
 for lp in ('for (int i = n - 1; i >= 0; i--) {','int i = n - 1; while (i >= 0) {','for (int i = n; --i >= 0; ) {'):
  for b in ('const hkpCollidable* c = det[i]; Cast f = disp->getCast((*col).shape->type, c->shape->type); f((*col), *c, lin, cast, start);','const hkpCollidable* c = det[i]; int ta = col->shape->type; int tb = c->shape->type; Cast f = disp->getCast(ta, tb); f((*col), *c, lin, cast, start);','const hkpCollidable& c = *det[i]; Cast f = disp->getCast((*col).shape->type, c.shape->type); f((*col), c, lin, cast, start);'):
   for dc in (D+A,A+D):
    for hh in (h,h.replace('hkTransform& tr = t->tr; tr.c[3]','t->tr.c[3]').replace('getAabb(tr','getAabb(t->tr')):
     l=lp if pre else lp.replace('= n','= det.n')
     J.append((hh+'  '+dc+pre+l+' '+b+(' i--;' if 'while' in lp else '')+' }\n}\n',(pre,lp,b[:60],dc[:9],hh==h)))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
