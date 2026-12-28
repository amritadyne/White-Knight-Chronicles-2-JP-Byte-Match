import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n568 import *
sy='_ZN11Mp_01033f74C1Ejb'; J=[]
for dr,ct in itertools.product(('Fb_A','B0_A'),(' : @B(r), in(i) { ',' : @B(r) { in = i; ')):
  t=b[:i].replace(m.group(0),FB+A('struct Mp_A : @B { ').replace('@B',A(dr)))
  t=t.replace(A('void init(const Li_A& l); };'),A('Mp_A(u32 r, bool i); virtual ~Mp_A(); void init(const Li_A& l) ')+body+' };')
  t+=A('Mp_A::Mp_A(u32 r, bool i)'+ct.replace('@B',dr)+'Li_A l("C"); init(l); }\n// as .%s '%sy)+a+'\n'
  J.append((t,dr[0]+str(ct.count('in = i'))))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); open(S+'/mpc.cpp','w').write(J[r[0][2]][0])
