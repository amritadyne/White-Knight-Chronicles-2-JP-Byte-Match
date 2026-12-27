from gt import *
import itertools
exec(open(S+'/g27.py').read().split("L=[")[0].split('from gt import *',1)[1])
O=[]
D=['const hkpCollidable& col = t->collidable;','const hkpCollidable* cp = &t->collidable; const hkpCollidable& col = *cp;','hkpCollidable* cp = &t->collidable; const hkpCollidable& col = *cp;']
for d,s1,s2,s3,dp,b in itertools.product(D,['col.shape','t->collidable.shape','(&t->collidable)->shape'],['col.shape','t->collidable.shape','(&t->collidable)->shape'],['col','t->collidable','*&t->collidable'],['hkpCollisionDispatcher* disp = t->world->disp; '],['disp->getCast(%s->type, det[i].c->shape->type)(%s, *det[i].c, lin, cast, start);','const hkpCollidable* c = det[i].c; const int ta = %s->type; const int tb = c->shape->type; disp->getCast(ta, tb)(%s, *c, lin, cast, start);']):
    u=t[:i]+'  '+dp+'hkArray<Det>& det = t->det; for (int i = det.n - 1; i >= 0; i--) { '+b%(s2,s3)+' }\n}'+t[j+3:]
    O.append(u.replace('  hkAabb aabb;','  '+d+' hkAabb aabb;',1).replace('(&t->collidable)->shape->get',s1+'->get'))
V('00e03570',O,show=900)
u=open(G+'hkpCachingShapePhantom_cast.cpp').read().replace('fn_00e6b100','fn_00e6c6a8').replace('(Phantom* t, const hkVector4& position,','(Phantom* t, const hkTransform& xf,')
a='hkTransform& tr = t->tr; tr.c[3] = position;'; assert a in u
C=['tr.c[0] = xf.c[0]; tr.c[1] = xf.c[1]; tr.c[2] = xf.c[2]; tr.c[3] = xf.c[3];','tr.c[0] = xf.c[0]; tr.c[1] = xf.c[1]; tr.c[2] = xf.c[2]; tr.c[3] = position;','hkVector4 *d = tr.c; const hkVector4* s = xf.c; hkVector4 x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w;']
O=[]
for c in C:
    O+=[u.replace(a,'const hkVector4& position = xf.c[3]; hkTransform& tr = t->tr; '+c),u.replace(a,'hkTransform& tr = t->tr; const hkVector4& position = xf.c[3]; '+c)]
    if 'position' not in c: O+=[u.replace(a,'hkTransform& tr = t->tr; '+c+' const hkVector4& position = xf.c[3];'),u.replace(a,'hkTransform& tr = t->tr; '+c).replace('position','xf.c[3]')]
V('00e6c6a8',O,show=900)
