import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n503; from n503 import *
b3=b2.replace(F0,X['so']).replace(rr,Rr['b'])
AI='static __attribute__((always_inline)) void '
def wr(body,helpers): return '''struct Xf { V4 e, o; }; struct Xg { V4 o, e; };
struct Tx { const Nd* nd; int p1[6]; const Pr* pr; int p2[4]; V4 lo, hi; void query(const Bx& b, Ar<Kt>& out) const; %s };
void Tx::query(const Bx& b, Ar<Kt>& out) const { %s }
'''%(helpers,body)
bodies={'oe':'V4 o; o.q = lo.q; V4 e; e.q = vec_sub(hi.q, lo.q);','eo':'V4 e; e.q = vec_sub(hi.q, lo.q); V4 o; o.q = lo.q;','xf':'Xf x; x.o.q = lo.q; x.e.q = vec_sub(hi.q, lo.q); V4& e = x.e; V4& o = x.o;','xg':'Xg x; x.o.q = lo.q; x.e.q = vec_sub(hi.q, lo.q); V4& e = x.e; V4& o = x.o;','dd':'V4 e, o; o.q = lo.q; e.q = vec_sub(hi.q, lo.q);','ao':'V4 v[2]; v[1].q = lo.q; v[0].q = vec_sub(hi.q, lo.q); V4& e = v[0]; V4& o = v[1];','ob':'Bx x; x.hi.q = lo.q; x.lo.q = vec_sub(hi.q, lo.q); V4& e = x.lo; V4& o = x.hi;'}
CALL='Tr::q((Tr*)nd, nd, pr, e, o, b, out);'
H1={'d':(CALL,''),
 'h1':('go(nd, pr, e, o, b, out);',AI+'go(const Nd* nd, const Pr* pr, const V4& e, const V4& o, const Bx& b, Ar<Kt>& out) { '+CALL+' }'),
 'h2':('go(b, out, nd, pr, e, o);',AI+'go(const Bx& b, Ar<Kt>& out, const Nd* nd, const Pr* pr, const V4& e, const V4& o) { '+CALL+' }'),
 'h3':('go(b, out, e, o);','__attribute__((always_inline)) void go(const Bx& b, Ar<Kt>& out, const V4& e, const V4& o) const { '+CALL+' }'),
 'h4':('go(b, &out, e, o);','__attribute__((always_inline)) void go(const Bx& b, Ar<Kt>* z, const V4& e, const V4& o) const { Ar<Kt>& out = *z; '+CALL+' }'),
 'r1':('Ar<Kt>* z = &out; Tr::q((Tr*)nd, nd, pr, e, o, b, *z);',''),
 'n1':('const Nd* r = nd; Tr::q((Tr*)r, r, pr, e, o, b, out);',''),
 'n2':('const Nd* r = nd; const Pr* s = pr; Tr::q((Tr*)r, r, s, e, o, b, out);','')}
J=[]
for (k,x),(h,(c,hl)) in itertools.product(bodies.items(),H1.items()): J.append((b3+wr(x+' '+c,hl),k+h))
for h,(c,hl) in H1.items():
  if h[0]=='h': J.append((b3+wr(c.replace(' e, o','').replace(', )',')').replace(',)',')'),''),'x')) if 0 else None
# whole start in helper
J.append((b3+wr('st(nd, pr, lo, hi, b, out);',AI+'st(const Nd* nd, const Pr* pr, const V4& lo, const V4& hi, const Bx& b, Ar<Kt>& out) { '+bodies['oe']+CALL+' }'),'st'))
J.append((b3+wr('st(b, out);','__attribute__((always_inline)) void st(const Bx& b, Ar<Kt>& out) const { '+bodies['oe']+CALL+' }'),'stm'))
J.append((b3+wr('st(this, b, out);',AI+'st(const Tx* t, const Bx& b, Ar<Kt>& out) { V4 o; o.q = t->lo.q; V4 e; e.q = vec_sub(t->hi.q, t->lo.q); Tr::q((Tr*)t->nd, t->nd, t->pr, e, o, b, out); }'),'sts'))
if __name__=='__main__':
  r=run('01023df0',s,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r][:20]); open(S+'/w92.cpp','w').write(J[r[0][2]][0])
