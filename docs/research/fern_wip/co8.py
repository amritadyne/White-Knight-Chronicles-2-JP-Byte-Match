from co7 import *
# where is c taken by reference?  returns / tests through a named bool / lxfrm out-parameter
SG={'v':b_,'o':b_.replace('const u32& h)','const u32& h, u32& r_)').replace('static inline u32','static inline void').replace('return c;','{ r_ = c; return; }'),
 'q':b_.replace('const u32& h)','const u32& h, u32* r_)').replace('static inline u32','static inline void').replace('return c;','{ *r_ = c; return; }')}
Co=C.replace('t->h)','t->h, c)'); Cq=C.replace('t->h)','t->h, &c)')
TE={'1':'if (c <= s.size()) break;','2':'bool ok = c <= s.size(); if (ok) break;','3':'if (s.fits(c)) break;','4':'if (s.fitp(&c)) break;','5':'if (Bs<E>::le(c, s.size())) break;','6':'if (!s.more(c)) break;','7':'({ const u32& z_ = c; z_ <= s.size(); })'}
TE['7']='if ('+TE['7']+') break;'
EXT='bool fits(const u32& n) const { return n <= m_n; }\n  bool fitp(const u32* n) const { return *n <= m_n; }\n  static bool le(const u32& a, const u32& b) { return a <= b; }\n  bool more(const u32& n) const { return m_n < n; }\n  '
def m8(g,t,lo,r,ft):
  call={'v':'c = %s;'%C,'o':Co+';','q':Cq+';'}[g]
  L={'a':'for (c = l - f; 0 < c; ) { s.resize(c); %s %s }','g':'c = l - f; while (0 < c) { s.resize(c); %s %s }','i':'for (; 0 < c; ) { s.resize(c); %s %s }','h':'for (;;) { if (!(0 < c)) break; s.resize(c); %s %s }','z':'while (c != 0) { s.resize(c); %s %s }'}[lo]%(call,TE[t])
  F={'0':FN%('u32',('c = l - f; ' if lo in 'ihz' else '')+L),'i':FR%('Bs<E> s; u32 c = l - f;\n  '+L+'\n  s.resize(c);'),'d':FR%('u32 c = l - f; Bs<E> s;\n  '+L+'\n  s.resize(c);')}[ft]
  return (HP+SG[g]+F).replace(RO,EXT+RZ[r])
def feat(s):
  O=O_(s)
  if not O: return None
  o=[re.sub(r'\s+',' ',x.strip()) for x in O]
  f1=any(re.match(r'lwz r\d+,20\(r3\)',x) for x in o)
  return f1,len(o),(cnt(nz(T_()),nz(O)),cnt(T_(),O))
if __name__=='__main__':
  J=[(m8(g,t,lo,r,ft),g+t+lo+r+ft) for g in SG for t in TE for lo in 'aihz' for r in ('0','b','f','a') for ft in '0id']
  with ThreadPoolExecutor(4) as p: R=[(x,j[1]) for x,j in zip(p.map(lambda j:feat(j[0]),J),J) if x]
  d=defaultdict(list)
  for x,n in R: d[x].append(n)
  print(len(J),len(R))
  for k in sorted(d,key=lambda k:(-k[0],-(k[1]>338),k[2]))[:14]: print(k,len(d[k]),d[k][:7])
