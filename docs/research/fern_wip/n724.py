import os,sys; S=os.environ['S']; sys.path.insert(0,S); import dsq
t=open(S+'/nb_0104e458.cpp').read()
F=['{ int k_ = nf + 1; k_++; }','{ int a_ = nf, b_ = 1; a_ = a_ + b_; }','{ u32 a_ = nf; int b_ = 1; int c_ = 2; b_ = a_ + c_; }','{ int a_ = 0; int b_ = 1; }']
r,J=dsq.go('0104e458',t,['-O2'],'nf',r'static inline int gl\(',(1,2,3,4,5,7),12,F); open(S+'/dq_0104e458.cpp','w').write(J[r[0][2]][0])
