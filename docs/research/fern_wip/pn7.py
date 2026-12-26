import pn1
from pn1 import *
F.clear(); a5='00ac9e08'
i=pn1.h.index('extern "C" { void fn_00adfe40'); H7=pn1.h[:i].replace('u32 e212;','int e212;').replace('u32 e68;','int e68;')
o7=dict(
 R=['N* p = (N*)h; while (p->nx != w && p->nx != 0) p = p->nx; if (p->nx) { p->nx = w->nx; w->nx = 0; }','N** p = h; while (*p != w && *p != 0) p = &(*p)->nx; if (*p) { *p = w->nx; w->nx = 0; }','N** p = h; while (*p != w && *p != 0) p = &(*p)->nx; if (*p == 0) return; *p = w->nx; w->nx = 0;','N** p = h; for (; *p != w; p = &(*p)->nx) if (*p == 0) return; if (w == 0) return; *p = w->nx; w->nx = 0;','N** p = h; while (*p != w && *p != 0) p = &(*p)->nx; N* x = *p; if (x) { *p = x->nx; x->nx = 0; }','N** p = h; N* x; while ((x = *p) != w && x != 0) p = &x->nx; if (x) { *p = x->nx; x->nx = 0; }','N** p = h; N* x; while ((x = *p) != w && x != 0) p = &x->nx; if (x) { *p = w->nx; w->nx = 0; }'],
 A=['if (likely(w != 0)) { w->nx = *h; *h = w; }','if (unlikely(w == 0)) return; w->nx = *h; *h = w;'],
 Y=['if (likely(w != 0)) rm(&q->hd, w);','rm(&q->hd, w);'],
 G=['int e = er(q); if (e) w->er = e;','if (er(q)) w->er = er(q);','if (int e = er(q)) w->er = e;'],
 E=['if (q->e212) return q->e212; return q->e68;','int r = q->e212; if (r == 0) r = q->e68; return r;','return q->e212 ? q->e212 : q->e68;'],
 O=['if (on) { if (ld(&q->st) != 0) { w->n++; @G } else ad(&q->hd, w); } else { @Y }','if (on) { if (ld(&q->st) == 0) ad(&q->hd, w); else { w->n++; @G } } else { @Y }','if (!on) { @Y } else if (ld(&q->st) != 0) { w->n++; @G } else ad(&q->hd, w);'],
 L=['for (u32 i = 0; i != n; i++) { Q* q = qs[i]; if (likely(q != 0)) { @O } }','for (u32 i = 0; i < n; i++) { Q* q = qs[i]; if (likely(q != 0)) { @O } }','for (int i = 0; i != n; i++) { Q* q = qs[i]; if (likely(q != 0)) { @O } }','for (u32 i = 0; i < n; i++) { Q* q = qs[i]; if (unlikely(q == 0)) continue; @O }','for (u32 i = 0; i < n; i++) { Q* q = *qs++; if (likely(q != 0)) { @O } }','for (u32 i = 0; i < n; ++i, ++qs) { Q* q = *qs; if (likely(q != 0)) { @O } }'],
 T=['bool','u8'],N=['int','u32'])
B7=H7+'static inline void rm(N** h, N* w) { @R }\nstatic inline void ad(N** h, N* w) { @A }\nstatic inline int er(Q* q) { @E }\nvoid f(Q** qs, @N n, N* w, @T on) { @L }'
B7=B7.replace('N* volatile hd;','N* hd;')
def g8(c):
    s=B7
    for k in 'LOYGERATN': s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': desc(a5,o7,g8,90)
