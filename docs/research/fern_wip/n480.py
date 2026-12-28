import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
HK=['-O3','-fno-strict-aliasing','-fno-exceptions']
H='''#include "wkc2.h"
#include <altivec.h>
typedef vector float V; typedef vector unsigned int VU; typedef vector unsigned short VS;
struct V4 { V q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } };
struct Bx { V4 lo, hi; };
template <class T> struct Ar { T* d; int n; int c; void push(const T& v) { if (n == (c & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n++] = v; } static void fn_010572f4(void*, int) __asm__("fn_010572f4"); };
struct Nd { u32 w; union { u32 cnt; u16 s[2]; };
  bool leaf() const { return (int)w >= 0; } bool empty() const { return w == 0x7fffffff; } int axis() const { return w & 3; } u32 off() const { return w & 0x7ffffffc; } };
struct Pr { u16 lo[3]; u16 kh; u16 hi[3]; u16 kl; u32 key() const { return (u32)kh << 16 | kl; } };
extern VU g_mask[]; extern V g_scale;
struct Tr { 
  static void q(Tr* t, const Nd* n, const Pr* p, const V4& e, const V4& o, const Bx& b, Ar<u32>& out); };
void Tr::q(Tr* t, const Nd* nd, const Pr* p, const V4& e, const V4& o, const Bx& b, Ar<u32>& out) {
  Nd n = *nd;
  if (n.leaf()) { @X
    int k = n.cnt; const Pr* r = p + n.w;
    for (int i = 0; i < k; i++) { @T if (hit) out.push(r[i].key()); }
  } else {
    int a = n.axis(); const Nd* l = (const Nd*)((const char*)nd + nd->off()); const Nd* h = l + 1;
    @S
  } }
'''
SP=['float f = e(a) * (n.s[0] / 65535.0f) + o(a); if (f > b.hi(a)) { q(t, l, p, e, o, b, out); return; } float g = e(a) * (n.s[1] / 65535.0f) + o(a); if (g < b.lo(a)) { q(t, h, p, e, o, b, out); return; } q(t, l, p, e, o, b, out); q(t, h, p, e, o, b, out);',
 'float f = e(a) * (n.s[0] / 65535.0f) + o(a); float g = e(a) * (n.s[1] / 65535.0f) + o(a); if (f > b.hi(a)) q(t, l, p, e, o, b, out); else if (g < b.lo(a)) q(t, h, p, e, o, b, out); else { q(t, l, p, e, o, b, out); q(t, h, p, e, o, b, out); }']
TT=['VS u = *(const VS*)&r[i]; V s = vec_madd(g_scale, e.q, (V){0.0f, 0.0f, 0.0f, 0.0f}); VS z = (VS)@Z; V mx = vec_madd(s, vec_ctf((VU)vec_mergel(z, u), 0), o.q); V mn = vec_madd(s, vec_ctf((VU)vec_mergeh(z, u), 0), o.q); VU m = (VU)vec_and(vec_cmpge(mx, b.lo.q), vec_cmpge(b.hi.q, mn)); m = vec_or(g_mask[14], m); bool hit = vec_all_eq(m, (VU)vec_splat_s32(-1));']
Zs=['vec_splat_u32(0)','(VU){0, 0, 0, 0}','vec_splat_u16(0)']
Xs=['if (n.empty()) return;','if (n.w == 0x7fffffff) return;']
def mk(s,t,z,x): return H.replace('@S',SP[s]).replace('@T',TT[t]).replace('@Z',Zs[z]).replace('@X',Xs[x])
J=[(mk(*q),str(q)) for q in itertools.product(range(2),range(1),range(3),range(1))]
SY='_ZN2Tr1qEPS_PK2NdPK2PrRK2V4S9_RK2BxR2ArIjE'
if __name__=='__main__':
  r=run('01022dc8',SY,J,HK); print([(z[0],J[z[2]][1],z[1][:600] if z[0]>9000 else '') for z in r][:14]); open(S+'/w80.cpp','w').write(J[r[0][2]][0])
