from hv1 import *; import re
b=open(S+'/hp/ifc.cpp').read(); init('00fb5628',b)
m=re.search(r'\{ Az<float> T_\(K\); fit\([^;]*; \}|\{ Az<float> T_; T_ = K; fit\([^;]*; \}',b).group(0); print(m)
G='fit(%s, P, T_, 0, p, %s, nn, U, Q);'
J=[(b,'0')]
for t0 in ('Az<float> T_(K); ','Az<float> T_; T_ = K; '):
  for f in ('{ const int m_ = n - 1; @%s }'%(G%('m_','tol')),'{ @const int m_ = n - 1; %s }'%(G%('m_','tol')),'const int m_ = n - 1; { @%s }'%(G%('m_','tol')),'{ @const float t_ = tol; const int m_ = n - 1; %s }'%(G%('m_','t_')),'{ @const int m_ = n - 1; const float t_ = tol; %s }'%(G%('m_','t_')),'{ @%s }'%(G%('P.n - 1','tol')),'{ @%s }'%(G%('K.n - 1','tol')),'{ @%s }'%(G%('T_.n - 1','tol')),'{ @wf_(n - 1, P, T_, p, tol, nn, U, Q); }','{ @wf_(n, P, T_, p, tol, nn, U, Q); }','{ wg_(n, P, K, p, tol, nn, U, Q); }','{ wg_(n - 1, P, K, p, tol, nn, U, Q); }'):
    x=b.replace(m,f.replace('@',t0))
    pre=''
    if 'wf_(' in f: pre='static inline void wf_(int n, Az<Fv>& P, Az<float>& T_, int p, float tol, int& nn, Az<float>& U, Az<Fv>& Q) { %s }\n'%(G%('n' if 'n - 1' in f else 'n - 1','tol'))
    if 'wg_(' in f: pre='static inline void wg_(int n, Az<Fv>& P, Az<float>& K, int p, float tol, int& nn, Az<float>& U, Az<Fv>& Q) { %s %s }\n'%(t0,G%('n' if 'n - 1' in f else 'n - 1','tol'))
    J.append((x.replace('void wfit(',pre+'void wfit('),(t0[:16],f[:70])))
R=ev(J,out='hp/ifd',top=8)
