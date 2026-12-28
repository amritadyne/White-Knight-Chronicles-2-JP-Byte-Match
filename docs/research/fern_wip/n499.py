import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n498; from n498 import *
from dual_c import comp
Bx_=list(Bs[:3])+['V4 e; e.q = vec_sub(hi.q, lo.q); V4 o; o.q = lo.q; Tr::q((Tr*)nd, nd, pr, e, o, b, out);',
'Xf x; x.o.q = lo.q; x.e.q = vec_sub(hi.q, lo.q); Tr::q((Tr*)nd, nd, pr, x.e, x.o, b, out);',
'Xg x; x.o.q = lo.q; x.e.q = vec_sub(hi.q, lo.q); Tr::q((Tr*)nd, nd, pr, x.e, x.o, b, out);',
'st(nd, pr, lo, hi, b, out);','st2(nd, pr, lo, hi, b, out);','V4 o = lo, e; e.q = vec_sub(hi.q, lo.q); { const Nd* z = nd; Tr::q((Tr*)z, z, pr, e, o, b, out); }',
'Tr::q((Tr*)nd, nd, pr, ext(), lo, b, out);','Tr::q((Tr*)nd, nd, pr, ext(), org(), b, out);','const V4& o = org(); const V4& e = ext(); Tr::q((Tr*)nd, nd, pr, e, o, b, out);','const V4 o = org(); const V4 e = ext(); Tr::q((Tr*)nd, nd, pr, e, o, b, out);']
W2=W.replace('struct Tx {','struct Xf { V4 e, o; }; struct Xg { V4 o, e; };\nstruct Tx { V4 ext() const { V4 r; r.q = vec_sub(hi.q, lo.q); return r; } V4 org() const { V4 r; r.q = lo.q; return r; } static void st(const Nd* nd, const Pr* pr, const V4& lo, const V4& hi, const Bx& b, Ar<Kt>& out) { V4 o; o.q = lo.q; V4 e; e.q = vec_sub(hi.q, lo.q); Tr::q((Tr*)nd, nd, pr, e, o, b, out); } static void st2(const Nd* nd, const Pr* pr, const V4& lo, const V4& hi, const Bx& b, Ar<Kt>& out) { V4 e; e.q = vec_sub(hi.q, lo.q); V4 o; o.q = lo.q; Tr::q((Tr*)nd, nd, pr, e, o, b, out); }')
J=[]
for (zn,z),(rn,r_),(i,bb),(nn,nv) in itertools.product(list(Zz.items())[:2],[('b',Rr['b'])],enumerate(Bx_),list(Nn.items())):
  J.append((ap(b1.replace(zz,z).replace(rr,r_),nv)+W2.replace('@B',bb),zn+rn+str(i)+nn))
if __name__=='__main__':
  r=run('01023df0',s,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r]); open(S+'/w90.cpp','w').write(J[r[0][2]][0])
