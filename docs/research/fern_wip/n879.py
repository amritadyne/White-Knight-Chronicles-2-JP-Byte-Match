import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n878 import *
from n868 import IS
DM="struct Dm { ~Dm() {} };\nstruct Dn { u32 a; ~Dn() { a = 0; } };\n"
X2=dict(X)
X2.update({
'dm':R((IS,"      { Dm dm; gs.insert(o -= *q, 1, ','); }\n")),
'dn':R((IS,"      { Dn dm; gs.insert(o -= *q, 1, ','); }\n")),
'dl':R(('  char pt[3];','  Dm dl;\n  char pt[3];')),
'do':R(("    const char* q = g.cstr();","    Dm dl;\n    const char* q = g.cstr();")),
'tr2':R((IS,"      try { gs.insert(o -= *q, 1, ','); } catch (...) { }\n")),
})
def mk2(f,n=31):
  t=fp(OA,n,f); i=t.index('Oi_%s Np_%s::fput('%(AP,AP)); return t[:i]+DM+t[i:]
if __name__=='__main__':
  J=[]
  for x in X2:
   for y in ('0','qo'):
     for n in (1,31):
      try: J.append((mk2(lambda t:X2[x](spl(1)(Y[y](V['psg'](t)))),n),'%s/%s/%d'%(x,y,n)))
      except AssertionError: print('A',y,x)
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]);open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
