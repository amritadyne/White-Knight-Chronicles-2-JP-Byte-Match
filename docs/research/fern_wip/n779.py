import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from n776 import *
B=ch('a','1','0','J',0)
def sub(a,b):
  def f(t): 
    assert a in t,a; return t.replace(a,b)
  return f
V=[
 {'0':lambda t:t,'a':sub('E operator*() const { if (!got) peek(); return val; }','E operator*() const { Ii_0103d110* t = (Ii_0103d110*)this; if (!t->got) t->peek(); return t->val; }'),'b':sub('E operator*() const { if (!got)','E operator*() const { if (!this->got)')},
 {'0':lambda t:t,'a':sub('bool eqx(const Ii_0103d110& r) const { if (!got) peekx();','bool eqx(const Ii_0103d110& r) const { const Ii_0103d110* t = this; if (!t->got) t->peekx();'),'b':sub('bool ne(const Ii_0103d110& r) const { return !eqx(r); }','bool ne(const Ii_0103d110& r) const { return !eqx(r); }\n  friend bool operator!=(const Ii_0103d110& a, const Ii_0103d110& b) { return !a.eqx(b); }')},
 {'0':lambda t:t,'a':sub('void inc() { if (b == 0','void inc() { Ii_0103d110* t = this; if (t->b == 0'),'b':sub('Ii_0103d110& operator++() { inc(); return *this; }','void operator++() { inc(); }')},
 {'0':lambda t:t,'a':lambda t:t.replace('!f.eqx(l)','f.ne(l)')},
 {'0':lambda t:t,'a':sub('  char* p = a;\n','  char* p = &a[0];\n'),'b':sub("  char* p = a;\n  if (f.eq(l)) ;","  char* p = (a);\n  if (f.eq(l)) { }"),'c':lambda t:t.replace('else if (!sd) p = a;','if (!sd) p = a;'),'d':sub('  char* p = a;\n','  char* p = a + 0;\n'),'e':lambda t:t.replace('&a[31]','a + 31'),'f':sub('  char* p = a;\n  if (f.eq(l)) ;','  char* p;\n  if (p = a, f.eq(l)) ;')},
]
J=[]
for c in itertools.product(*[sorted(v) for v in V]):
  t=B
  for v,k in zip(V,c): t=v[k](t)
  J.append((t,''.join(c)))
r=run(A,SY,J,['-O2']); print([x[:2] for x in r][:14],r[-1][:2]); open(S+'/ng_%s.cpp'%A,'w').write(J[r[0][2]][0])
