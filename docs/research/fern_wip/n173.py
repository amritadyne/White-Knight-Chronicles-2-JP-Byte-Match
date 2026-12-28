import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e03570'; x=open(S+'/x9_%s.cpp'%a).read(); i=x.index('  const hkpCollisionDispatcher* disp'); J=[]
h=x[:i]
hc=h.replace('hkpCollidable collidable; int z[8]','struct CC : hkpCollidable {} collidable; int z[8]')
for cr in ('','const hkpCollidable* col = &t->collidable; ','const hkpCollidable& col0 = t->collidable; const hkpCollidable* col = &col0; '):
 C='(*col)' if cr else 't->collidable'
 for pos in (0,1,2):
  for l in ('for (int i = det.n - 1; i >= 0; i--) { const hkpCollidable* c = det[i]; int tb = c->shape->type; Cast f = disp->getCast(C.shape->type, tb); f(C, *c, lin, cast, start); }','for (int i = det.n - 1; i >= 0; i--) { Cast f = disp->getCast(C.shape->type, det[i]->shape->type); f(C, *det[i], lin, cast, start); }','for (int i = 0; i < det.n; i++) { const hkpCollidable* c = det[i]; Cast f = disp->getCast(C.shape->type, c->shape->type); f(C, *c, lin, cast, start); }','int n = det.n; for (int i = n - 1; i >= 0; i--) { const hkpCollidable* c = det[i]; Cast f = disp->getCast(C.shape->type, c->shape->type); f(C, *c, lin, cast, start); }'):
   for hh in (h,h.replace('(&t->collidable)->shape','col->shape')):
    if 'col->' in hh and not cr: continue
    d='const hkpCollisionDispatcher* disp = t->world->disp; '; ar='hkArray<hkpCollidable*>& det = t->det; '
    if pos==0: y=hh+'  '+cr+d+ar
    elif pos==1: y=hh+'  '+ar+d+cr
    else: y=hh.replace('  hkTransform& tr = t->tr;','  '+cr+'hkTransform& tr = t->tr;')+'  '+d+ar
    if 'col->' in hh and pos<2: continue
    J.append((y+l.replace('C.',C+'.').replace('f(C','f('+C)+'\n}\n',(cr[:22],pos,l[:80],'col->' in hh)))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
