exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
SN='''typedef long long s64; struct Ls { Ls *n, *p; }; struct Cb { char z[4]; void (*m_4)(void*); char z1[16]; void (*m_24)(void*); void (*m_28)(void*, int*, int*); };
struct Sn { Ls l; int m_8; u32 m_12; char z0[2]; s16 m_18; int m_20; char z9[10]; s16 m_34; char z1[24]; char m_60[228]; u8 m_288, m_289; char z2[3]; u8 m_293; char z22[2]; Cb* m_296; int m_300; int m_304; char z3[232]; int m_540; s64 m_544; float m_552, m_556, m_560; };
extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00a92520(); void fn_00a91634(); u32 fn_00a9844c(int); float fn_00a98418(int); float fn_00a983e4(int); float fn_00a983b0(int); void fn_00a7a920(int); int fn_00a7af6c(u32, int, u32); void fn_00a79f8c(int, int, int); void fn_00a94c20(int); }
'''
H=SN
O=[]
for c in ('if (r & 4) f &= ~66; if (!(r & 2)) { f &= ~2; f |= 16; }','if (r & 4) f &= ~66; if (!(r & 2)) f = (f & ~2) | 16;'):
 for fl in ('u32 f = s->m_12; u32 r = fn_00a9844c(h); f = (f & ~322) | 32 | (r & 322);','u32 f = s->m_12; u32 r = fn_00a9844c(h); f &= ~322; f |= 32; f |= r & 322;','u32 f = s->m_12; u32 r = fn_00a9844c(h); f &= ~322; f |= r & 322; f |= 32;'):
  for tt in ('if (!(r & 4)) s->m_544 += (int)(t * 48000.0f);','if (!(r & 4)) { int k = (int)(t * 48000.0f); s->m_544 += k; }'):
   O.append('int h = s->m_304; if (h < 0) return; fn_00a92520(); %s %s s->m_12 = f; %s s->m_552 = fn_00a98418(h); s->m_556 = fn_00a983e4(h); s->m_560 = fn_00a983b0(h); fn_00a91634();'%(fl,c,tt))
G('00aa46b8','Sn* s, float t','P2Snf',O,w=500)
O=[]
for x in ('Sn* s = fn_00a9c84c(id, "SetStrBufCB"); if (!s) return 0; if (s->m_34 >= 0) { fn_00a7a920(s->m_34); s->m_34 = -1; } if (n > 0) { s->m_34 = fn_00a7af6c(b, n, m); if (s->m_34 < 0) return 0; if (s->m_296->m_28) { int a, c; s->m_296->m_28(s, &a, &c); fn_00a79f8c(s->m_34, a, c); } } return 1;',
 'Sn* s = fn_00a9c84c(id, "SetStrBufCB"); if (s) { if (s->m_34 >= 0) { fn_00a7a920(s->m_34); s->m_34 = -1; } if (n <= 0) return 1; s->m_34 = fn_00a7af6c(b, n, m); if (s->m_34 >= 0) { if (s->m_296->m_28) { int a, c; s->m_296->m_28(s, &a, &c); fn_00a79f8c(s->m_34, a, c); } return 1; } } return 0;'):
  O.append(x); O.append(x.replace('return 1;','return true;').replace('return 0;','return false;'))
G('00aa01b4','int id, u32 b, int n, u32 m','ijij',O,'int',w=500)
O=[]
LL='''struct Sg { int z[5]; Ls m_20; }; extern "C" { extern Sg* g_01538b14_p; extern Sg g_01538b14_; }
static inline void rm(Ls* a) { Ls* n = a->n; if (n == a) return; n->p = a->p; a->p->n = n; a->n = a; a->p = a; }
static inline void ad(Ls* a, Ls* h) { a->p = h; a->n = h->n; h->n->p = a; a->p->n = a; }
'''
for q in ('if (s->m_293 & 1) { if (k) { if (s->m_296->m_24) s->m_296->m_24(s); } if (s->m_296->m_4) s->m_296->m_4(s); }',):
 for r2 in ('rm(&s->l); ad(&s->l, &g_01538b14_.m_20);','Ls* a = &s->l; rm(a); ad(a, &g_01538b14_.m_20);'):
  O.append((SN+LL,q+' if (s->m_18 >= 0) fn_00a94c20(s->m_18); if (s->m_34 >= 0) fn_00a7a920(s->m_34); s->m_12 = 0; fn_00a92520(); %s fn_00a91634();'%r2))
G('00aa032c','Sn* s, int k','P2Sni',O,w=700)
