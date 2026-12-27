exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h='struct Bd { char z[16]; u32 m_16, m_20, m_24, m_28, m_32, m_36, m_40, m_44, m_48, m_52, m_56; }; struct It { u32 a, b, c; }; extern "C" { u32 fn_00b63da8(const char*); }\nstatic inline u32 al(Bd* p, u32 n) { u32 r = 0; u32 e = p->m_48 + n; if (p->m_44 > e) { r = p->m_48 + p->m_40; p->m_48 = e; } return r; }\nstatic inline void* a2(Bd* p, u32 n) { void* r = 0; u32 e = p->m_48 + n; if (e < p->m_44) { r = (void*)(p->m_48 + p->m_40); p->m_48 = e; } return r; }\nstatic inline void* a3(Bd* p, u32 n) { void* r = 0; u32 e = p->m_48 + n; if (e < p->m_44) { r = (char*)p->m_40 + p->m_48; p->m_48 = e; } return r; }\n'
for a,c in (('00b5ce1c','m_20'),('00b5ceb0','m_16')):
 O=[]
 for x in ('al','a2','a3'):
  for b in ('i->a = fn_00b63da8(n); i->b = k; i->c = v; p->CC++;','i->a = fn_00b63da8(n); i->b = k; i->c = v; p->CC = p->CC + 1;','i->b = k; i->c = v; i->a = fn_00b63da8(n); p->CC++;','u32 q = fn_00b63da8(n); i->a = q; i->c = v; i->b = k; p->CC++;'):
   O.append((h,'It* i = (It*)%s(p, 12); %s'%(x,b.replace('CC',c))))
 A(a,'Bd* p, const char* n, u32 k, u32 v','P2BdPKcjj',O,'void',500)
O=[];P=[]
h2=h.replace('struct It {','struct N6 { u32 a, b, c, d, e; N6* n; }; struct N4 { u32 a, b, c; N4* n; }; struct Hd { u32 z; int n; N6* h; }; struct It {').replace('u32 m_52, m_56','').replace('m_36, m_40, m_44, m_48, m_52, m_56; }','m_36, m_40, m_44, m_48; u32 m_52, m_56; }')
for x in ('al','a2','a3'):
 for z in ('i->a = 0; i->b = 0; i->c = 0; i->d = 0; i->e = 0; i->n = 0;','i->n = 0; i->a = 0; i->b = 0; i->c = 0; i->d = 0; i->e = 0;','__builtin_memset(i, 0, 24);'):
  for c in ('Hd* h = (Hd*)p->m_52; if (h->h) ((N6*)p->m_56)->n = i; else h->h = i; p->m_56 = (u32)i; h->n++;','if (((Hd*)p->m_52)->h == 0) ((Hd*)p->m_52)->h = i; else ((N6*)p->m_56)->n = i; p->m_56 = (u32)i; ((Hd*)p->m_52)->n++;','Hd* h = (Hd*)p->m_52; if (h->h == 0) { h->h = i; p->m_56 = (u32)i; } else { ((N6*)p->m_56)->n = i; p->m_56 = (u32)i; } h->n++;'):
   O.append((h2,'N6* i = (N6*)%s(p, 24); %s i->a = fn_00b63da8(n); %s'%(x,z,c)))
 for z in ('i->a = 0; i->b = 0; i->c = 0; i->n = 0;','i->n = 0; i->a = 0; i->b = 0; i->c = 0;','__builtin_memset(i, 0, 16);'):
  for c in ('if (p->m_36) ((N4*)p->m_52)->n = i; else p->m_36 = (u32)i; p->m_52 = (u32)i; p->m_32++;','if (p->m_36 == 0) p->m_36 = (u32)i; else ((N4*)p->m_52)->n = i; p->m_52 = (u32)i; p->m_32++;'):
   P.append((h2,'N4* i = (N4*)%s(p, 16); %s i->a = fn_00b63da8(n); %s'%(x,z,c)))
A('00b5d024','Bd* p, const char* n','P2BdPKc',O,'void',500)
A('00b5d114','Bd* p, const char* n','P2BdPKc',P,'void',500)
O=[];P=[]
h='struct Hh { char z[20]; u16 m_20, m_22; int y[2]; struct { int q[4]; } m_32[1]; }; struct En { u16 t, v; }; struct Rs { char z[16]; u32 m_16; char y[36]; u32 m_56; };\n'
for hd in ('Hh* h = (Hh*)((u32)p + p->m_16 + p->m_56); En* e = (En*)&h->m_32[h->m_22];','Hh* h = (Hh*)((u32)p + p->m_16 + p->m_56); En* e = (En*)((char*)(h + 1) - 16 + h->m_22 * 16);'):
 for lp in ('for (u32 i = 0; i < h->m_20; i++)','for (int i = 0; i < h->m_20; i++)','for (u32 i = 0; i != h->m_20; i++)'):
  for ii in (0,1):
   lq=lp if ii else lp.replace('i++','i++, e++'); ee='e[i]' if ii else '(*e)'
   for b in ('u16 t = %s.t; if (t >= 13 && t <= 23) r |= 1 << (t - 13);','u16 t = %s.t - 13; if (t <= 10) r |= 1 << t;','switch (%s.t) { case 13: case 14: case 15: case 16: case 17: case 18: case 19: case 20: case 21: case 22: case 23: r |= 1 << (%s.t - 13); }'):
    O.append((h,'u32 r = 0; %s %s { %s } return r;'%(hd,lq,b.replace('%s',ee))))
   for b in ('switch (%s.t) { case 5: r |= 1; break; case 7: r |= 2; break; case 9: r |= 4; break; case 11: r |= 8; break; }',):
    P.append((h,'u32 r = 0; %s %s { %s } return r;'%(hd,lq,b.replace('%s',ee))))
A('00b5c6a8','Rs* p','P2Rs',O,'u32',500)
A('00b5c5f8','Rs* p','P2Rs',P,'u32',500)
