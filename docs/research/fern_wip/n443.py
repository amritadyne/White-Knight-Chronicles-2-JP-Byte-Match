import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n440; from n440 import *
def uf(x,c):
  t=ov(x,c); t=t[:t.index('template <class E> int Fb%s<E>::v4('%x)]; w=c!='char'
  t=t.replace('virtual int c5();','virtual int in(Mb@&, const char*, const char*, const char*&, E*, E*, E*&) const; int inp(Mb@& s, const char* a, const char* b, const char*& c, E* d, E* e, E*& f) const { return in(s, a, b, c, d, e, f); }'.replace('@',x))
  t=t.replace('virtual void v8();','virtual int v8();').replace('virtual int v4(int c);','virtual int v4(int c); virtual int v8();')
  t=t.replace('int fn_00b90660(','int fn_00bbe56c(void*); int fn_00bbf984(char, void*); int fn_00bbeee4(void*); int fn_00b90660(')
  t=t.replace('E* pninc()','E* gptr0() const { return *ign; } E* egptr0() const { return *igc; } E* gninc() { E* q = (*ign)++; ++*sa; ++*sb; return q; } E* pninc()').replace('void setp(E* a,','void setp(E* a,')
  t=t.replace('void rback()','static bool getc(E& c, Fi@* f) { int m = fn_00bbe56c(f); if (m == -1) return false; else { c = (E)m; return true; } } static int toi(const E& c) { return %s; } void rback()'.replace('@',x)%('c' if w else '(unsigned char)c'))
  t+='''template <class E> int Fb@<E>::v8() { if (this->gptr0() != 0 && this->gptr0() < this->egptr0()) return toi(*this->gninc());
  else if (fi == 0) return -1;
  else if (cvt == 0) { E ch; return getc(ch, fi) ? toi(ch) : -1; }
  else { Bs<char> s; for (;;) { E ch, *d; const char* q; int nl; int m = fn_00bbe56c(fi); if (m == -1) return -1;
    s.appendx(1, (char)m);
    switch (cvt->inp(st, &*s.my(), &*s.my() + s.size(), q, &ch, &ch + 1, d)) {
    case 1: case 0: if (d != &ch) { for (nl = (int)(&*s.my() + s.size() - q); 0 < nl;) fn_00bbf984(q[--nl], fi); return toi(ch); } else s.erase(0, q - &*s.my()); break;
    case 3: if (s.size() < sizeof(E)) break; fn_00b90ec8((char*)&ch, &*s.my(), sizeof(E)); return toi(ch);
    default: return -1; } } } }
template int Fb@<%s>::v8();
'''.replace('@',x)%c
  return t
if __name__=='__main__':
  for x,c,a,m in (('_010259a0','char','010259a0','c'),('_0102ac78','wchar_t','0102ac78','w')):
    t=uf(x,c); s='_ZN11Fb%sI%sE2v8Ev'%(x,m); r=run(a,s,[(t,'w')],['-O2']); print(a,r[0][0],r[0][1][:900] if r[0][0]>9000 else ''); open(S+'/w58%s.cpp'%m,'w').write(t)
