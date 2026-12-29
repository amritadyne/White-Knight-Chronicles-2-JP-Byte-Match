exec(open(__import__('os').environ['S']+'/a8.py').read().split("run('loop in Vm")[0])
P='const Vb* const VQ = this; '
gb=gx.replace('const {','const {')
import itertools
C1='struct Vb : Ob { Ar<Ve*> v; u16 nw; const Ar<Ve*>& gv() const { return v; } '+gx+' };\n'
sb='static inline void gs(const Vb& o_, char* b, int nj, Bt& o) { o.c = (Cd*)b; b += Vb::AL(o_.nw * sizeof(Cd)); o.r = (Rs*)b; b += Vb::AL(o_.nw * sizeof(Rs)); o.e = (u8*)b; b += Vb::AL(o_.v.n); o.h = (Jh*)b; }\n'
V='struct Vm : Vb { '+SIG
B=b.replace('const int nj = nk;','@const int nj = nk;')
for pos in ('@const int nj = nk;','Bt t;'):
 for g,l in (('VQ->gx(','bs(v, '),('gx(','bs(VQ->v, '),('VQ->gx(','bs(VQ->v, '),('gs(*VQ, ','bs(v, '),('gs(*this, ','bs(VQ->v, '),('VQ->gx(','bs(this->Vb::gv(), ')):
  b2=B.replace(pos,P+pos).replace('@','').replace(' gx(',' '+g).replace(CB,l)
  run(pos[:4]+' '+g+' '+l,C1+st+'\n'+sb+V,b2)
