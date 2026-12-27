from gt import *
import itertools
G='/home/user/land/src/game/'
t=open(G+'hkpCachingShapePhantom_cast.cpp').read().replace('fn_00e6b100','fn_00e03570')
t=t.replace('struct Det { Agent* agent; hkpCollidable* c; };','struct Det { hkpCollidable* c; };')
a='  hkArray<Det>& det = t->det;'; i=t.index(a); j=t.index('}\n}',i)
L=['  hkpCollisionDispatcher* disp = t->world->disp; hkArray<Det>& det = t->det; for (int i = det.n - 1; i >= 0; i--) { const hkpCollidable& c = *det[i].c; disp->getCast(t->collidable.shape->type, c.shape->type)(t->collidable, c, lin, cast, start); }\n}',
 '  hkArray<Det>& det = t->det; hkpCollisionDispatcher* disp = t->world->disp; for (int i = det.n - 1; i >= 0; i--) { const hkpCollidable& c = *det[i].c; disp->getCast(t->collidable.shape->type, c.shape->type)(t->collidable, c, lin, cast, start); }\n}',
 '  hkpCollisionDispatcher* disp = t->world->disp; hkArray<Det>& det = t->det; for (int i = det.n - 1; i >= 0; i--) { Det& d = det[i]; int ta = t->collidable.shape->type; int tb = d.c->shape->type; Cast f = disp->getCast(ta, tb); f(t->collidable, *d.c, lin, cast, start); }\n}',
 '  hkpCollisionDispatcher* disp = t->world->disp; hkArray<Det>& det = t->det; for (int i = det.n - 1; i >= 0; i--) { Det& d = det[i]; const int ta = t->collidable.shape->type; const hkpCollidable* c = d.c; const int tb = c->shape->type; Cast f = disp->getCast(ta, tb); f(t->collidable, *c, lin, cast, start); }\n}']
O=[]
for l in L:
    u=t[:i]+l+t[j+3:]
    for c in [0,1]:
        v=u
        if c: v=v.replace('  hkAabb aabb;','  const hkpCollidable& col = t->collidable; hkAabb aabb;',1).replace('(&t->collidable)->shape->get','col.shape->get').replace('t->collidable.shape->type','col.shape->type').replace('(t->collidable, ','(col, ')
        O.append(v)
V('00e03570',O,show=1500)
