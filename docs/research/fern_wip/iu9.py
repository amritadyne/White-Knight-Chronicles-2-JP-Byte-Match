from iu2 import *
s=open(S+'/hp/iu8.cpp').read(); init('00e7ca30',s)
rv='void rv(int k) {'; m=re.search(r'  void rv\(int k\) \{.*?\n',s).group(0); print(m)
s1=s.replace('rs(k < c2 ? c2 : k, sizeof(T))','rsf(this, k < c2 ? c2 : k, sizeof(T))')
s2=s.replace(m,'  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rsf(&d, k < c2 ? c2 : k, sizeof(T)); } }\n')
s3=s.replace(m,'  void rv(int k) { rvs(*this, k); } static void rvs(Ar& a, int k) { const int o = a.cap(); if (o < k) { int c2 = 2 * o; rsf(&a, k < c2 ? c2 : k, sizeof(T)); } }\n')
s4=s.replace('  void ia(int i, int c) {','  void ia(int i, int c) { ia_(this, i, c); } static void ia_(Ar* t, int i, int c) {')
q=re.search(r'void ia\(int i, int c\) \{.*?\n',s).group(0); print(q)
s5=s.replace(q,'void ia(int i, int c) { const int m = n, k = m + c; if (cap() < k) { int c2 = 2 * cap(); rsf(this, k < c2 ? c2 : k, sizeof(T)); } cp(d + i + c, d + i, m - i); n = k; } static void cp(T* e, const T* s, int n) { for (int j = n - 1; j >= 0; j--) e[j] = s[j]; }\n')
J=[(s1,1),(s2,2),(s3,3),(s5,5)]
for n,x in (('a',s),('b',s1),('c',s2),('d',s5)):
  J.append((x.replace('Ar<Ck*>& ch, const Wa* a) {','Ar<Ck*>* const p_, const Wa* a) {').replace('ch.','p_->').replace('ch[','(*p_)['),n+'ptr'))
  J.append((x.replace('Ar<Ck*>& ch, const Wa* a) {','Ar<Ck*>& c_, const Wa* a) { Ar<Ck*>& ch = c_;'),n+'cp'))
  J.append((x.replace('extern "C" void fn_00e7ca30(Ar<Ck*>& ch','static inline void ff(Ar<Ck*>& ch').replace('// as','extern "C" void fn_00e7ca30(Ar<Ck*>& c, const Wa* a) { ff(c, a); }\n// as'),n+'in'))
  J.append((x.replace('{ const int k = wr + 1; ch.rv(k); ch.n = k; }','ch.ss(wr + 1);'),n+'ss')); J.append((x.replace('ch.ia(rd, 1)','ch.ia(rd, 1); const int zz = 0'),n+'z'))
ev(J,out='hp/iu9',top=8); r=open(S+'/hp/iu9.cpp').read(); show(r,w=170); raw(r,n=0,m=40)
