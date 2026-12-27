exec(open(__import__('os').environ['S']+'/u2/f2.py').read())
h='struct L { int a, b, c; }; struct Gq { int m_0, m_4, m_8; u32 m_12; int m_16, m_20, m_24; }; struct Vt { int (*m_0)(u32*, int, int); }; extern "C" { extern const Vt g_01354784_; extern Gq g_01534a64_[]; void fn_00a5cf2c(); void fn_00a5ee8c(); void fn_00a5ee40(); }\n'+U('00a41c3c','int, int, void (*)(), int, void (*)()')+U('00a5dd7c','','int')
KK=lambda s:s.replace('V.','g_01354784_.').replace('H.','g_01534a64_[0].')
O=[]
P0='V.m_0(&H.m_12, 3216, n); H.m_0 = 0; H.m_4 = 0; H.m_8 = 0; L* l = (L*)(u32)&H.m_16; l->c = 0; l->a = 0; l->b = 0; H.m_16 = stub_00a5dd7c(); H.m_20 = stub_00a5dd7c(); H.m_24 = stub_00a5dd7c(); '
for t in ('u32 r = A; if (r != 0 && r != 1002) return -1; r = B; if (r != 0 && r != 1002) return -1; r = C; int e = 0; if (r != 0 && r != 1002) e = -1; return e;','int e; u32 r = A; if (r != 0 && r != 1002) goto er; r = B; if (r != 0 && r != 1002) goto er; r = C; e = 0; if (r != 0 && r != 1002) goto er; out: return e; er: e = -1; goto out;','u32 r = A; if (r != 0 && r != 1002) return -1; r = B; if (r != 0 && r != 1002) return -1; r = C; return (r == 0 || r == 1002) ? 0 : -1;','u32 r = A; if (r == 0 || r == 1002) { r = B; if (r == 0 || r == 1002) { r = C; if (r == 0) return 0; if (r == 1002) return 0; } } return -1;','u32 r; if (((r = A) == 0 || r == 1002) && ((r = B) == 0 || r == 1002) && ((r = C) == 0 || r == 1002)) return 0; return -1;'):
 t=t.replace('= A','= stub_00a41c3c(34, 4, fn_00a5cf2c, 1, fn_00a5ee8c)').replace('= B','= stub_00a41c3c(32, 4, 0, 1, fn_00a5ee40)').replace('= C','= stub_00a41c3c(33, 4, 0, 1, fn_00a5ee40)')
 O.append((h,KK(P0+t)))
go('00a5cdd4','int n','i',O,'int',900)
O=[]
h='struct Oe { char z[56]; char m_56[4]; int m_60; u8 m_64; }; struct O2 { char z[68]; int m_68, m_72, m_76, m_80, m_84, m_88; };\n'
b='if (!p || !o) return -21; if (!stub_00a4163c(p, &o->m_60)) return -10; if (!stub_00a4189c(p, o->m_56)) return -10; if (!stub_00a4189c(p, &o->m_64)) return -10; if (o->m_64 == 0) return 0; if (!stub_00a4163c(p, &q->m_68)) return -10; if (!stub_00a4163c(p, &q->m_72)) return -10; if (o->m_64 > 1) { if (!stub_00a4163c(p, &q->m_76)) return -10; } if (o->m_64 == 4) { if (!stub_00a4163c(p, &q->m_84)) return -10; if (!stub_00a4163c(p, &q->m_80)) return -10; if (!stub_00a4163c(p, &q->m_88)) return -10; } return 0;'
for r in ('int','void*'):
 hh_=h+U('00a4163c','void*, int*',r)+U('00a4189c','void*, void*',r)
 w1='O2* q = (O2*)o; '
 O.append((hh_,w1+b)); O.append((hh_,w1+b.replace('return -10','goto er')+' er: return -10;'))
 O.append((hh_,w1+'if (!p || !o) return -21; if (!stub_00a4163c(p, &o->m_60)) { er: return -10; } '+b.replace('return -10','goto er').split('goto er; ',1)[1]))
 O.append((hh_,w1+'if (!p || !o) return -21; if (!stub_00a4163c(p, &o->m_60)) { er: return -10; } '+b.replace('return -10','goto er').split('goto er; ',1)[1].replace('goto er; } return 0;','return -10; } return 0;').replace('if (o->m_64 > 1) { if (!stub_00a4163c(p, &q->m_76)) goto er; }','if (o->m_64 <= 1) goto n; if (!stub_00a4163c(p, &q->m_76)) goto er; n:')))
go('00a5e604','void* p, Oe* o','PvP2Oe',O,'int',900)
h='''struct Ms { int a, b, c, d, e, f, g, h, i; }; struct Rq; struct Ev { int m_0, m_4, m_8, m_12, m_16, m_20; int* m_24; void (*m_28)(); int m_32; int m_36[9]; Rq* m_72; }; struct R9 { int v[9]; };
struct Rq { int y[2]; int m_8; int m_12; int z[3]; R9 m_28; }; struct Sb { char z[52]; int m_52; char y[12]; int m_68; }; struct Vt { int z[3]; int (*m_12)(Sb*, Ev*); }; extern "C" { extern const Vt g_013544c4_; void fn_00a5c6e4(); }
static Ms __attribute__((noinline)) stub_00a5e5c4(int, int, int, int, u32, u32) { Ms r; __asm__ volatile ("" : "=m"(r) : : "memory"); return r; }\n'''
O=[]
C='stub_00a5e5c4(0, 0, a, b, -1, 1 << q->m_12)'
A='e.m_0 = m.a; e.m_4 = m.b; e.m_8 = m.c; e.m_12 = m.d; e.m_16 = m.e; e.m_20 = m.f; e.m_32 = m.i;'
for x in ('int m_36[9];','struct R9 m_36;'):
 h1=h if 'R9' not in x else h.replace('struct R9 { int v[9]; };','').replace('struct Ms','struct R9 { int v[9]; };\nstruct Ms',1).replace('int m_36[9];','R9 m_36;')
 c9=('e.m_36 = q->m_28;',) if 'R9' in x else (' '.join('e.m_36[%d] = q->m_28.v[%d];'%(k,k) for k in range(9)),)
 am='e.m_36.v' if 'R9' in x else 'e.m_36'
 for cc in c9:
  for f in ('Ev e; Ms m = %s; %s'%(C,A),'Ms m; Ev e; m = %s; %s'%(C,A),'Ms m = %s; Ev e; %s'%(C,A),'Ev e; Ms m; m = %s; %s'%(C,A),'struct { Ev e; Ms m; } u; Ev& e = u.e; Ms& m = u.m; m = %s; %s'%(C,A),'struct { Ev e; Ms m __attribute__((aligned(16))); } u; Ev& e = u.e; Ms& m = u.m; m = %s; %s'%(C,A)):
   O.append((h1,'int r = -26; if (q->m_8 == 0) { %s %s e.m_72 = q; e.m_24 = %s; e.m_28 = fn_00a5c6e4; r = g_013544c4_.m_12(s, &e); ((int*)q)[13] = s->m_68; q->m_8 = s->m_68; } return r;'%(f,cc,am)))
go('00a5c228','Rq* q, Sb* s, int a, int b','P2RqP2Sbii',O,'int',900)
