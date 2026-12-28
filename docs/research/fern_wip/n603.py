import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n600; from n601 import *
t0=mk('0','1','1110')
R={
'P':[('E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) ((Ii_A*)this)->b = 0; else ((Ii_A*)this)->val = (E)m; ((Ii_A*)this)->got = true; return val; }',
 ['','E peek() { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) b = 0; else val = (E)m; got = true; return val; }',
  'E peek() { if (b == 0) { got = true; return val; } int m = b->sgetc(); if (eqi(eof_(), m)) b = 0; else val = (E)m; got = true; return val; }',
  'E peek() const { Ii_A* t = (Ii_A*)this; int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) t->b = 0; else t->val = (E)m; t->got = true; return val; }',
  'E peek() const { Ii_A* t = (Ii_A*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = (E)m; t->got = true; return t->val; }'])],
'D':[('E operator*() const { if (!got) peek(); return val; }',['','E operator*() const { if (!got) ((Ii_A*)this)->peek(); return val; }'])],
'I':[('void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }',['','void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) b = 0, got = true; else got = false; }','bool inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; return got; }'])],
'S':[('int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }',['','int sgetc() { if (0 < gn()) return ti(*gp()); return under(); }'])],
'B':[('int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); }',['','int sbumpc() { if (0 < gn()) return ti(*gi()); return uflow(); }'])],
'G':[('E* gi() { ++*cn; ++*tl; return (*ig)++; }',['','E* gi() { E* p = (*ig)++; ++*cn; ++*tl; return p; }','E* gi() { ++*cn; ++*tl; E* p = *ig; *ig = p + 1; return p; }','E* gi() { *cn += 1; *tl += 1; return (*ig)++; }'])],
'E':[('static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }',['','static inline bool eqi(const int& a, const int& b) { return a == b; } static inline const int& eof__(const int& a) { return a; } static inline int eof_() { return -1; }','static inline bool eqi(int a, int b) { return a == b; } static inline int eof_() { return -1; }'])],
}
ks=list(R); J=[]
import random
f=lambda s:re.sub(r'_A\b','_'+a,s)
for k in ks: assert f(R[k][0][0]) in t0,k
for c in itertools.product(*[range(len(R[k][0][1])) for k in ks]):
  t=t0
  for k,i in zip(ks,c):
    if i: t=t.replace(f(R[k][0][0]),f(R[k][0][1][i]))
  J.append((t,''.join(map(str,c))))
if __name__=='__main__': 
  print(len(J)); r=run(a,sy,J,['-O2']); print(r[:6]); open(S+'/tg1.cpp','w').write(J[r[0][2]][0])
