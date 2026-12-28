from hv1 import *; from cds import *
from hw5 import OPA
AS='static void cpy(T* d, const T* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }\n  '+OPA+'\n  int cap() const'
t=H('01057264','01057194','010572f4','010571c4',27).replace('int cap() const',AS).replace('fn_00c91ca4','fn_01057274')+'''
struct Pd : RO { Ar<RO*> m_8, m_20; Ar<u32> m_32; u32 m_44; Pd(const Ar<RO*>& a, const Ar<RO*>& b, u32 u, const Ar<u32>& c); virtual ~Pd(); };
Pd::Pd(const Ar<RO*>& a, const Ar<RO*>& b, u32 u, const Ar<u32>& c) : m_44(u) { m_8 = a; m_20 = b; for (int i = 0; i < m_8.n; i++) if (m_8[i]) m_8[i]->addr(); for (int i = 0; i < m_20.n; i++) if (m_20[i]) m_20[i]->addr(); m_32 = c; }
// as ._ZN2PdC1ERK2ArIP2ROES5_jRKS0_IjE 00fc85f0
'''
if __name__=='__main__': go('00fc85f0',t,perms()+[('bd',(': m_44(u) {','{ m_44 = u;'))],m=60)
