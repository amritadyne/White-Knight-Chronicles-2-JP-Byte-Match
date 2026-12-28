from hv1 import *; import itertools
s=open(S+'/hp/ke4.cpp').read(); init('00decc38',s); J=[]
c0=s.index('static inline V4 crs('); c1=s.index('\n',c0)
C=['static inline V4 crs(V4 a, V4 b) { const V4 b1 = vec_perm(b, b, pb), a1 = vec_perm(a, a, pa); const V4 x = vec_madd(a1, b1, ZERO()); return vec_nmsub(vec_perm(a, a, pb), vec_perm(b, b, pa), x); }',
'static inline V4 crs(V4 a, V4 b) { const V4 b1 = vec_perm(b, b, pb), a2 = vec_perm(a, a, pb), a1 = vec_perm(a, a, pa), b2 = vec_perm(b, b, pa); return vec_nmsub(a2, b2, vec_madd(a1, b1, ZERO())); }',
'static inline V4 crs(V4 a, V4 b) { const V4 b1 = vec_perm(b, b, pb), a1 = vec_perm(a, a, pa), a2 = vec_perm(a, a, pb), b2 = vec_perm(b, b, pa); return vec_nmsub(a2, b2, vec_madd(a1, b1, ZERO())); }',
'static inline V4 crs(V4 a, V4 b) { const B4 p = pb, r = pa; const V4 x = vec_madd(vec_perm(a, a, r), vec_perm(b, b, p), ZERO()); return vec_nmsub(vec_perm(a, a, p), vec_perm(b, b, r), x); }',s[c0:c1]]
SC=re.search(r'void V4_::sc\(.*\n',s)[0]
SCs=['void V4_::sc(const V4_& a, const V4_& b) { q = crs(a.q, b.q); }\n','void V4_::sc(const V4_& a_, const V4_& b_) { const V4 b = b_.q, a = a_.q; q = crs(a, b); }\n','void V4_::sc(const V4_& a, const V4_& b) { q = vec_nmsub(vec_perm(a.q, a.q, pb), vec_perm(b.q, b.q, pa), vec_madd(vec_perm(a.q, a.q, pa), vec_perm(b.q, b.q, pb), ZERO())); }\n','void V4_::sc(const V4_& a, const V4_& b) { const V4 b1 = vec_perm(b.q, b.q, pb), a1 = vec_perm(a.q, a.q, pa); const V4 x = vec_madd(a1, b1, ZERO()); q = vec_nmsub(vec_perm(a.q, a.q, pb), vec_perm(b.q, b.q, pa), x); }\n']
call=re.search(r'm_96\.col\(2\)\.sc\([^;]*;',s)[0]; print(call)
sr=re.search(r'void V4_::sr\(.*\n',s)[0]
SR=[sr,sr.replace('const V4 q = q_.v.q; const V4 d','V4_ c; c.sc(q_.v, v_); const V4 q = q_.v.q; const V4 d').replace(' V4_ c; c.sc(q_.v, v_); V4 r',' V4 r'),sr.replace(' V4_ c; c.sc(q_.v, v_); V4 r',' V4 r').replace('const V4 w =','V4_ c; c.sc(q_.v, v_); const V4 w =')]
for (a,c),(b,sc),(d,cl),(e,r) in itertools.product(enumerate(C),enumerate(SCs),enumerate([call,'m_96.col(2).sc(m_96.col(0), m_96.col(1));']),enumerate(SR)):
  J.append((s[:c0]+c+s[c1:].replace(SC,sc).replace(call,cl).replace(sr,r),(a,b,d,e)))
ev(J,out='hp/ke5',top=6); raw(open(S+'/hp/ke5.cpp').read(),n=0,m=60)
