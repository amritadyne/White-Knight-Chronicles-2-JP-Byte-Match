import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n510; from n510 import *
BODY2='''u32 Ty::query(const Bx& b, Kt* out, int max) const {
  @EO
  @ND @SZ
  Nu n_; Nd& n = n_.x; n = *nd;
  const Nd** st = (const Nd**)TM->get(sz); const Nd** sp = st; @C Bx c = b;
  for (;;) {
    if (n.leaf()) {
      if (!(@E)) {
        int k = n.cnt; const Pr* r = p + (n.w & 0x7fffffff); const u16* z = &r->kh;
        for (int i = 0; i < k; i++, z += 8) { @LP }
      }
      if (sp == st) break; nd = *--sp; n = *nd;
    } else {
      int a = n.axis(); const Nd* l = (const Nd*)((const char*)nd + nd->off()); nd = l;
      float oo = o(a), e_ = e(a); float f = e_ * (n.s[0] / 65535.0f) + oo;
      if (!(f > c.hi(a))) { float g = e_ * (n.s[1] / 65535.0f) + oo; const Nd* h = l + 1; @G }
      n = *nd;
    }
  }
done: TM->put(st); return c_;
}
'''
CAL='Kt key; V mn, mx; Pr::uq(z, key, mn, mx, e, o); VU m = (VU)vec_and(vec_cmpge(mx, b.lo.q), vec_cmpge(b.hi.q, mn)); m = vec_or(g_mask.m[14], m); '
A1='vec_all_eq(m, (VU)vec_splat_s32(-1))'
LP={'a':CAL+'if (out) if ('+A1+') { *out++ = key; c_++; if (c_ >= max) goto done; }','b':'if (out) { '+CAL+'if ('+A1+') { *out++ = key; c_++; if (c_ >= max) goto done; } }','c':CAL+'if (out && '+A1+') { *out++ = key; c_++; if (c_ >= max) goto done; }','d':CAL+'if ('+A1+' && out) { *out++ = key; c_++; if (c_ >= max) goto done; }'}
E={'a':'n.empty()','b':'(n.w ^ 0x80000000) == 0xffffffffu','c':'(int)n.w == 0x7fffffff','d':'(n.w | 0x80000000) == 0xffffffffu','e':'(n.w & 0x7fffffff) == 0x7fffffff'}
G={'a':'if (g < c.lo(a)) nd = h; else *sp++ = h;','b':'if (!(g < c.lo(a))) *sp++ = h; else nd = h;'}
C_={'a':('','int c_ = 0;'),'b':('int c_ = 0;','')}
def mk(eo,sz,lp,e,g,c):
  return head+MEM+BODY2.replace('@EO',EO[eo]).replace('@SZ',SZ[sz]).replace('@LP',LP[lp]).replace('@E',E[e]).replace('@G',G[g]).replace('@ND',C_[c][0]+' const Nd* nd = this->nd; const Pr* p = pr;').replace('@C',C_[c][1])
if __name__=='__main__':
  J=[(mk(*k),''.join(k)) for k in itertools.product('x','b',LP,E,G,C_)]
  r=run('01023548',SY3,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:900] if z_[0]>9000 else '') for z_ in r][:22]); open(S+'/w98.cpp','w').write(J[r[0][2]][0])
