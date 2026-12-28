import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n440; from n440 import *
def un(x,c):
  t=ov(x,c); t=t[:t.index('template <class E> int Fb%s<E>::v4('%x)]; w=c!='char'
  # underflow is the stream buffer's own
  t=t.replace('virtual void v5();','virtual int v5(int c);').replace('virtual void v7();','virtual int v7();').replace('virtual void v8();','virtual int v8();')
  t=t.replace('void setp(E* a,','E* gptr0() const { return *ign; } E* egptr0() const { return *igc; } static int toi(const E& c) { return %s; } static bool eqi0(const int& a, const int& b) { return a == b; } void setp(E* a,'%('c' if w else '(unsigned char)c'))
  t+='''template <class E> int Sb@<E>::v7() { int m; if (gptr0() != 0 && gptr0() < egptr0()) return toi(*gptr0()); else if (eqi0(-1, m = v8())) return m; else { v5(m); return m; } }
template int Sb@<%s>::v7();
'''.replace('@',x)%c
  return t
if __name__=='__main__':
  for x,c,a,m in (('_01024760','char','01024760','c'),('_01027d04','wchar_t','01027d04','w')):
    t=un(x,c); s='_ZN11Sb%sI%sE2v7Ev'%(x,m); r=run(a,s,[(t,'w')],['-O2']); print(a,r[0][0],r[0][1][:900] if r[0][0]>9000 else ''); open(S+'/dn/sg_%s.cpp'%a,'w').write(t+'// as .%s %s\n'%(s,a))
