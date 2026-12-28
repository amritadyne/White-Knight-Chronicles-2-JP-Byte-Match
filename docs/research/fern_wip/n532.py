import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; b=open(S+'/z_s_ini.cpp').read()
J=[]
T=[('Lc* fn_00b90cf0();','Lc* fn_00b90cf0() throw();'),('int fn_00b95b68();','int fn_00b95b68() throw();'),('int fn_00b97b68();','int fn_00b97b68() throw();'),('fn_00bada44(void* p) throw();','fn_00bada44(void* p);')]
SL='extern "C" u32 sl_(const char*) %s __asm__("fn_00b93984");\n'
for m in range(16):
  for sl in (None,'','throw()'):
    t=b
    for i,(x,y) in enumerate(T):
      if m>>i&1: assert x in t; t=t.replace(x,y)
    if sl is not None: t=t.replace('fn_00b93984(','sl_(').replace('struct Cv {',SL%sl+'struct Cv {')
    J.append((t,'%x'%m+str(sl)))
r=run('01042f04','_ZN11Np_01042f044initEv',J,['-O2']); print([(z[0],J[z[2]][1]) for z in r][:20]); open(S+'/z2.cpp','w').write(J[r[0][2]][0])
