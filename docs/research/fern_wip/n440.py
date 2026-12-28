import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n432; from n432 import *
def ov(x,c):
  t=bw(x,c); i=t.index('template <class E> bool Fb%s<E>::endw()'%x); t=t[:i]
  w=c!='char'
  t=t.replace('virtual int c6();','virtual int out(Mb@&, const E*, const E*, const E*&, char*, char*, char*&) const;'.replace('@',x)).replace('struct Cx%s {'%x,'template <class E> struct Cx%s { int outp(Mb%s& s, const E* a, const E* b, const E*& c, char* d, char* e, char*& f) const { return out(s, a, b, c, d, e, f); }'%(x,x)).replace('Cx%s* cvt;'%x,'Cx%s<E>* cvt;'%x)
  t=t.replace('bool endw();','bool endw(); static bool eqi(const int& a, const int& b) { return a == b; } virtual int v4(int c);').replace('u32 fn_00b90a28(','int fn_00b90660(char, void*); int fn_00bbea7c(u16, void*); u32 fn_00b90a28(')
  t=t.replace('void rback()','static bool putc(E c, Fi%s* f) { return %s(c, f) != -1; } void rback()'%(x,'fn_00bbea7c' if w else 'fn_00b90660'))
  t=t.replace('void setp(E* a','E* pptr() const { return *ipn; } E* epptr() const { return *ipc; } E* pninc() { return (*ipn)++; } void setp(E* a')
  t+='''template <class E> int Fb@<E>::v4(int m) { if (eqi(-1, m)) return 0;
  else if (this->pptr() != 0 && this->pptr() < this->epptr()) { *this->pninc() = (E)m; return m; }
  else if (fi == 0) return -1;
  else if (cvt == 0) return putc((E)m, fi) ? m : -1;
  else { const E ch = (E)m; const E* src; char* d; Bs<char> s(8, 0);
  for (;;) { switch (cvt->outp(st, &ch, &ch + 1, src, &*s.my(), &*s.my() + s.size(), d)) {
    case 1: case 0: { u32 n = d - &*s.my(); if (0 < n && n != fn_00b90a28(&*s.my(), 1, n, fi)) return -1; wr = true; if (src != &ch) return m;
      if (0 < n) ; else if (s.size() < 32) s.appendx(8, 0); else return -1; break; }
    case 3: return putc(ch, fi) ? m : -1;
    default: return -1; } } } }
template int Fb@<%s>::v4(int);
'''.replace('@',x)%c
  return t
if __name__=='__main__':
  for x,c,a,m in (('_01025f88','char','01025f88','c'),('_01029930','wchar_t','01029930','w')):
    t=ov(x,c); s='_ZN11Fb%sI%sE2v4Ei'%(x,m); r=run(a,s,[(t,'w')],['-O2']); print(a,r[0][0],r[0][1][:900] if r[0][0]>9000 else ''); open(S+'/w55%s.cpp'%m,'w').write(t)
