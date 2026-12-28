from hv1 import *; from cds import *
t=H()+'''
struct Pt { RO* m_0; RO* m_4; u8 m_8; int m_12; u8 m_16; void* m_20; u32 m_24, m_28; };
int cn(int t, int n) __asm__("fn_00d75c9c"); void cpm(void* d, const void* s, int n) __asm__("fn_00c86d2c");
struct Bs0 : RO { }; struct Mt : Bs0 { Ar<Pt> m_8; Ar<u16> m_20; Ar<u32> m_32; int m_44; Mt(const Pt* p, int n); virtual ~Mt(); };
Mt::Mt(const Pt* p, int n) { m_44 = 0; int a = 0, b = 0;
  for (int i = 0; i < n; i++) { const int c = cn(p[i].m_8, p[i].m_12); if (p[i].m_16 == 1) a += c; else if (p[i].m_16 == 2) b += c; }
  m_20.rv(a); m_32.rv(b); m_8.ss(n);
  for (int i = 0; i < n; i++) { const Pt& s = p[i]; Pt& e = m_8[i]; e = s; e.m_0->addr(); if (e.m_4) e.m_4->addr();
    if (s.m_16 == 1) { const int c = cn(s.m_8, s.m_12); const int k = m_20.n; m_20.ss(k + c); u16* d = &m_20[k]; cpm(d, s.m_20, c * 2); e.m_20 = d; }
    else if (s.m_16 == 2) { const int c = cn(s.m_8, s.m_12); const int k = m_32.n; m_32.ss(k + c); u32* d = &m_32[k]; cpm(d, s.m_20, c * 4); e.m_20 = d; } } }
// as ._ZN2MtC1EPK2Pti 00d74f50
'''
sw=t.replace('if (p[i].m_16 == 1) a += c; else if (p[i].m_16 == 2) b += c;','switch (p[i].m_16) { case 1: a += c; break; case 2: b += c; break; }')
def sw2(x): return x.replace('    if (s.m_16 == 1) { ','    switch (s.m_16) { case 1: { ').replace(' e.m_20 = d; }\n    else if (s.m_16 == 2) {',' e.m_20 = d; break; }\n    case 2: {').replace('e.m_20 = d; } } }\n// as','e.m_20 = d; break; } } } }\n// as')
if __name__=='__main__':
  init('00d74f50',t); J=[]
  for n,x in (('0',t),('s',sw),('t',sw2(t)),('st',sw2(sw))):
    for a,ar in [('',(A0,A0))]+perms(): J.append((rp(ar)(x),n+a))
  ev(J,out='hp/ia1',top=8); s=open(S+'/hp/ia1.cpp').read(); show(s,w=190); raw(s,n=0,m=40)
