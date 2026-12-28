import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w41.cpp').read(); X='_00bafa54'
def R(t,u,w): 
  assert u in t,u; return t.replace(u,w)
noL=lambda t:R(t,'clog@.flush(); } for (int i = 0; i < 2; ++i) ; }'.replace('@',X),'clog@.flush(); } }'.replace('@',X))
A={'fl0':lambda t:t,
 'fl1':lambda t:R(t,'if (!this->Ib@::fail() && this->rdbuf()->pubsync() == -1) this->setstate(4); return *this;'.replace('@',X),'int s = 0; if (!this->Ib@::fail() && this->rdbuf()->pubsync() == -1) s |= 4; this->setstate(s); return *this;'.replace('@',X)),
 'fl2':lambda t:R(t,'if (!this->Ib@::fail() && this->rdbuf()->pubsync() == -1) this->setstate(4); return *this;'.replace('@',X),'int s = 0; if (!this->Ib@::fail() && this->rdbuf()->pubsync() == -1) s = 4; this->setstate(s); return *this;'.replace('@',X))}
B={'i0':lambda t:t,'ni':lambda t:R(R(t,'* s, bool x) { init(s, x); }','* s, bool x, bool ni = false) { if (!ni) init(s, x); }'),'* s, bool x) : ch(0) { init(s, x); }','* s, bool x, bool ni = false) : ch(0) { if (!ni) init(s, x); }')}
q=[l for l in b.split('\n') if ' void ini(Fi' in l][0]; import re
m=re.search(r'if \(f != 0\) \{.*?\}',q).group(0); print(m)
lo='if (f != 0) { E **pb = 0, **pn = 0, **nr = 0, **nw = 0; u64 *a = 0, *c = 0; pb = &f->buf; pn = &f->next; nr = &f->rend; nw = &f->wend; a = &f->a; c = &f->b; Sb@<E>::init(pb, pn, nr, pb, pn, nw, a, c); }'.replace('@',X)
lo2='if (f != 0) { E **pb = &f->buf, **pn = &f->next, **nr = &f->rend, **nw = &f->wend; Sb@<E>::init(pb, pn, nr, pb, pn, nw, &f->a, &f->b); }'.replace('@',X)
C={'f0':lambda t:t,'f1':lambda t:R(t,m,lo),'f2':lambda t:R(t,m,lo2),'f3':lambda t:R(t,m,m.replace('f != 0','f != 0 && sizeof(E) == 1')),'f4':lambda t:R(R(t,m,lo.replace('E **pb = 0, **pn = 0, **nr = 0, **nw = 0; u64 *a = 0, *c = 0; ','')),'bool wr0;','') if 0 else R(t,m,'E **pb = 0, **pn = 0, **nr = 0, **nw = 0; '+lo2.replace('E **pb','pb').replace(', **',', ').replace(' pn =',' pn =').replace(', pn',', pn'))}
D={'d0':lambda t:t,'d1':lambda t:R(t,'  void init() {','  void init() { ipf = 0;')}
J=[];K=[]
for q in itertools.product(A,B,C,D):
  t=b
  for k,d in zip(q,(A,B,C,D)): t=d[k](t)
  J.append((t,q))
  if q[2]=='f0' and q[3]=='d0' and q[1]=='i0': K.append((t,q)); K.append((noL(t),q+('noL',)))
if __name__=='__main__':
  r=run('00bafa54','_ZN10W_00bafa54C2Ev',J,['-O2']); print([(z[0],J[z[2]][1],z[1][:200] if z[0]>9000 else '') for z in r][:16]); open(S+'/w63.cpp','w').write(J[r[0][2]][0])
  a=[l.split()[0] for l in open(S+'/qsyms.txt') if 'W_00bafa54D2' in l and 'GLOBAL' not in l][0]; r=run(a,'_ZN10W_00bafa54D2Ev',K,['-O2']); print(a,[(z[0],K[z[2]][1]) for z in r])
