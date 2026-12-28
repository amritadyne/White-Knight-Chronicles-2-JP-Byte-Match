from hv1 import *; from cds import *; import itertools
t=H().replace('  void ss(int k) {','  void rx(int k) { if (cap() < k) rs(k, sizeof(T)); } void ssv(int k, const T& v) { rv(k); for (int i = n; i < k; i++) d[i] = v; n = k; }\n  void ss(int k) {')+'''
struct Cin { u32 a[4]; int m_10; u32 b[3]; int m_20; };
struct V48 { float f[12]; };
struct Sv__ { const Cin* m_0; Ar<int> m_4; Ar<V48> m_10; Ar<int> m_1c; Ar<u32> m_2c_; 
};
struct Sw { const Cin* m_0; Ar<V48> m_4; Ar<V48> m_10; Ar<int> m_1c; hkBool m_28, m_29; Ar<u32> m_2c; Sw(int mode, const Cin* c, const void* const* v); };
extern "C" void cpy(void* d, const void* s, int n) __asm__("fn_01057484");
Sw::Sw(int mode, const Cin* c, const void* const* v) : m_0(c) {
  const int n = m_0->m_10; m_10.ss(n); m_4.ss(n); m_1c.ss(n);
  if (mode == 1) { cpy(m_4.d, *v, m_0->m_10 * 48); const int k = m_0->m_10; for (int i = 0; i < k; i++) m_1c[i] = 2; m_29 = true; m_28 = false; }
  else { cpy(m_10.d, *v, m_0->m_10 * 48); const int k = m_0->m_10; for (int i = 0; i < k; i++) m_1c[i] = 1; m_29 = false; m_28 = true; }
  m_2c.rx((m_0->m_20 + 3) & ~3); const int w = m_0->m_20; m_2c.ssv(w, 0u); }
// as ._ZN2SwC1EiPK3CinPKPKv 00f77318
'''
if __name__=='__main__':
  go('00f77318',t,w=170,m=70)
