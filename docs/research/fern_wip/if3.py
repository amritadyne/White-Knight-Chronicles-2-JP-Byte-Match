from if2 import As,x4; from if1 import *
b=open(S+'/hp/if2.cpp').read()
A='K[i] = par[i]; P[i].x = v_[0]; P[i].y = v_[1]; P[i].z = v_[2]; P[i].w = v_[3]; v_ += 4;'; assert A in b
C='{ const Fv* q = Q.d; Fv* c = ct; for (int i = 0; i < *nc; i++) *c++ = *q++; }'
F='const float* v_ = (const float*)pts; for (int i = 0; i < n; i++) { K[i]'; 
L='for (int i = 0; i < n; i++) { '; W='const float* v_ = (const float*)pts; '
fs=['v_[%d]','(*v_++)']
LS=[]
for h in (W+L,W+'const float* k_ = par; '+L):
  for k in ('K[i] = par[i]; ','K[i] = *par++; '):
   for body in ('P[i].x = v_[0]; P[i].y = v_[1]; P[i].z = v_[2]; P[i].w = v_[3]; v_ += 4;','P[i].x = *v_++; P[i].y = *v_++; P[i].z = *v_++; P[i].w = *v_++;','P[i].st(v_); v_ += 4;','(&P[i].x)[0] = v_[0]; (&P[i].x)[1] = v_[1]; (&P[i].x)[2] = v_[2]; (&P[i].x)[3] = v_[3]; v_ += 4;','P[i].x = v_[4 * i]; P[i].y = v_[4 * i + 1]; P[i].z = v_[4 * i + 2]; P[i].w = v_[4 * i + 3];','P.d[i].x = v_[0]; P.d[i].y = v_[1]; P.d[i].z = v_[2]; P.d[i].w = v_[3]; v_ = v_ + 4;','for (int j = 0; j < 4; j++) (&P[i].x)[j] = v_[j]; v_ += 4;','for (int j = 0; j < 4; j++) (&P[i].x)[j] = pts[i].x;','for (int j = 0; j < 4; j++) (&P[i].x)[j] = (&pts[i].x)[j];'):
    LS.append(h+k+body+' }'); LS.append(h+body+' '+k+' }')
old=W+L+A+' }'; assert old in b
CS=['{ Fv* c = ct; const Fv* q = Q.d; for (int i = 0; i < *nc; i++) *c++ = *q++; }','{ const Fv* q = Q.d; for (int i = 0; i < *nc; i++) *ct++ = *q++; }','{ Fv* c = ct; const Fv* q = &Q[0]; int i = 0; while (i < *nc) { *c++ = *q++; i++; } }']
ct='Az(int k) { d = (T*)TM->al(k * sizeof(T), 24); n = k; c = k; }'
CT=['Az(int k) { d = (T*)TM->al(k * sizeof(T), 24); c = n = k; }','Az(int k) { d = (T*)TM->al(k * sizeof(T), 24); n = c = k; }','Az(int k) : n(k), c(k) { d = (T*)TM->al(k * sizeof(T), 24); }','Az(int k) { d = 0; n = k; c = k; d = (T*)TM->al(k * sizeof(T), 24); }','Az(const int k) { al_(k); } void al_(int k) { d = (T*)TM->al(k * sizeof(T), 24); n = k; c = k; }','Az(const int& k) { d = (T*)TM->al(k * sizeof(T), 24); n = k; c = k; }','Az(int k) : c(0x80000000) { d = (T*)TM->al(k * sizeof(T), 24); n = k; c = k; }','Az(int k) { d = (T*)TM->al(k * sizeof(T), 24); n = k; c = n; }']
if __name__=='__main__':
  s=cds('00fb5628',b,[('l',old,LS),('c',C,CS),('ct',[z for z in CT+['Az(int k) : d((T*)TM->al(k * sizeof(T), 24)), n(k), c(k) {}',ct] if z in b][0],CT+[ct]),('fit','fit(n - 1, P, K,',['const int m_ = n - 1; fit(m_, P, K,']),('z','c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); } int',['c >= 0) TM->de(d, cap() * sizeof(T), 24); } int'])],secs=95,out='hp/if3'); show(s,w=190); raw(s,n=0,m=40)
