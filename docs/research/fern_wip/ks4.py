from hv1 import *; import itertools
s=open(S+'/hp/ks3_ls0.cpp').read(); init('00d86e08',s); J=[]
i=s.index('void LS::ra(Aa& o) {'); e=s.index('// as')
U=['o.a.mi(o.a, a.a); o.b.ma(o.b, a.b); ','o.a.q = vec_min(o.a.q, a.a.q); o.b.q = vec_max(o.b.q, a.b.q); ','o.a.q = vec_min(o.a.q, a.a.q); o.b.q = vec_max(a.b.q, o.b.q); ','o.a.mi(o.a, a.a); o.b.ma(a.b, o.b); ','o.a.q = vec_min(o.a.q, a.a.q); o.b.ma(a.b, o.b); ']
def dst(n,k): return ['m_%d.q = %s; '%(n,k),'vec_st(%s, 0, &m_%d.q); '%(k,n),'vec_st(%s, %d, (float*)this); '%(k,n)]
R=[('vec_add(o.a.q, o.b.q)','vec_sub(o.b.q, o.a.q)'),('vec_add(o.a.q, vec_ld(16, (const float*)&o))','vec_sub(vec_ld(16, (const float*)&o), o.a.q)'),('vec_add(o.a.q, vec_ld(0, &o.b.q))','vec_sub(vec_ld(0, &o.b.q), o.a.q)'),('avec(o)','svec(o)'),('avec2(o)','svec2(o)'),('av3(o.a, o.b)','sv3(o.b, o.a)')]
X='static inline V4 avec(const Aa& b) { return vec_add(b.a.q, b.b.q); } static inline V4 svec(const Aa& b) { return vec_sub(b.b.q, b.a.q); } static inline V4 avec2(const Aa& b) { W c; c.add(b.a, b.b); return c.q; } static inline V4 svec2(const Aa& b) { W c; c.sub(b.b, b.a); return c.q; } static inline V4 av3(const W& a, const W& b) { return vec_add(a.q, b.q); } static inline V4 sv3(const W& a, const W& b) { return vec_sub(a.q, b.q); }\n'
F=['m_24[0].m_0->ga(idv, 0.0f, o); ']
L=['for (int i = 1; i < m_24.size(); i++) { ','const int n_ = m_24.size(); for (int i = 1; i < n_; i++) { ']
for (a,u),(b,r) in itertools.product(enumerate(U),enumerate(R)):
  for d in range(3):
    for h in range(2):
      K=['vec_madd(half_(), %s, ZERO())','vec_madd(%s, half_(), ZERO())'][h]
      for o in range(2):
        t=[dst(64,K%r[0])[d],dst(48,K%r[1])[d]]
        if o: t=['const V4 a_ = %s; '%(K%r[0]),dst(64,'a_')[d],'const V4 b_ = %s; '%(K%r[1]),dst(48,'b_')[d]]
        J.append((s[:i]+X+'void LS::ra(Aa& o) { '+F[0]+L[0]+'Aa a; m_24[i].m_0->ga(idv, 0.0f, a); '+u+'} '+''.join(t)+'}\n'+s[e:],(a,b,d,h,o)))
print(len(J)); R_=ev(J,out='hp/ks4',top=6); raw(open(S+'/hp/ks4.cpp').read(),n=0,m=45)
i=min(range(len(R_)),key=lambda i:R_[i][1]); print('raw best',R_[i][:2],J[i][1]); open(S+'/hp/ks4r.cpp','w').write(J[i][0])
