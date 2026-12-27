exec(open(__import__('os').environ['S']+'/u2/f2.py').read())
# 5cdd4
O=[]
h='struct Gq { int m_0, m_4, m_8; u32 m_12; int m_16, m_20, m_24; }; struct Vt { int (*m_0)(u32*, int, u64); }; extern "C" { extern const Vt g_01354784_; extern Gq g_01534a64_; void fn_00a5cf2c(); void fn_00a5ee8c(); void fn_00a5ee40(); }\n'+U('00a41c3c','int, int, void (*)(), int, void (*)()')+U('00a5dd7c','')
for pt in ('int','u32'):
 for zz in ('H.m_0 = 0; H.m_4 = 0; H.m_8 = 0; L* l = (L*)&H.m_16; l->a = 0; l->b = 0; l->c = 0;','H.m_0 = 0; H.m_4 = 0; H.m_8 = 0; L* l = (L*)&H.m_16; l->c = 0; l->a = 0; l->b = 0;','H.m_0 = 0; H.m_4 = 0; H.m_8 = 0; L* l = (L*)&H.m_16; l->c = l->b = l->a = 0;'):
  for t in ('u32 r = stub_00a41c3c(34, 4, fn_00a5cf2c, 1, fn_00a5ee8c); if (r && r != 1002) return -1; r = stub_00a41c3c(32, 4, 0, 1, fn_00a5ee40); if (r && r != 1002) return -1; r = stub_00a41c3c(33, 4, 0, 1, fn_00a5ee40); if (r && r != 1002) return -1; return 0;',):
   O.append(('struct L { int a, b, c; };\n'+h.replace('u64','u32' if pt=='u32' else 'int'),K('V.m_0(&H.m_12, 3216, n); %s H.m_16 = stub_00a5dd7c(); H.m_20 = stub_00a5dd7c(); H.m_24 = stub_00a5dd7c(); %s'%(zz,t))))
go('00a5cdd4','int n','i',O,'int',900)
# 5d3e8
OB='struct Ob { char z[104]; Pq m_104; }; struct Sl { int m_0, m_4; void* m_8; int m_12; void* m_16; }; struct Ow { char z[36]; int m_36; }; struct V2t { int z[10]; int (*m_40)(void*); }; extern "C" { extern const V2t g_01354468_; }\n'
O=[]
for rt in ('char*','u32'):
 for bod in ('Sl* s = (Sl*)(V.m_16(H.m_12, mk(b->m_104)) + 3168); s->m_0 = a; s->m_4 = w->m_36; s->m_8 = p; s->m_16 = u; s->m_12 = g_01354468_.m_40(p); *o = s; return 0;',):
  for ck in ('if (z) return -21; if (!a) return -21; if (!p) return -21; if (!o) return -21; if (!w) return -21;','if (z || !a || !p || !o || !w) return -21;'):
   for at in (0,1):
    O.append((W(OB).replace('Ob* (*m_16)',rt+' (*m_16)')+MK+U('00a59cc8','Ow*','Ob*'),K('%s Ob* b = stub_00a59cc8(w); if (!b) return -11; %s'%(ck,bod))))
go('00a5d3e8','Sl** o, int z, void* p, void* u, int a, Ow* w','PP2SliPvS2_iP2Ow',O,'int',900)
# 5e604
O=[]
h='struct Oe { char z[56]; char m_56[4]; int m_60; u8 m_64; int m_68, m_72, m_76, m_80, m_84, m_88; };\n'
for r in ('int','void*'):
 hh_=h+U('00a4163c','void*, int*',r)+U('00a4189c','void*, void*',r)
 O.append((hh_,'if (!p || !o) return -21; if (!stub_00a4163c(p, &o->m_60)) return -10; if (!stub_00a4189c(p, o->m_56)) return -10; if (!stub_00a4189c(p, &o->m_64)) return -10; if (o->m_64 == 0) return 0; if (!stub_00a4163c(p, &o->m_68)) return -10; if (!stub_00a4163c(p, &o->m_72)) return -10; if (o->m_64 > 1) { if (!stub_00a4163c(p, &o->m_76)) return -10; } if (o->m_64 == 4) { if (!stub_00a4163c(p, &o->m_84)) return -10; if (!stub_00a4163c(p, &o->m_80)) return -10; if (!stub_00a4163c(p, &o->m_88)) return -10; } return 0;'))
go('00a5e604','void* p, Oe* o','PvP2Oe',O,'int',900)
