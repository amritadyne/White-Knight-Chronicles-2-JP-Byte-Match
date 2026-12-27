exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h='struct N6; struct N4; struct Hd; struct Bd { char z[16]; u32 m_16, m_20, m_24, m_28; u32 m_32; N4* m_36; u32 m_40, m_44, m_48; u32 m_52; N6* m_56; }; struct N6 { u32 a, b, c, d, e; N6* n; }; struct Hd { u32 z; int n; N6* h; }; extern "C" { u32 fn_00b63da8(const char*); }\n'
A1='template<class T> static inline T* at(Bd* p) { T* r = 0; u32 e = p->m_48 + sizeof(T); if (p->m_44 > e) { r = (T*)(p->m_48 + p->m_40); p->m_48 = e; } return r; }\nstatic inline Hd* hd(Bd* p) { return (Hd*)p->m_52; }\n'
O=[]
for m56 in ('N6* m_56','u32 m_56'):
 H=h.replace('N6* m_56',m56)+A1
 cs=(lambda x:x) if 'N6' in m56 else (lambda x:x.replace('p->m_56->n','((N6*)p->m_56)->n').replace('p->m_56 = i','p->m_56 = (u32)i'))
 for c in ('if (hd(p)->h == 0) hd(p)->h = i; else p->m_56->n = i; p->m_56 = i; hd(p)->n++;','Hd* h = hd(p); if (h->h == 0) h->h = i; else p->m_56->n = i; p->m_56 = i; h->n++;','if (hd(p)->h) p->m_56->n = i; else hd(p)->h = i; p->m_56 = i; hd(p)->n++;','if (hd(p)->h == 0) { hd(p)->h = i; p->m_56 = i; } else { p->m_56->n = i; p->m_56 = i; } hd(p)->n++;','u32 g = p->m_52; if (((Hd*)g)->h == 0) ((Hd*)g)->h = i; else p->m_56->n = i; p->m_56 = i; ((Hd*)g)->n++;'):
  O.append((H,'N6* i = at<N6>(p); i->a = 0; i->b = 0; i->c = 0; i->d = 0; i->e = 0; i->n = 0; i->a = fn_00b63da8(n); %s'%cs(c)))
A('00b5d024','Bd* p, const char* n','P2BdPKc',O,'void',700)
O=[];P=[]
h='struct Hh { char z[20]; u16 m_20, m_22; int y[2]; }; struct En { u16 t, v; }; struct Rs { char z[16]; u32 m_16; char y[36]; u32 m_56; };\n'
hd='char* a = (char*)p + p->m_16; Hh* h = (Hh*)(a + p->m_56); char* w = (char*)(h + 1); w += h->m_22 * 16; En* e = (En*)w;'
for lp in ('for (u32 i = 0; i < h->m_20; i++, e++)','for (int i = 0; i < h->m_20; i++, e++)','for (u32 i = h->m_20; i; i--, e++)'):
   for b in ('u16 t = e->t; u16 k = t - 13; if (k <= 10) r |= 1 << (t - 13);','switch (e->t) { case 13: case 14: case 15: case 16: case 17: case 18: case 19: case 20: case 21: case 22: case 23: r |= 1 << (e->t - 13); break; }','u16 t = e->t; if ((u16)(t - 13) <= 10) r |= 1 << (t - 13);','u32 t = e->t; if ((u16)(t - 13) < 11) r |= 1 << (t - 13);','int t = e->t; if ((u16)(t - 13) < 11) r |= 1 << (t - 13);','if ((u16)(e->t - 13) < 11) r |= 1 << (e->t - 13);','switch (e->t) { case 13 ... 23: r |= 1 << (e->t - 13); }','switch (e->t) { case 13: r |= 1; break; case 14: r |= 2; break; case 15: r |= 4; break; case 16: r |= 8; break; case 17: r |= 16; break; case 18: r |= 32; break; case 19: r |= 64; break; case 20: r |= 128; break; case 21: r |= 256; break; case 22: r |= 512; break; case 23: r |= 1024; break; }'):
    O.append((h,'u32 r = 0; %s %s { %s } return r;'%(hd,lp,b)))
   for b in ('switch (e->t) { case 7: r |= 2; break; case 5: r |= 1; break; case 9: r |= 4; break; case 11: r |= 8; break; }','if (e->t == 7) { r |= 2; continue; } switch (e->t) { case 5: r |= 1; break; case 9: r |= 4; break; case 11: r |= 8; break; }','switch (e->t) { case 5: r |= 1; continue; case 7: r |= 2; continue; case 9: r |= 4; continue; case 11: r |= 8; continue; }','switch (e->t) { case 5: r |= 1; break; case 7: r |= 2; break; case 9: r |= 4; break; case 11: r |= 8; break; default: break; }'):
    P.append((h,'u32 r = 0; %s %s { %s } return r;'%(hd,lp,b)))
A('00b5c6a8','Rs* p','P2Rs',O,'u32',500)
A('00b5c5f8','Rs* p','P2Rs',P,'u32',900)
