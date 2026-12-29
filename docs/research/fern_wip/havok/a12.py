exec(open(__import__('os').environ['S']+'/a9.py').read().split("V='((const Vm*)th)'")[0])
A='static inline int AL(int n) { return (n + 15) & ~15; } '
G=[gx,A+'void gx(char* b, int nj, Bt& o) const { const int n = nw; o.c = (Cd*)b; b += AL(n * sizeof(Cd)); o.r = (Rs*)b; b += AL(n * sizeof(Rs)); o.e = (u8*)b; b += AL(v.n); o.h = (Jh*)b; }',
A+'void gx(char* b, int nj, Bt& o) const { o.c = (Cd*)b; o.r = (Rs*)((char*)o.c + AL(nw * sizeof(Cd))); o.e = (u8*)((char*)o.r + AL(nw * sizeof(Rs))); o.h = (Jh*)((char*)o.e + AL(v.n)); }',
A+'void gx(char* b, int nj, Bt& o) const { const int k = v.n; o.c = (Cd*)b; b += AL(nw * sizeof(Cd)); o.r = (Rs*)b; b += AL(nw * sizeof(Rs)); o.e = (u8*)b; b += AL(k); o.h = (Jh*)b; }',
A+'void gx(char* b, int nj, Bt& o) const { const int n = nw; const int k = v.n; o.c = (Cd*)b; b += AL(n * sizeof(Cd)); o.r = (Rs*)b; b += AL(n * sizeof(Rs)); o.e = (u8*)b; b += AL(k); o.h = (Jh*)b; }',
gx.replace('nw * sizeof(Cd)','sizeof(Cd) * nw').replace('nw * sizeof(Rs)','sizeof(Rs) * nw'),
gx.replace('nw * sizeof(Cd)','nw * (int)sizeof(Cd)').replace('nw * sizeof(Rs)','nw * (int)sizeof(Rs)'),
gx.replace('int AL(int n)','u32 AL(u32 n)'),gx.replace('v.n','v.getSize()').replace('static inline int AL','static inline int AL')]
if __name__=='__main__':
 for ii,g in enumerate(G[:8]):
  C=C0+st+'\nstruct Vm : Vb { u16 nw; '+g
  x=b.replace('const Vb* const VQ = this; ','').replace(CB,'bs(th->v, ').replace('u32 nk','int nj').replace('const int nj = nk;','').replace('(int)nk','nj')
  runf('free %d'%ii,C+'};\n',x.replace('int Vm::bd(','int bd(const Vm* th, ').replace(' gx(',' th->gx('),'_Z2bdPK2VmPK2WoiiP2JqP3SemPv')
  if ii<2: runf('memb %d'%ii,C+SIG.replace('u32 nk','int nj').replace('b);','b) const;'),x.replace('th->','this->').replace('void* b_)','void* b_) const'),'_ZNK2Vm2bdEPK2WoiiP2JqP3SemPv')
 print('---')
 Cm=lambda g:C0+st+'\nstruct Vm : Vb { u16 nw; '+g+SIG.replace('u32 nk','int nj').replace('b);','b) const;')
 xm=x.replace('th->','this->').replace('void* b_)','void* b_) const').replace('w->g, fs','hf, fs')
 g=G[0]
 for n,p,q in (('hf before gx','Bt t;','const Hf* const hf = w->g; Bt t;'),('hf first','{   tm(','{ const Hf* const hf = w->g; tm('),('v ref before','Bt t;','const Ar<Ve*>& vr = v; const Hf* const hf = w->g; Bt t;'),('hf after','const int tot','const Hf* const hf = w->g; const int tot')):
  assert p in xm,n
  runf(n,Cm(g),xm.replace(p,q,1),'_ZNK2Vm2bdEPK2WoiiP2JqP3SemPv')
 for n,gg in (('gv n',g.replace('v.n','gv().n')),('e late',g.replace('o.e = (u8*)b; b += AL(v.n); o.h = (Jh*)b;','o.e = (u8*)b; const int k = v.n; b += AL(k); o.h = (Jh*)b;')),('sz ref',g.replace('v.n','sz(v)').replace('void gx','static inline int sz(const Ar<Ve*>& a) { return a.n; } void gx'))):
  runf(n,Cm(gg),xm.replace('Bt t;','const Hf* const hf = w->g; Bt t;',1),'_ZNK2Vm2bdEPK2WoiiP2JqP3SemPv')
 runf('hf',Cm(g),xm.replace('Bt t;','const Hf* const hf = w->g; Bt t;',1),'_ZNK2Vm2bdEPK2WoiiP2JqP3SemPv')
