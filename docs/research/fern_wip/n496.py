import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n488; from n488 import *
b=open(S+'/w88.cpp').read()
W='''struct Tx { const Nd* nd; int p1[6]; const Pr* pr; int p2[4]; V4 lo, hi; void query(const Bx& b, Ar<Kt>& out) const; };
void Tx::query(const Bx& b, Ar<Kt>& out) const { @B }
'''
Bs=['V4 e; e.q = vec_sub(hi.q, lo.q); V4 o = lo; Tr::q((Tr*)nd, nd, pr, e, o, b, out);','V4 o = lo; V4 e; e.q = vec_sub(hi.q, lo.q); Tr::q((Tr*)nd, nd, pr, e, o, b, out);','V4 o; o.q = lo.q; V4 e; e.q = vec_sub(hi.q, lo.q); Tr::q((Tr*)nd, nd, pr, e, o, b, out);']
J=[(b+W.replace('@B',x),str(i)) for i,x in enumerate(Bs)]
if __name__=='__main__':
  s='_ZNK2Tx5queryERK2BxR2ArI2KtE'
  r=run('01023df0',s,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r][:32]); open(S+'/w89.cpp','w').write(J[r[0][2]][0])
  r=run('01022dc8',SY2,J,HK); print([(z_[0]) for z_ in r])
