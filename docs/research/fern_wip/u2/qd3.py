import itertools
exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h='struct N6; struct N4; struct Hd; struct Bd { char z[16]; u32 m_16, m_20, m_24, m_28; u32 m_32; N4* m_36; u32 m_40, m_44, m_48; union { Hd* m_52; N4* n_52; }; N6* m_56; }; struct It { u32 a, b, c; }; struct N6 { u32 a, b, c, d, e; N6* n; }; struct N4 { u32 a, b, c; N4* n; }; struct Hd { u32 z; int n; N6* h; }; extern "C" { u32 fn_00b63da8(const char*); }\n'
A1='template<class T> static inline T* at(Bd* p) { T* r = 0; u32 e = p->m_48 + sizeof(T); if (p->m_44 > e) { r = (T*)(p->m_48 + p->m_40); p->m_48 = e; } return r; }\n'
A2='template<class T> static inline T* at(Bd* p) { u32 e = p->m_48 + sizeof(T); T* r = 0; if (e < p->m_44) { r = (T*)(p->m_40 + p->m_48); p->m_48 = e; } return r; }\n'
for a,c in (('00b5ce1c','m_20'),('00b5ceb0','m_16')):
 O=[]
 for x in (A1,A2):
  for pr in itertools.permutations(('i->a = q;','i->b = k;','i->c = v;')):
   O.append((h+x,'It* i = at<It>(p); u32 q = fn_00b63da8(n); %s p->%s++;'%(' '.join(pr),c)))
   O.append((h+x,'It* i = at<It>(p); %s p->%s++;'%(' '.join(pr).replace('q;','fn_00b63da8(n);'),c)))
 A(a,'Bd* p, const char* n, u32 k, u32 v','P2BdPKcjj',O,'void',500)
O=[];P=[]
for x in (A1,A2):
 for z in ('i->a = 0; i->b = 0; i->c = 0; i->d = 0; i->e = 0; i->n = 0;','i->n = 0; i->a = 0; i->b = 0; i->c = 0; i->d = 0; i->e = 0;'):
  for c in ('Hd* h = p->m_52; if (h->h) p->m_56->n = i; else h->h = i; p->m_56 = i; h->n++;','if (p->m_52->h == 0) p->m_52->h = i; else p->m_56->n = i; p->m_56 = i; p->m_52->n++;','if (p->m_52->h) p->m_56->n = i; else p->m_52->h = i; p->m_56 = i; p->m_52->n++;'):
   for nm in ('i->a = fn_00b63da8(n);','u32 q = fn_00b63da8(n); i->a = q;'):
    O.append((h+x,'N6* i = at<N6>(p); %s %s %s'%(z,nm,c)))
 for z in ('i->a = 0; i->b = 0; i->c = 0; i->n = 0;','i->n = 0; i->a = 0; i->b = 0; i->c = 0;'):
  for c in ('if (p->m_36) p->n_52->n = i; else p->m_36 = i; p->n_52 = i; p->m_32++;','if (p->m_36 == 0) p->m_36 = i; else p->n_52->n = i; p->n_52 = i; p->m_32++;'):
   for nm in ('i->a = fn_00b63da8(n);','u32 q = fn_00b63da8(n); i->a = q;'):
    P.append((h+x,'N4* i = at<N4>(p); %s %s %s'%(z,nm,c)))
A('00b5d024','Bd* p, const char* n','P2BdPKc',O,'void',700)
A('00b5d114','Bd* p, const char* n','P2BdPKc',P,'void',700)
O=[];P=[]
h='struct Hh { char z[20]; u16 m_20, m_22; int y[2]; }; struct En { u16 t, v; }; struct Rs { char z[16]; u32 m_16; char y[36]; u32 m_56; };\n'
for hd in ('char* a = (char*)p + p->m_16; Hh* h = (Hh*)(a + p->m_56); En* e = (En*)((char*)(h + 1) + h->m_22 * 16);','u32 a = (u32)p + p->m_16; a += p->m_56; Hh* h = (Hh*)a; En* e = (En*)(a + 32 + h->m_22 * 16);','char* a = (char*)p + p->m_16; Hh* h = (Hh*)(a + p->m_56); char* w = (char*)(h + 1); w += h->m_22 * 16; En* e = (En*)w;','u32 a = p->m_16 + (u32)p; Hh* h = (Hh*)(a + p->m_56); struct Q4 { int q[4]; }; Q4* w = (Q4*)(h + 1); En* e = (En*)(w + h->m_22);'):
 for lp in ('for (u32 i = 0; i < h->m_20; i++, e++)','for (int i = 0; i < h->m_20; i++, e++)'):
   for b in ('u16 t = e->t; if (t >= 13 && t <= 23) r |= 1 << (t - 13);','u16 t = e->t - 13; if (t <= 10) r |= 1 << t;','switch (e->t) { case 13: case 14: case 15: case 16: case 17: case 18: case 19: case 20: case 21: case 22: case 23: r |= 1 << (e->t - 13); }'):
    O.append((h,'u32 r = 0; %s %s { %s } return r;'%(hd,lp,b)))
   for b in ('switch (e->t) { case 5: r |= 1; break; case 7: r |= 2; break; case 9: r |= 4; break; case 11: r |= 8; break; }','u16 t = e->t; if (t == 7) r |= 2; else if (t == 5) r |= 1; else if (t == 9) r |= 4; else if (t == 11) r |= 8;'):
    P.append((h,'u32 r = 0; %s %s { %s } return r;'%(hd,lp,b)))
A('00b5c6a8','Rs* p','P2Rs',O,'u32',500)
A('00b5c5f8','Rs* p','P2Rs',P,'u32',500)
