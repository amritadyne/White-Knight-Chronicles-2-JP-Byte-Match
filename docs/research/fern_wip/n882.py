import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n880 import *; from lpc import lpc
from concurrent.futures import ThreadPoolExecutor
H=open(S+'/inc/wkc2_xstring.h').read(); M="T::mov(my() + o + n, my() + o, m_n - o); chassign(o, n, c); eos(k);"
MT="    u32 k;\n    if (0 < n && grow(k = m_n + n)) { "+M+" }\n    return *this;\n  }\n#endif"
assert MT in H
def hb(b): return lambda h: h.replace(MT,b+"\n    return *this;\n  }\n#endif")
HV={'0':lambda h:h,
'a':hb("    if (0 < n) { u32 k = m_n + n; if (grow(k)) { "+M+" } }"),
'b':hb("    if (n != 0) { u32 k = m_n + n; if (grow(k)) { "+M+" } }"),
'c':hb("    u32 k; if (n == 0) return *this; k = m_n + n; if (!grow(k)) return *this; "+M),
'd':hb("    u32 k; if (0 < n && grow(k = m_n + n)) { E* q_ = my(); T::mov(q_ + o + n, q_ + o, m_n - o); chassign(o, n, c); eos(k); }"),
'e':hb("    u32 k; if (0 < n && grow(k = m_n + n)) { E* q_ = my() + o; T::mov(q_ + n, q_, m_n - o); chassign(o, n, c); eos(k); }"),
'f':hb("    u32 k; if (0 < n && grow(k = m_n + n)) { "+M.replace('chassign(o, n, c)','if (n == 1) *(my() + o) = c; else T::set(my() + o, n, c)')+" }"),
'g':hb("    u32 k; if (0 < n && grow(k = m_n + n, false)) { "+M+" }"),
'h':hb("    u32 k = m_n + n; if (0 < n && grow(k)) { "+M+" }"),
'my1':lambda h:h.replace("  E* my() { return m_r < BUF ? u.b : u.p; }","  E* my() { return BUF <= m_r ? u.p : u.b; }"),
'my3':lambda h:h.replace("  const E* my() const { return BUF <= m_r ? u.p : u.b; }","  const E* my() const { return m_r < BUF ? u.b : u.p; }"),
'or':lambda h:h.replace("  XS_AI Bs& insert(u32 o, u32 n, E c) {\n    if (m_n < o) ((Xb*)this)->xran();\n    if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen();","  XS_AI Bs& insert(u32 o, u32 n, E c) {\n    if (size() < o) ((Xb*)this)->xran();\n    if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen();"),
}
os.makedirs(S+'/hv',exist_ok=True)
for k,f in HV.items():
  h=f(H)
  if k!='0' and h==H: print('same',k)
  open(S+'/hv/'+k+'.h','w').write(h)
def hsrc(k,f,n=31): return fp(OA,n,f).replace('"wkc2_xstring.h"','"%s/hv/%s.h"'%(S,k))
if __name__=='__main__':
  J=[(hsrc(k,lambda t:X[x](spl(1)(V['psg'](t)))),k+'/'+x) for k in HV for x in ('0','lab')]
  with ThreadPoolExecutor(4) as p: L=list(p.map(lambda j:lpc(j[0],j[1].replace('/','_')),J))
  r=run(AP,YP,J,['-O2']); print([(x[0],x[1],L[x[2]][:1]) for x in r])
