import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n571 import *
B0_=J[0][0]; J=[]
P0=A('cv = mcvv(); const Lc_A* p = l.gl();'); assert P0 in B0_
Z0=re.search(r'g = 0;[^\n]*mi = 0;|(?:\w+ = 0;\s*){4}',B0_).group(0); print(Z0)
PS={'0':P0,'a':A('Cv_A t_ = mcvv(); cv = t_; const Lc_A* p = l.gl();'),'b':A('const Lc_A* p; cv = mcvv(); p = l.gl();'),'c':A('cv = mcvv(); const Lc_A* p = fn_00b90cf0();'),'d':A('Cv_A t_ = mcvv(); cv.a = t_.a; cv.b = t_.b; const Lc_A* p = l.gl();'),'e':A('void* x_ = (void*)fn_00b95b68(); int y_ = fn_00b97b68(); cv.a = x_; cv.b = y_; const Lc_A* p = l.gl();'),'f':A('const Cv_A& t_ = mcvv(); cv = t_; const Lc_A* p = l.gl();')}
CVV=re.search(r'static inline Cv_01033f74 mcvv[^\n]*',B0_).group(0)
CC={'0':CVV,'1':A('static inline Cv_A mcvv() { Cv_A c = { (void*)fn_00b95b68(), fn_00b97b68() }; return c; }'),'2':A('static inline Cv_A mk2v(void* x, int y) { Cv_A c; c.a = x; c.b = y; return c; } static inline Cv_A mcvv() { void* x = (void*)fn_00b95b68(); return mk2v(x, fn_00b97b68()); }'),'3':A('static inline Cv_A mcvv() { Cv_A c; c.a = 0; c.b = 0; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }')}
VS={'0':'','1':'v'}
for (pn,p),(cn,c),vr in itertools.product(PS.items(),CC.items(),(0,1)):
  t=B0_.replace(P0,p).replace(CVV,c)
  if vr: t=t.replace('try {',A('const Cv_A& v_ = cv; try {'),1).replace(')0, cv)',')0, v_)').replace('0, cv)','0, v_)')
  J.append((t,pn+cn+str(vr)))
for perm in itertools.permutations(['g = 0;','cs = 0;','pl = 0;','mi = 0;']): J.append((B0_.replace(Z0,' '.join(perm)),'Z'+''.join(x[0] for x in perm)))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); open(S+'/mpc.cpp','w').write(J[r[0][2]][0])
