from gt import *
import itertools
t=open(S+'/gm/best_00dcd51c.txt').read()
i=t.index('hkpCdBody n(&a);'); print(t[i-200:i+330])
A='hkpCdBody n(&a); n.setShape(s->bounding, 0xffffffff);'; B='ClosestCollector c;'; assert A in t and B in t
k=t.index(A); e=t.index(B)+len(B)
P=[A+' '+B,B+' '+A,'hkpCdBody n(&a); '+B+' n.setShape(s->bounding, 0xffffffff);',A+' '+B+' hkpCdPointCollector* p = &c;',A+' '+B+' hkpCdPointCollector& p = c;']
O=[]
for p,ct,o in itertools.product(P,['hkpCdBody(const hkpCdBody* p) : motion(p->motion), parent(p) {}','hkpCdBody(const hkpCdBody* p) { parent = p; motion = p->motion; }','hkpCdBody(const hkpCdBody* p) { motion = p->motion; parent = p; }','hkpCdBody(const hkpCdBody* p) : parent(p), motion(p->motion) {}'],[('b->x','b->x'),('t->mgr); ','t->mgr); ')]):
    u=t[:k]+p+t[e:]
    if '* p = ' in p: u=u.replace('(n, b, in, c, &c)','(n, b, in, *p, p)')
    if '& p = ' in p: u=u.replace('(n, b, in, c, &c)','(n, b, in, p, &p)')
    u=u.replace('hkpCdBody(const hkpCdBody* p) : motion(p->motion), parent(p) {}',ct); O.append(u)
V('00dcd51c',O,show=1200)
