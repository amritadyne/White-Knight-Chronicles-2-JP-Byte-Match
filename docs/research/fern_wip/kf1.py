from hv1 import *; import itertools
s=open(S+'/hp/kd1.cpp').read(); init('00d738a8',s); k=s.index('int f_('); J=[]
P='''struct V4_; static inline float hs3(V4 d) { V4 e = vec_add(d, vec_sld(d, d, 8)); e = vec_add(e, vec_sld(d, d, 4)); union { V4 q; float f[4]; } u; u.q = e; return u.f[0]; }
struct V4_ { V4 q; inline void ss(const V4_& a, const V4_& b) { q = vec_sub(a.q, b.q); } inline void sc(const V4_& a, const V4_& b) { q = vec_nmsub(vec_perm(a.q, a.q, pb), vec_perm(b.q, b.q, pa), vec_madd(vec_perm(a.q, a.q, pa), vec_perm(b.q, b.q, pb), ZERO())); } inline float dt(const V4_& b) const { return hs3(vec_madd(q, b.q, ZERO())); } };
int f_(const V4_& p, const V4_& a, const V4_& b, const V4_& c, float t) { '''
D=['ab.ss(a, p);','ac.ss(b, p);','e1.ss(b, a);','e2.ss(c, a);','n.sc(e1, e2);','q.sc(ab, ac);']
for pm in itertools.permutations(range(6)):
  if pm.index(4)<max(pm.index(2),pm.index(3)) or pm.index(5)<max(pm.index(0),pm.index(1)): continue
  for m in range(2):
   for z in range(2):
    B='V4_ ab, ac, e1, e2, n, q; '+' '.join(D[i] for i in pm)+' if (q.dt(n) < t) return 0; '
    d=['V4_ d; d.ss(c, p); V4_ r; r.sc(ac, d); if (r.dt(n) < t) return 0; V4_ u; u.sc(d, ab); return !(u.dt(n) < t); }\n','V4_ d; d.ss(c, p); q.sc(ac, d); if (q.dt(n) < t) return 0; q.sc(d, ab); return !(q.dt(n) < t); }\n'][m]
    x=(B+d)
    if z: x=x.replace('.dt(n)','@').replace('q@','n.dt(q)').replace('r@','n.dt(r)').replace('u@','n.dt(u)')
    J.append((s[:k]+P+x+'// as ._Z2f_RK3V4_S1_S1_S1_f 00d738a8\n',(pm,m,z)))
gmk.Y='_Z2f_RK3V4_S1_S1_S1_f'
ev(J,out='hp/kf1',top=6); raw(open(S+'/hp/kf1.cpp').read(),n=0,m=40)
