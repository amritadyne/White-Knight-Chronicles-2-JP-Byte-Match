from ie2 import *; import itertools
init('00e5c8e4',B1(I1)); J=[]
V=I1[:4]; e1=I1[4:7]; e3=[I1[7]]; e4=[I1[8]]; e2=I1[9:12]; e6=[I1[12]]
for order in itertools.permutations(('V','1','2','34','6'),5):
  for mask in range(16):
    x=t1; D={'V':V,'1':e1,'2':e2,'34':e3+e4,'6':e6}
    D=dict(D)
    if mask&1: x=x.replace('hkpConstraintAtom(9) {}','hkpConstraintAtom(9) { en = false; f4 = 0.01f; f8 = 0.02f; }'); D['1']=[]
    if mask&2: x=x.replace('hkpConstraintAtom(8) {}','hkpConstraintAtom(8) { en = false; i8 = 0.0f; i4 = 0.0f; }'); D['2']=[]
    if mask&4: x=x.replace('hkpConstraintAtom(12) {}','hkpConstraintAtom(12) { m_enabled = false; }'); D['6']=[]
    if mask&8: x=x.replace('hkpConstraintAtom(7) {}','hkpConstraintAtom(7) { en = false; }')
    J.append((x.replace('BODY',' '.join(s for o in order for s in D[o]).replace('@','m_atoms.')),(''.join(order),mask)))
ev(J,out='hp/ie4',top=6); s=open(S+'/hp/ie4.cpp').read(); show(s,w=150)
