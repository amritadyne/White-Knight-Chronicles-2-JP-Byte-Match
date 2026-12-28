import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n430; from n430 import *
x='_010264c0'; b0=ew(x,'char').replace(' ~Sx%s() { tidy(true); }'%x,''); J=[]
AP=('s.appendi(8, 0)','s.ap(8, 0)',('char* bg()','Sx@& ap(u32 n, char c) { if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen(); u32 k; if (0 < n && growi(k = m_n + n)) { chassign(m_n, n, c); eos(k); } return *this; } char* bg()'.replace('@',x)))
b0=b0.replace(AP[0],AP[1]).replace(*AP[2])
FL={'sw':None}
CNT={'u':'','i':('u32 n = d - &*s.bg(); if (0 < n && n != fn','int n = d - &*s.bg(); if (0 < (u32)n && (u32)n != fn')}
LOOP={'for':'','while':('for (;;) {','while (true) {'),'brk':('return false; } } }','return false; } } return false; }')}
NCL={'3r':'','nob':('case 0: wr = false;\n    case 1:','case 0: wr = false; case 1:')}
AI={'n':'','ai':('Sx@& ap(u32 n','__attribute__((always_inline)) Sx@& ap(u32 n'),}
for c,l,a in itertools.product(CNT,LOOP,AI):
  t=b0
  for q in (CNT[c],LOOP[l],AI[a]):
    if q: u,w=[z.replace('@',x) for z in q]; assert u in t,u; t=t.replace(u,w)
  J.append((t,(c,l,a)))
s='_ZN11Fb_010264c0IcE4endwEv'
if __name__=='__main__':
  r=run('010264c0',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:900] if q[0]>9000 else '') for q in r]); open(S+'/w51.cpp','w').write(J[r[0][2]][0])
