import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n570 import *
J=[]
old=re.search(r'struct Cv_01033f74 \{.*?\n',b).group(0); print(old)
MCV={'0':'struct Cv_A { void* a; int b; }; static inline Cv_A mcvv() { Cv_A c; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }\n',
'1':'struct Cv_A { void* a; int b; }; struct Cw_A : Cv_A { Cw_A() { a = (void*)fn_00b95b68(); b = fn_00b97b68(); } }; static inline Cv_A mcvv() { return Cw_A(); }\n'}
for mc,v,ai,cvs in itertools.product(MCV,(0,),(1,3),('cv = mcvv();','cv = l.gc();')):
  t=mk1(1,ai,v).replace(old,A(MCV[mc]))
  t=re.sub(r'static inline Cv_01033f74 mcv\(\) \{[^\n]*?return c; \}','',t)
  t=re.sub(r'cv = Cv_01033f74\(\);',cvs,t); t=t.replace(A('return Cv_A();'),'return mcvv();')
  J.append((t,'%s%d%d%s'%(mc,v,ai,cvs[5])))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); open(S+'/mpc.cpp','w').write(J[r[0][2]][0])
