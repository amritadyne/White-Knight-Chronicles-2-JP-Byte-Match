from hv1 import *; from cds import *; import re
print(open(S+'/ig6.py').read()[:0],end='')
import io,sys
_o=sys.stdout; sys.stdout=io.StringIO(); exec(open(S+'/ig6.py').read().split("for n in ('castb'")[0]); sys.stdout=_o
b=[x for x,k in J if k=='castb'][0]
sm=b[b.index('struct Sm {'):b.index('struct Ch {')].rstrip('\n'); print(sm)
f1=re.search(r' void f1\(\) \{.*',b).group(0); print(f1)
SM=['''struct Sb { Pe* m_d; int m_n; int m_h; u32 g2(const void* k, u64 d) const __asm__("fn_01056a54"); void clr() __asm__("fn_01056b04"); ~Sb() __asm__("fn_01056ae4"); int sz() const { return m_n; } }; struct Sm { Sb b; void clr() { b.clr(); } u32 g2(const void* k, u64 d) const { return b.g2(k, d); } int sz() const { return b.m_n; } };''',
'''struct Sb { Pe* m_d; int m_n; int m_h; u32 g2(const void* k, u64 d) const __asm__("fn_01056a54"); void clr() __asm__("fn_01056b04"); ~Sb() __asm__("fn_01056ae4"); int sz() const { return m_n; } }; struct Sm : Sb { };''',
'''struct Sm; struct Sb { Pe* m_d; int m_n; int m_h; u32 g2(const void* k, u64 d) const __asm__("fn_01056a54"); void clr() __asm__("fn_01056b04"); void dt() __asm__("fn_01056ae4"); int sz() const { return m_n; } }; struct Sm { Pe* m_d; int m_n; int m_h; void clr() { ((Sb*)this)->clr(); } u32 g2(const void* k, u64 d) const { return ((const Sb*)this)->g2(k, d); } int sz() const { return m_n; } ~Sm() { ((Sb*)this)->dt(); } };''',
'''struct Sb { Pe* m_d; int m_n; int m_h; u32 g2(const void* k, u64 d) const __asm__("fn_01056a54"); void clr() __asm__("fn_01056b04"); int sz() const { return m_n; } }; struct Sm : Sb { ~Sm() __asm__("fn_01056ae4"); };''']
F=[f1.replace('m_28.sz() > 0','m_28.m_n > 0') if 'm_n; int m_h' in sm else f1, f1.replace(') { for (long i',') for (long i').replace('} } }','} }') , f1.replace('if (m_48 && m_28.sz() > 0) {','if (!m_48 || m_28.sz() <= 0) return; {'),f1.replace('{ if (m_48','{ const Sm& q = m_28; if (m_48').replace('m_28.g2','q.g2').replace('m_28.sz','q.sz'),f1.replace('{ if (m_48','{ const Sm* const q = &m_28; if (m_48').replace('m_28.g2','q->g2').replace('m_28.sz','q->sz')]
fr=re.search(r'u32 g2\(const void\* k, u64 d\) const __asm__\("fn_01056a54"\);',b).group(0)
lp=re.search(r'for \(long i = m_16.*?\) \{',f1).group(0)
s=cds('00d11bc0',b,[('sm',sm,SM),('f1',f1,F),('call','f1(); f2(); TT->fst(m_12);',['if (m_48) f1(); f2(); TT->fst(m_12);','f1(); f2(); { TN* h = TT; h->fst(m_12); }']),('clr','m_8 = 0; m_16.clr(); m_28.clr();',['m_16.clr(); m_28.clr(); m_8 = 0;','m_16.clr(); m_8 = 0; m_28.clr();','{ Pm& a = m_16; Sm& c = m_28; m_8 = 0; a.clr(); c.clr(); }'])],secs=60,out='hp/ig7'); show(s); raw(s,n=0,m=40)
