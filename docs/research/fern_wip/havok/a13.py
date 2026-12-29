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
 for ii,g in enumerate(G[:1]):
  C=C0+st+'\nstruct Vm : Vb { u16 nw; '+g
  x=b.replace('const Vb* const VQ = this; ','').replace(CB,'bs(th->v, ').replace('u32 nk','int nj').replace('const int nj = nk;','').replace('(int)nk','nj')
  runf('free %d'%ii,C+'};\n',x.replace('int Vm::bd(','int bd(const Vm* th, ').replace(' gx(',' th->gx('),'_Z2bdPK2VmPK2WoiiP2JqP3SemPv')
  if ii<2: runf('memb %d'%ii,C+SIG.replace('u32 nk','int nj').replace('b);','b) const;'),x.replace('th->','this->').replace('void* b_)','void* b_) const'),'_ZNK2Vm2bdEPK2WoiiP2JqP3SemPv')
 print('---')
 Cm=lambda g:C0+st+'\nstruct Vm : Vb { u16 nw; '+g+SIG.replace('u32 nk','int nj').replace('b);','b) const;')
 xm=x.replace('th->','this->').replace('void* b_)','void* b_) const').replace('w->g, fs','hf, fs')
 g=G[0]

 H='void gx(char* b, int nj, Bt& o) const { %s }'
 T={'hdr first':'const int n = nw; o.h = (Jh*)(b + AL(v.n) + AL(n * sizeof(Rs)) + AL(n * sizeof(Cd))); o.e = (u8*)(b + AL(n * sizeof(Cd)) + AL(n * sizeof(Rs))); o.r = (Rs*)(b + AL(n * sizeof(Cd))); o.c = (Cd*)b;',
 'k vol':'const int s3 = AL(v.n); const int n = nw; const int s = AL(n * sizeof(Cd)); o.c = (Cd*)b; o.r = (Rs*)(b + s); o.e = (u8*)(b + s + s); o.h = (Jh*)(b + s + s + s3);',
 'off':'int f = 0; o.c = (Cd*)(b + f); f += AL(nw * sizeof(Cd)); o.r = (Rs*)(b + f); f += AL(nw * sizeof(Rs)); o.e = (u8*)(b + f); f += AL(v.n); o.h = (Jh*)(b + f);',
 'int3':'const int s1 = AL(nw * sizeof(Cd)), s2 = AL(nw * sizeof(Rs)), s3 = AL(v.n); o.c = (Cd*)b; b += s1; o.r = (Rs*)b; b += s2; o.e = (u8*)b; b += s3; o.h = (Jh*)b;',
 'rev3':'const int s3 = AL(v.n); const int s2 = AL(nw * sizeof(Rs)); const int s1 = AL(nw * sizeof(Cd)); o.c = (Cd*)b; b += s1; o.r = (Rs*)b; b += s2; o.e = (u8*)b; b += s3; o.h = (Jh*)b;'}
 for n,t in [('int3',T['int3'])]:
  for m,q in (('hf0','const Hf* const hf = w->g; Bt t;'),):
   y=xm.replace('Bt t;',q,1); y=y if m=='hf0' else y.replace('const int tot','const Hf* const hf = w->g; const int tot',1)
   runf(n+' '+m,Cm(A+H%t),y,'_ZNK2Vm2bdEPK2WoiiP2JqP3SemPv')
