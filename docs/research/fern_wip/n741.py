import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n740; from n740 import *
O0='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_TIDY_CALL\n'
b=mk(O0).replace('virtual void w1(); virtual Oi_0103b7fc do_put(Oi_0103b7fc d, Ios& io, E c, long v) const; Oi_0103b7fc do_put(Oi_0103b7fc d, Ios& io, E c, bool v) const;','virtual void w1(); virtual Oi_0103b7fc do_put(Oi_0103b7fc d, Ios& io, E c, bool v) const; virtual Oi_0103b7fc do_put(Oi_0103b7fc d, Ios& io, E c, long v) const;')
U='const Pf_0103b7fc& p = uf_0103b7fc(io.getloc());'; assert U in b
J=[]
for a1,x in {'0':lambda t:t,'1':lambda t:t.replace('Lo(const Lo& r) throw()','Lo(const Lo& r)'),'2':lambda t:t.replace('~Lo() throw()','~Lo()'),'3':lambda t:t.replace('Lo(const Lo& r) throw()','Lo(const Lo& r)').replace('~Lo() throw()','~Lo()'),'4':lambda t:t.replace('struct Lo { Fb* p;','struct Lo { Fb* p; operator const Lo*() const { return this; }'),'5':lambda t:t.replace('unlock_(int n) throw()','unlock_(int n)')}.items():
 for a2,u in {'0':U,'1':'Lo l(io.getloc()); const Pf_0103b7fc& p = uf_0103b7fc(l);','2':U.replace('const Pf_0103b7fc& p','const Pf_0103b7fc* const q')+' const Pf_0103b7fc& p = *q;','3':'const Lo& l = io.getloc(); const Pf_0103b7fc& p = uf_0103b7fc(l);'}.items():
  if a2=='2': u=U.replace('const Pf_0103b7fc& p = uf_0103b7fc(io.getloc());','const Pf_0103b7fc* p0 = &uf_0103b7fc(io.getloc()); const Pf_0103b7fc& p = *p0;')
  for a3,pr in {'0':lambda t:t,'1':lambda t:t.replace('uf_0103b7fc(const Lo& l)','uf_0103b7fc(const Lo* l)').replace('uf_0103b7fc(io.getloc())','uf_0103b7fc(&(const Lo&)io.getloc())').replace('uf_0103b7fc(l)','uf_0103b7fc(&l)'),'2':lambda t:t.replace('uf_0103b7fc(const Lo& l)','uf_0103b7fc(Lo& l)').replace('uf_0103b7fc(io.getloc())','uf_0103b7fc((Lo&)(const Lo&)io.getloc())').replace('uf_0103b7fc(l)','uf_0103b7fc((Lo&)l)')}.items():
   J.append((pr(x(b.replace(U,u))),a1+a2+a3))
r=run('0103b7fc',sy,J,['-O2']); print(r[:6],r[-1][:2]); open(S+'/np_0103b7fc.cpp','w').write(J[r[0][2]][0])
