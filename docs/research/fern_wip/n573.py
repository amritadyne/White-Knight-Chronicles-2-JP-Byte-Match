import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n572 import *
B1=B0_; J=[]
T1=re.search(r'struct Cv_01033f74 \{[^\n]*\n',B1).group(0)
CS={'a':A('struct Nc {}; struct Cv_A { void* a; int b; Cv_A(Nc) {} Cv_A() { a = (void*)fn_00b95b68(); b = fn_00b97b68(); } }; static inline Cv_A mcvv() { return Cv_A(); }\n'),
'b':A('struct Nc {}; struct Cv_A { void* a; int b; Cv_A(Nc) {} Cv_A() { a = (void*)fn_00b95b68(); b = fn_00b97b68(); } }; static inline Cv_A mcvv() { Cv_A c; return c; }\n')}
PS2=dict(PS); PS2['g']=A('cv = Cv_A(); const Lc_A* p = l.gl();'); PS2['h']=A('const Cv_A t_; cv.a = t_.a; cv.b = t_.b; const Lc_A* p = l.gl();'); PS2['i']=A('const Lc_A* p; { Cv_A t_; cv.a = t_.a; cv.b = t_.b; } p = l.gl();')
ZP=[' '.join(p) for p in itertools.permutations(['g = 0;','cs = 0;','pl = 0;','mi = 0;'])]
for (cn,c),(pn,p),z in itertools.product(CS.items(),PS2.items(),(ZP[0],ZP[7])):
  t=B1.replace(T1,c).replace(P0,p).replace(', in(i) {',', in(i), cv(Nc()) {').replace(Z0,z)
  J.append((t,'C'+cn+pn+z[0]))
for (cn,c),pn,z in itertools.product(CC.items(),'dei',ZP):
  t=B1.replace(P0,PS2[pn]).replace(CVV,c).replace(Z0,z)
  if pn=='i': t=t.replace('{ Cv_01033f74 t_;','{ Cv_01033f74 t_ = mcvv();')
  J.append((t,cn+pn+''.join(x[0] for x in z.split('; '))))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); print([(z[1][:200],J[z[2]][1]) for z in r if z[0]>9000][:2]); open(S+'/mpc.cpp','w').write(J[r[0][2]][0])
