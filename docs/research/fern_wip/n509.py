import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n508; from n508 import *
HP='''union Nu { Nd x; V q; }; union Nk { Nd x; V q; Nk(const Nd& a); };
static inline Nu gn(const Nd* p) { Nu r; r.x = *p; return r; }
static inline const Nd& idn(const Nu& a) { return a.x; }
struct Nz { u32 w; union { u32 cnt; u16 s[2]; }; };
struct Tr {'''
Bd=['Vd','x']
NN={'g1':'const Nu& n_ = gn(nd); const Nd& n = n_.x;','g2':'Nu n_ = gn(nd); const Nd& n = n_.x;','g3':'const Nd& n = idn(gn(nd));','g4':'const Nd& n = gn(nd).x;','g5':'const Nu& n_ = *(const Nu*)nd; const Nd& n = n_.x;','g6':'const Nd& n = Nd(*nd);','g7':'const Nd n = *nd;','g8':'const Nu& n_ = (const Nu&)gn(nd); const Nd& n = n_.x;'}
J=[]
B2={k:B[k] for k in ('tE','c1','tO','tO2','tC')}
for (n,x),fn,(nn,nv) in itertools.product(B2.items(),('so','oe'),NN.items()):
  J.append((b4.replace(F0,X[fn]).replace(rr,Rr['b']).replace(U,nv).replace('struct Tr {',HP.replace('union Nk { Nd x; V q; Nk(const Nd& a); };',''),1)+P1+wr(x,''),n+'_'+fn+nn))
if __name__=='__main__':
  r=run('01023df0',s,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:150] if z_[0]>9000 else '') for z_ in r][:40])
  open(S+'/w96.cpp','w').write(J[r[0][2]][0])
  r=run('01022dc8',SY2,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:150] if z_[0]>9000 else '') for z_ in r][:20])
