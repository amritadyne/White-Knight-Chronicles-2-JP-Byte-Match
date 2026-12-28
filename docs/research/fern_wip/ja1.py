from hv1 import *; from cds import *; import gmk,itertools
h=H('01057264','01057194','010572f4','010571c4',27) 
h=h.replace('fn_00c91ca4','fn_01057274').replace('template <class T> struct Ar : AB {','extern "C" void rsf(void*, int, int) __asm__("fn_010571c4");\ntemplate <class T> struct Ar : AB {').replace('rs(k < c2 ? c2 : k, sizeof(T))','rsf(this, k < c2 ? c2 : k, sizeof(T))').replace('  void ss(int k) {','  void ssv(int k, const T& v) { const int o = n; if (k > o) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; }\n  void ss(int k) {')
t=h+'''
struct Mt { float m_0; int m_4; float m_8, m_c, m_10, m_14, m_18, m_1c, m_20, m_24, m_28, m_2c; Mt() { df(); } void df() { m_0 = 0.17f; m_4 = 0; m_8 = 1.0f; m_c = 0.6f; m_10 = 0.05f; m_14 = 1.4f; m_18 = 1.8f; m_1c = 0.1f; m_20 = 0.3f; m_24 = 0.3f; m_28 = 0.03f; m_2c = 0.1f; } };
struct M64 { float f[16]; }; struct Mp { u32 a; const s16* m_4; u32 b, c; int m_10; };
struct Sk : RO { void* m_8; int m_c; u32 p[4]; const int* m_20; u32 q[2]; const Mp* m_2c; };
struct Pl { int m_0; void* m_4; const s16* m_8; int m_c; Pl() : m_c(0) {} void up(M64* d) __asm__("fn_00fcaf90"); };
struct Ob { Ar<Mt> m_0; Ar<u32> m_c; Pl m_18; Ar<M64> m_28; const Sk* m_34; Ar<s16> m_38; Ob(const Sk* s); };
Ob::Ob(const Sk* s) : m_34(s) { m_34->addr(); m_0.ss(1); m_0[0].df(); const int k = s->m_c;
  if (s->m_2c->m_10 == k) { m_38.ssv(k, -1); for (int i = 0; i < s->m_2c->m_10; i++) m_38[i] = s->m_2c->m_4[i]; }
  else { m_38.ssv(k, -1); for (int i = 0; i < s->m_2c->m_10; i++) { const int j = s->m_20[i]; if (j >= 0) { int r = -1, q = i; do { q = s->m_2c->m_4[q]; if (q < 0) break; r = s->m_20[q]; } while (r < 0); m_38[j] = r; } } }
  m_18.m_0 = k; m_18.m_4 = s->m_8; m_18.m_8 = m_38.d; m_28.ss(k); m_18.up(m_28.d); }
// as ._ZN2ObC1EPK2Sk 00fc5e80
'''
if __name__=='__main__': go('00fc5e80',t,w=170,m=90)
