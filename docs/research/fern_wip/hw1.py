from hv1 import *
t5=H()+'''
extern const V4 g_z, g_sm, g_in; extern const V4 g_i[]; extern V4 g_gz;
struct Is { hkBool m_0, m_1; s16 m_2; void* m_4; s16 m_8, m_10; void* m_12; void* m_16; RO** m_20; int m_24; char p28; hkBool m_29, m_30; char x; hkV m_32, m_48; Is(RO* const* e, int n, const hkV& g); };
static inline void cw(void* d, const void* s, int n) { u32* a = (u32*)d; const u32* b = (const u32*)s; const int k = n >> 2; for (int i = 0; i < k; i++) a[i] = b[i]; }
Is::Is(RO* const* e, int n, const hkV& g) : m_0(true), m_1(true), m_2(0), m_4(0), m_8(0), m_10(1), m_12(0), m_16(0) { m_48 = g;
  const int by = n * 4; m_20 = (RO**)TM->al(by, 40); m_24 = n; m_30 = true; cw(m_20, e, by); for (int i = 0; i < n; i++) m_20[i]->addr();
  m_29 = false; m_32.q = g_z; { union { V4 q; float f[4]; } u; u.f[0] = 0.001f; V4 d = vec_andc(vec_sub(g.q, g_gz), g_sm); V4 e_ = vec_splat(u.q, 0); m_28x = !vec_all_eq(vec_or((V4)vec_cmpge(e_, d), g_i[14]), (V4)vec_splat_s32(-1)); } }
// as ._ZN2IsC1EPKP2ROiRK3hkV 00d82aa8
'''
t5=t5.replace('char p28; hkBool m_29','hkBool m_28x, m_29').replace('vec_all_eq(vec_or((V4)vec_cmpge(e_, d), g_i[14]), (V4)vec_splat_s32(-1))','vec_all_eq((vector signed int)vec_or((V4)vec_cmpge(e_, d), g_i[14]), vec_splat_s32(-1))')
if __name__=='__main__':
  go('00d82aa8',t5,[('ne',('= !vec_all_eq(','= !(bool)vec_all_eq(')),('lt',('true), m_1(true)','true), m_1(true)'))],m=60)
