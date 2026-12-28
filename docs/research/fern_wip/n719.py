import os,sys; S=os.environ['S']; sys.path.insert(0,S); import dsq
t=open(S+'/lt_0104e458.cpp').read()
F=['{ u32 k_ = nf; k_++; }','{ int k_ = p[0] + p[1]; k_++; }','{ int k_ = l.got; k_++; }','if (0) nf = 1;','if (0) l.got = 1;','{ u32 q_ = 0; for (; q_ < 0; q_++) ; }','if (nf) ;']
r,J=dsq.go('0104e458',t,['-O2'],'nf',r'static inline int gl\(',(1,2,4),12,F); open(S+'/dq_0104e458.cpp','w').write(J[r[0][2]][0])
F=['{ u32 k_ = st; k_++; }','if (0) st = 1;','if (0) l.got = 1;','if (0) f.got = 1;','if (st) ;','{ bool g_ = l.got; g_ = !g_; }']
r,J=dsq.go('0104e458',t,['-O2'],'nf',r'Ii_0104e458 Tg_0104e458::',(1,2,4),12,F)
t=open(S+'/lt_0102fb0c.cpp').read()
F=['{ int k_ = p[0] + p[1]; k_++; }','if (0) nf = 1;','if (0) l.got = 1;','if (nf) ;','{ u32 q_ = 0; for (; q_ < 0; q_++) ; }']
r,J=dsq.go('0102fb0c',t,['-O2'],'nf',r'int gl_0102fb0c\(',(1,2,3,4,6),12,F); open(S+'/dq_0102fb0c.cpp','w').write(J[r[0][2]][0])
t=open(S+'/gi_0102dda8.cpp').read()
F=['{ u32 k_ = lo + hi; k_++; }','if (0) v = 1;','if (0) l.got = 1;','if (lo) ;','{ u32 q_ = 0; for (; q_ < 0; q_++) ; }']
r,J=dsq.go('0102dda8',t,['-O2'],'nf',r'u32 Tg_0102dda8::',(1,2,3,4),12,F); open(S+'/dq_0102dda8.cpp','w').write(J[r[0][2]][0])
