import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n440; from n440 import *
def un(x,c,V):
  t=ov(x,c); t=t[:t.index('template <class E> int Fb%s<E>::v4('%x)]; w=c!='char'
  t=t.replace('virtual void v5();','virtual int v5(int c);').replace('virtual void v7();','virtual int v7();').replace('virtual void v8();','virtual int v8();').replace('virtual int v4(int c);','virtual int v4(int c); virtual int v7();')
  t=t.replace('void setp(E* a,','E* gptr0() const { return *ign; } E* egptr0() const { return *igc; } static int toi(const E& c) { return %s; } static bool eqi0(const int& a, const int& b) { return a == b; } void setp(E* a,'%('c' if w else '(unsigned char)c'))
  t+=('''template <class E> int Fb@<E>::v7() { int m; if (G0 != 0 && G0 < G1) return this->toi(*G0); else if (this->eqi0(-1, m = this->v8())) return m; else { this->v5(m); return m; } }
template int Fb@<%s>::v7();
'''.replace('G0',V[0]).replace('G1',V[1])).replace('@',x)%c
  return t
VV=[('this->gptr0()','this->egptr0()'),('Sb@<E>::gptr0()','Sb@<E>::egptr0()')]
if __name__=='__main__':
  for x,c,a,m in (('_01024760','char','01024760','c'),('_01027d04','wchar_t','01027d04','w')):
    s='_ZN11Fb%sI%sE2v7Ev'%(x,m); J=[(un(x,c,V),V[0]) for V in VV]
    b=J[0][0]; J.append((b.replace('this->v8()','v8()').replace('this->v5(m)','v5(m)'),'novis')); J.append((b.replace('int m; if (','int m; for (int i = 0; i < 2; ++i) ; if ('),'L'))
    J.append((b.replace('return m; else { this->v5(m); return m; }','return m; this->v5(m); return m;'),'e2'))
    r=run(a,s,J,['-O2']); print(a,[(q[0],J[q[2]][1]) for q in r],r[0][1][:900] if r[0][0]>9000 else ''); open(S+'/dn/sg_%s.cpp'%a,'w').write(J[r[0][2]][0]+'// as .%s %s\n'%(s,a))
