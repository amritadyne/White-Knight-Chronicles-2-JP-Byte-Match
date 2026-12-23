import g2; from g2 import *
from chain import *
B2='struct E { int a, b, c; };\nvoid f(Ar<E>* t, const E& e) { t->push(e); }\n// as ._Z1fP2ArI1EERKS0_ 00c7a838\n'
for l,s in list(F['00c7a838']):
    if l[:2] in('r0','r1'): F['00c7a838'].append((l+'e',s[:s.index('struct E {')]+B2))
if __name__=='__main__':
    flags(['-O3','-fno-sched-interblock']); go('00c7a838',F['00c7a838'],12,50)
