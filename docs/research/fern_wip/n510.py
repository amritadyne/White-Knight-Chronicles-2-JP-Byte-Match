import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; HK=['-O3','-fno-strict-aliasing','-fno-exceptions']
base=open(S+'/w96.cpp').read(); head=base[:base.index('void Tr::q(')]; head=head+'static inline V4 sb(const V4& a, const V4& b) { V4 r; r.q = vec_sub(a.q, b.q); return r; }\n'
MEM='''struct Mem { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void* av(int n); virtual void fv(void* p); int a4, a8, ac; char* cur; int p14; char* bas; char* lim;
  void* get(int n) { char* p = cur; char* e = p + n; if (lim >= e) { cur = e; return p; } return av(n); }
  void put(void* p) { cur = (char*)p; if (bas == cur) fv(p); } };
extern __thread Mem* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct Ty { const Nd* nd; int p1[2]; int cnt; int p2[3]; const Pr* pr; int p3[4]; V4 lo, hi; u32 query(const Bx& b, Kt* out, int max) const; };
'''
BODY='''u32 Ty::query(const Bx& b, Kt* out, int max) const {
  @EO
  int c_ = 0; @SZ
  const Nd** st = (const Nd**)TM->get(sz); const Nd** sp = st;
  const Nd* nd = this->nd; const Pr* p = pr; Bx c = b;
  Nu n_; Nd& n = n_.x; n = *nd;
  for (;;) {
    if (n.leaf()) {
      if (!n.empty()) {
        int k = n.cnt; const Pr* r = p + (n.w & 0x7fffffff); const u16* z = &r->kh;
        for (int i = 0; i < k; i++, z += 8) { Kt key; V mn, mx; Pr::uq(z, key, mn, mx, e, o); VU m = (VU)vec_and(vec_cmpge(mx, b.lo.q), vec_cmpge(b.hi.q, mn)); m = vec_or(g_mask.m[14], m); bool hit = vec_all_eq(m, (VU)vec_splat_s32(-1)); if (hit) { @HIT } }
      }
      if (sp == st) break; nd = *--sp; n = *nd;
    } else {
      int a = n.axis(); const Nd* l = (const Nd*)((const char*)nd + nd->off()); @H
      float f = ee(a); if (f > c.hi(a)) { nd = l; n = *nd; } else { @G }
    }
  }
done: TM->put(st); return c_;
}
'''
F={'f':'float oo = o(a), e_ = e(a); float f = e_ * (n.s[0] / 65535.0f) + oo;'}
G={'1':'float g = e_ * (n.s[1] / 65535.0f) + oo; const Nd* h = l + 1; if (g < c.lo(a)) { nd = h; n = *nd; } else { *sp++ = h; nd = l; n = *nd; }','2':'float g = e_ * (n.s[1] / 65535.0f) + oo; const Nd* h = l + 1; if (!(g < c.lo(a))) { *sp++ = h; nd = l; } else nd = h; n = *nd;'}
HIT={'a':'if (out) { *out++ = key; c_++; if (c_ >= max) goto done; }','b':'if (out) { *out = key; c_++; out++; if (max <= c_) goto done; }'}
SZ={'a':'int sz = 128 * 4 + 16; if (cnt > 0) sz = (cnt * 4 + 16) & ~15;','b':'int m_ = 128; if (cnt > 0) m_ = cnt; int sz = (m_ * 4 + 16) & ~15;','c':'int m_ = cnt > 0 ? cnt : 128; int sz = (m_ * 4 + 16) & ~15;'}
EO={'a':'V4 o; o.q = lo.q; V4 e; e.q = vec_sub(hi.q, lo.q);','b':'V4 e; e.q = vec_sub(hi.q, lo.q); V4 o; o.q = lo.q;','x':'struct { V4 e, o; } x; x.o.q = lo.q; x.e.q = vec_sub(hi.q, lo.q); V4& e = x.e; V4& o = x.o;'}
J=[]
def mk(eo,sz,g,h): return head+MEM+BODY.replace('@EO',EO[eo]).replace('@SZ',SZ[sz]).replace('float f = ee(a);',F['f']).replace('@G',G[g]).replace('@HIT',HIT[h]).replace('@H','')
SY3='_ZNK2Ty5queryERK2BxP2Kti'
if __name__=='__main__':
  for k in itertools.product(EO,SZ,G,HIT): J.append((mk(*k),''.join(k)))
  r=run('01023548',SY3,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:900] if z_[0]>9000 else '') for z_ in r][:12]); open(S+'/w97.cpp','w').write(J[r[0][2]][0])
