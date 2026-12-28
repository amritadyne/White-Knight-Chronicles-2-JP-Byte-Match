import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n580 import *
NT_=T.replace('#define XS_TIDY_CALL\n','').replace('s.append(n, E())','s.appendi(n, E())')
D2={'0':'  ~Bs() { tidy(true); }','x':'  ~Bs() { if (BUF <= m_r) this->al.deallocate(u.p, m_r + 1); }'}
J=[]
for tc,f,d,l,cp,x,n in itertools.product((0,1),'1',DD,'0123','01',('','throw() '),('u32','int')):
  T=NT_; import n580; n580.T=NT_ if tc==0 else NT_.replace('#include "wkc2_x','#define XS_TIDY_CALL\n#include "wkc2_x')
  J.append((mk(f,d,l,cp,x,None,n),str(tc)+f+d+l+cp+x[:1]+n[0]))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:12]); open(S+'/tp.cpp','w').write(J[r[0][2]][0])
