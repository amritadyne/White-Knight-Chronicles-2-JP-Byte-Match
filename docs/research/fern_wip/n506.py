import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n504; from n504 import *
C2='Tr::q((Tr*)nd, nd, pr, %s, %s, b, out);'
B={
 'u1':'union { V4s s; V w[2]; } x; V4& o = x.s.o; V4& e = x.s.e; o.q = lo.q; e.q = vec_sub(hi.q, lo.q); '+CALL,
 'p1':'V4 x[2]; V4* o = x + 1; o->q = lo.q; x->q = vec_sub(hi.q, lo.q); '+C2%('*x','*o'),
 'tE':C2%('V4(vec_sub(hi.q, lo.q))','V4(lo.q)'),
 'tO':'V4 o(lo.q); '+C2%('V4(vec_sub(hi.q, lo.q))','o'),
 'tO2':'V4 e(vec_sub(hi.q, lo.q)); '+C2%('e','V4(lo.q)'),
 'tC':C2%('V4(vec_sub(hi.q, lo.q))','V4(lo)'),
 'b1':'{ V4 o; V4 e; o.q = lo.q; e.q = vec_sub(hi.q, lo.q); '+CALL+' }',
 'b2':'const Nd* r = nd; { V4 o; o.q = lo.q; V4 e; e.q = vec_sub(hi.q, lo.q); '+CALL+' }',
 'if':'if (1) { V4 o; o.q = lo.q; V4 e; e.q = vec_sub(hi.q, lo.q); '+CALL+' }',
 'do':'do { V4 o; o.q = lo.q; V4 e; e.q = vec_sub(hi.q, lo.q); '+CALL+' } while (0);',
 'b3':'V4 e; { V4 o; o.q = lo.q; e.q = vec_sub(hi.q, lo.q); '+CALL+' }',
 'cl':'Xc x(lo.q, vec_sub(hi.q, lo.q)); '+C2%('x.e','x.o'),
 'cg':'Xc x(lo.q, vec_sub(hi.q, lo.q)); '+C2%('x.ge()','x.go()'),
 'cq':'Xc x(lo.q, vec_sub(hi.q, lo.q)); '+C2%('x[0]','x[1]'),
}
P0='''struct V4s { V4 e, o; }; struct Xc { V4 e, o; Xc(V a, V b) { o.q = a; e.q = b; } const V4& ge() const { return e; } const V4& go() const { return o; } const V4& operator[](int i) const { return (&e)[i]; } };
'''
J=[]
for (n,x),(fn,f) in itertools.product(B.items(),X.items()):
  J.append((b2.replace(F0,f).replace(rr,Rr['b'])+P0+wr(x,''),n+'_'+fn))
if __name__=='__main__':
  r=run('01023df0',s,J,HK); T={}
  for z_ in r: T.setdefault(J[z_[2]][1].split('_')[0],[]).append((z_[0],J[z_[2]][1].split('_')[1],z_[1][:150] if z_[0]>9000 else ''))
  for k,v in T.items(): print(k,v[:3])
