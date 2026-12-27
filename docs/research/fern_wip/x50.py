from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00fc6928').read()
i=s.index('R::R('); B=s[i:s.index('// as')]
op=re.search(r'@{0}Aq& operator=.*?static void cpy.*?\} \}',s).group(0); print(op)
def mk(cc,ar,ret,ord):
    return 'Aq& operator=(const Aq& a) { if (%s) { if (c >= 0) fn_01057194(TM, d, cp() * sizeof(T), 24); %s d = (T*)fn_01057264(TM, %s * sizeof(T), 24); c = %s; } %s return *this; } static void cpy(T* p, const T* q, int k) { for (int i = 0; i < k; i++) p[i] = q[i]; }'%(cc,ar[0],ar[1],ord,ret)
O=[mk(cc,ar,r,o) for cc in ('cp() < a.n','a.n > cp()') for ar in (('int k = a.n;','k'),('','a.n')) for r in ('n = a.n; cpy(d, a.d, n);','const int k_ = a.n; n = k_; cpy(d, a.d, k_);') for o in ('a.n | (c & 0x40000000)','(c & 0x40000000) | a.n','a.n | int(c & 0x40000000u)')]
L=['{ if (m_8[i]) fn_01057274(m_8[i]); }','{ B* p = m_8[i]; if (p) fn_01057274(p); }']
def lp(k,m): return 'for (int i = 0; i < %s.n; i++) '%m+L[k].replace('m_8',m)
Bd=['R::R(const Aq<B*>& a, const Aq<B*>& b, void* s) { m_44 = s; m_8 = a; m_20 = b; '+x+' '+y+' }\n' for x,y in [(lp(k,'m_8'),lp(k,'m_20')) for k in (0,1)]+[('ar(m_8);','ar(m_20);'),('{ Aq<B*>& q = m_8; '+lp(0,'q')+' }','{ Aq<B*>& q = m_20; '+lp(0,'q')+' }')]]
Bd=[('static inline void ar(Aq<B*>& q) { '+lp(0,'q')+' }\n' if 'ar(m' in b else '')+b for b in Bd]
Bd+=[b.replace('void* s) { m_44 = s;','void* s) : m_44(s) {') for b in Bd]
R('00fc6928',[(op,O),(B,Bd)])
