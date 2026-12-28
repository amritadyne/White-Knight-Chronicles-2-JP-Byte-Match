import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n934 import *
NF="int fd() const { return dfd(); }"
def lv(n,ts):
  s=NF
  for i in range(1,n): s+=' %s fd%d() const { return fd%s(); }'%(ts[i-1],i,'' if i==1 else str(i-1))
  return rp((NF,s),('u32 fd = p->fd()','u32 fd = p->fd%s()'%('' if n==1 else str(n-1))))
Z={}
for ts in ('uuuu','iuuu','iiuu','iiiu'):
  for n in (2,3,4,5): Z[ts+str(n)]=lv(n,[{'u':'u32','i':'int'}[c] for c in ts])
# deeper through free inline function
def fr(b): return rp(('struct Mw_%s {'%A,'static inline u32 gfd(const Mb_%s* p) { %s }\nstruct Mw_%s {'%(A,b,A)),('u32 fd = p->fd()','u32 fd = gfd(p)'))
Z['g1']=fr('return p->fd();'); Z['g2']=fr('int k = p->fd(); return k < 0 ? k : k;'); Z['g3']=fr('int k = p->fd(); return (u32)k;')
MF='u32 fd = p->fd()'
Z['h1']=rp((MF,'u32 fd = ({ int k_ = p->fd(); k_; })')); Z['h2']=rp((MF,'const int& f0 = p->fd(); u32 fd = f0'))
Z['h3']=rp((MF,'u32 fd = abi_(p->fd())'),('struct Mw_%s {'%A,'static inline u32 abi_(const int& k) { return k; }\nstruct Mw_%s {'%A))
Z['h4']=rp((MF,'u32 fd = abi_(p->fd())'),('struct Mw_%s {'%A,'static inline u32 abi_(int k) { return k; }\nstruct Mw_%s {'%A))
if __name__=='__main__':
  J=[(tr(W,Z[k]),k) for k in Z]; ev([j for j in J if j[0]],out='w_36')
