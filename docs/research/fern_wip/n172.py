import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e03570'; s=open('src/game/hkpCachingShapePhantom_cast.cpp').read().split('// as')[0].replace('fn_00e6b100','fn_'+a).replace('hkpCachingShapePhantom::','hkpSimpleShapePhantom::').replace('hkArray<Det> det','hkArray<hkpCollidable*> det')
i=s.index('  hkArray<Det>& det'); J=[]
for d in ('const hkpCollisionDispatcher* disp = t->world->disp;','hkpCollisionDispatcher* disp = t->world->disp;'):
 for ord in (0,1):
  for l in ('for (int i = det.n - 1; i >= 0; i--) { const hkpCollidable* c = det[i]; Cast f = disp->getCast(t->collidable.shape->type, c->shape->type); f(t->collidable, *c, lin, cast, start); }','for (int i = det.n - 1; i >= 0; i--) { hkpCollidable* c = det[i]; disp->getCast(t->collidable.shape->type, c->shape->type)(t->collidable, *c, lin, cast, start); }','for (int i = det.n - 1; i >= 0; i--) { const hkpCollidable& c = *det[i]; int ta = t->collidable.shape->type; int tb = c.shape->type; Cast f = disp->getCast(ta, tb); f(t->collidable, c, lin, cast, start); }'):
   q='  '+(d+' hkArray<hkpCollidable*>& det = t->det; ' if ord==0 else 'hkArray<hkpCollidable*>& det = t->det; '+d)+l+'\n}\n'
   for half in ('float half = t->world->in->tol() * 0.5f; (&t->collidable)->shape->getAabb(tr, half + input.start, aabb);','(&t->collidable)->shape->getAabb(tr, t->world->in->tol() * 0.5f + input.start, aabb);','float half = t->world->in->tol() * 0.5f; t->collidable.shape->getAabb(tr, half + input.start, aabb);'):
     J.append((s[:i].replace('float half = t->world->in->tol() * 0.5f; (&t->collidable)->shape->getAabb(tr, half + input.start, aabb);',half)+q,(d[:9],ord,l[:70],half[:20])))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
