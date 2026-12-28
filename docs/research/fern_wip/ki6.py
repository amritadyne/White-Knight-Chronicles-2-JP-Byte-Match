from hv1 import *; import itertools
s=open(S+'/best/00c8a870.cpp').read(); init('00c8a870',s)
i=s.index('static inline int le('); e=s.index('static inline float d4'); J=[]
Sg=[('sg',''),('SG.v','extern const struct Sgs { U4 v; } SG;'),('SGt[2]','extern const U4 SGt[];'),('sgm()','static inline U4 sgm() { const U4 z = {0x80000000,0x80000000,0x80000000,0x80000000}; return z; }'),('sgn','extern U4 sgn;')]
On=[('(U4)vec_splat_s32(-1)',''),('ON()','static inline U4 ON() { const U4 o = {0xffffffff,0xffffffff,0xffffffff,0xffffffff}; return o; }'),('(U4)vec_splat_s8(-1)',''),('(U4)vec_nor(ZU(), ZU())','static inline U4 ZU() { return vec_splat_u32(0); }'),('mk[16]','')]
St=['A','B','C']
def body(sg,on,st,n,cp):
  ab='vec_andc(D, (V4)%s)'%sg
  if cp==1: ab='(V4)vec_andc((U4)D, %s)'%sg
  if cp==2: ab='(V4)vec_and((U4)D, vec_nor(%s, %s))'%(sg,sg)
  if st=='A': return '{ const V4 x = vec_sub(a, b); const V4 d = %s; U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[%d], m); return vec_all_eq(m, %s); }'%(ab.replace('D','x'),n,on)
  if st=='B': return '{ const U4 o = %s; const V4 x = vec_sub(a, b); const V4 d = %s; U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[%d], m); return vec_all_eq(m, o); }'%(on,ab.replace('D','x'),n)
  return '{ const V4 x = vec_sub(a, b); const V4 d = %s; U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[%d], m); return CMP(m); }'%(ab.replace('D','x'),n)
for (a,(sg,p1)),(b,(on,p2)),st,cp in itertools.product(enumerate(Sg),enumerate(On),St,range(3)):
  P=p1+' '+p2+'\n'+('struct Cq { U4 m; Cq(U4 x) : m(x) {} int all() const { return vec_all_eq(m, %s); } }; static inline int CMP(U4 m) { Cq c(m); return c.all(); }\n'%on if st=='C' else '')
  J.append((s[:i]+P+'static inline int le(V4 a, V4 b, float t) '+body(sg,on,st,14,cp)+'\nstatic inline int le4(V4 a, V4 b, float t) '+body(sg,on,st,15,cp)+'\n'+s[e:],(a,b,st,cp)))
print(len(J)); ev(J,out='hp/ki6',top=10); raw(open(S+'/hp/ki6.cpp').read(),n=0,m=40)
