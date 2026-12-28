import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n507; from n507 import *
U='union { Nd x; V q; } n_; n_.x = *nd; Nd& n = n_.x;'; assert U in b4
NN={'u64':'union { Nd x; u64 q; } n_; n_.x = *nd; Nd& n = n_.x;','w2':'union { Nd x; u32 q[2]; } n_; n_.x = *nd; Nd& n = n_.x;','u64b':'union { Nd x; u64 q; } n_; n_.q = *(const u64*)nd; Nd& n = n_.x;','c8':'union { Nd x; char q[8]; } n_; n_.x = *nd; Nd& n = n_.x;','a12':'union { Nd x; u32 q[3]; } n_; n_.x = *nd; Nd& n = n_.x;','s1':'struct { Nd x; } n_; n_.x = *nd; Nd& n = n_.x;','ar':'Nd n_[1]; n_[0] = *nd; Nd& n = n_[0];','pl':'Nd n = *nd;','sh':'union { Nd x; u16 q[4]; } n_; n_.x = *nd; Nd& n = n_.x;','ll':'u64 n_ = *(const u64*)nd; Nd& n = *(Nd*)&n_;','ul':'struct { u64 q; } n_; n_.q = *(const u64*)nd; Nd& n = *(Nd*)&n_;'}
J=[]
for (n,x),fn,(nn,nv) in itertools.product([(k,B[k]) for k in ('tE','c1')],('oe','so'),NN.items()):
  J.append((b4.replace(F0,X[fn]).replace(rr,Rr['b']).replace(U,nv)+P1+wr(x,''),n+'_'+fn+nn))
if __name__=='__main__':
  r=run('01023df0',s,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:150] if z_[0]>9000 else '') for z_ in r])
  open(S+'/w95.cpp','w').write(J[r[0][2]][0])
  r=run('01022dc8',SY2,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:150] if z_[0]>9000 else '') for z_ in r])
