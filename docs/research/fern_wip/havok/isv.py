"""isv.py ADDR FILE: forms of the inverse square root helper isq() (order of its temporaries, const& parameter, zero test, how the constants are named)."""
from hv1 import *; import itertools
a,f=sys.argv[1:3]; s=open(f).read(); init(a,s); J=[(s,'0')]
m=re.search(r'static inline V4 isq\((V4|const V4&) l\) \{.*?\n',s); o=m[0]
T={'r':'const V4 r = vec_rsqrte(l); ','rr':'const V4 rr = vec_madd(r, r, ZERO()); ','h':'const V4 h = vec_madd(r, half_(), ZERO()); ','m':'const vector bool int m = vec_cmpeq(Q); ','k':'const V4 k = half_(); ','u':'const V4 u = one_(); ','n':'const V4 n = vec_nmsub(l, rr, U); ','e':'const V4 e = vec_madd(N, h, r); ','z':'const V4 z = ZERO(); '}
SEQ=['r rr h R','r h rr R','r rr h m R','r m rr h R','m r rr h R','k u r rr h R','u k r rr h R','r k rr h R','r u rr h R','k r rr h R','u r rr h R','r rr h n R','r rr n h R','r rr h e R','r rr h n e R','r rr u h R','r rr u h n R','r rr k h R','z r m rr h e R','z r rr h e R','r m rr h e R','r rr h e m R','r h rr n R','r h rr e m R']
for q in SEQ:
  for p in ('V4','const V4&'):
    for z in ('ZERO(), l','l, ZERO()'):
      for sw in range(2):
        t=q.split(); b=''.join(T[x] for x in t[:-1])
        U='u' if 'u' in t else 'one_()'; N='n' if 'n' in t else 'vec_nmsub(l, rr, U)'; E='e' if 'e' in t else 'vec_madd(N, h, r)'; M='m' if 'm' in t else 'vec_cmpeq(Q)'
        b+='return vec_sel(E, ZERO(), M);'
        if 'k' in t: b=b.replace('half_()','k').replace('const V4 k = k','const V4 k = half_()')
        b=re.sub(r'\bE\b',E,b); b=re.sub(r'\bN\b',N,b); b=re.sub(r'\bU\b',U,b); b=re.sub(r'\bM\b',M,b); b=re.sub(r'\bQ\b',z,b)
        if sw: b=b.replace('vec_nmsub(l, rr','vec_nmsub(rr, l')
        if 'z' in t: b=b.replace('ZERO()','z').replace('const V4 z = z','const V4 z = ZERO()')
        J.append((s.replace(o,'static inline V4 isq(%s l) { %s }\n'%(p,b)),(q,p,z,sw)))
ev(J,out='hp/isv_'+a,top=5); raw(open(S+'/hp/isv_%s.cpp'%a).read(),n=0,m=20)
