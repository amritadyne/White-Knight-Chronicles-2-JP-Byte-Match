from ih3 import *
b=open(S+'/hp/ih4.cpp').read()
hh=re.search(r'(bool|hkBool) has\([^\n]*',b).group(0); hh=hh[:hh.rindex('};')].rstrip(); fr_=re.search(r'void fr\(El& e\) \{.*?\n',b).group(0); print(hh); print(fr_)
fq='int fnd(const void* k) const __asm__("fn_00cb8954");'; assert fq in b
FQ=['int fnd_(unsigned long k) const __asm__("fn_00cb8954"); int fnd(const void* k) const { return fnd_((unsigned long)k); }','long fnd_(unsigned long k) const __asm__("fn_00cb8954"); long fnd(const void* k) const { return fnd_((unsigned long)k); }','long fnd(const void* k) const __asm__("fn_00cb8954");']
Hs=['bool has(const void* k) const { return ok4(fnd(k)); } bool ok4(long i) const { return (int)i <= h; }','bool has(const void* k) const { const long i = fnd(k); return ok4(i); } bool ok4(long i) const { return (int)i <= h; }','bool has(const void* k) const { const long i = fnd(k); return (int)i <= h; }','bool has(const void* k) const { const int i = fnd(k); return !(i > h); }','bool has(const void* k) const { return ((const Pq*)this)->ok3((long)fnd(k)); }','bool has(const void* k) const { if (fnd(k) > h) return false; return true; }','bool has(const void* k) const { return fnd(k) <= *(const int*)&h; }','bool has(const void* k) const { return fnd(k) <= ((const Pq*)this)->h; }','hkBool has(const void* k) const { const long i = fnd(k); return ((const Pq*)this)->ok3(i); }','bool has(const void* k) const { return fnd(k) - h <= 0; }','bool has(const void* k) const { const long i = fnd(k); const int n_ = h; return n_ >= (int)i; }','bool has(const void* k) const { return ge(h); } ']
base=fr_.replace('Pm& em = e.m; ','')
K='for (int i = 0; i < n; i++) { const Mb&'; FR=[]
for pos in ('{ const Sa<Mb>& a','const Sa<Mb>& a','const int n = a.n; const Mb* d','const Mb* d = a.d; const int n = a.n; for (int i = 0; i < n; i++) { const Mb&',K,'const En* q = m.e','const En* const q = m.e'):
  if pos in base: FR.append(base.replace(pos,('Pm& em = e.m; '+pos),1)); 
FR+=[base.replace('em.has','e.m.has').replace('em.get','e.m.get').replace('em.ins','e.m.ins')]
sb='static inline %svoid ms(const Hd& h2, Pm& em) '%'__attribute__((always_inline)) '
i=base.index('{ const Sa<Mb>& a'); j=base.index('Hd h3(') if 'Hd h3(' in base else None
if j: 
  body=base[i:j].rstrip(); FR.append(base.replace(body,'ms(h2, e.m);')); b=b.replace('static inline __attribute__((always_inline)) void fr(',sb+body+'\nstatic inline __attribute__((always_inline)) void fr(')
s=cds('00d191a0',b,[('fr',fr_,FR),('has',hh,Hs),('fq',fq,FQ)],secs=90,out='hp/ih5'); show(s,w=170); raw(s,n=0,m=50)
