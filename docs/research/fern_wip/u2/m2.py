zz=open(__import__('os').environ['S']+'/u2/l9.py').read()
for a,b in (("for al in (0,1)","for al in (0,1,2)"),("Ev e; %s e.m_0","%s e.m_0"),("'Ms m = stub_00a5e5c4(0, 0, a, b, -1, 1 << q->m_12);' if al==0 else 'Ms m; m =","'Ms m; Ev e; m = stub_00a5e5c4(0, 0, a, b, -1, 1 << q->m_12);' if al==0 else 'Ms m = stub_00a5e5c4(0, 0, a, b, -1, 1 << q->m_12); Ev e;' if al==1 else 'Ev e; Ms m; m ="),("for c9 in ('*(R9","for c9 in ('*(R9*)e.m_36 = *(const R9*)&q->m_28;','*(R9")): assert a in zz; zz=zz.replace(a,b)
pass
O=[]
exec(open(__import__("os").environ["S"]+"/u2/m1.py").read().split("\nfor pt")[0])
O=[]
h2=h.replace('extern Gq g_01534a64_;','extern Gq g_01534a64_[];')
KK=lambda s:s.replace('V.','g_01354784_.').replace('H.','g_01534a64_[0].')
for hh_,k in ((h2,KK),(h.replace(' extern Gq g_01534a64_;','').replace('void fn_00a5cf2c','void fn_00a5cf2c')+'Gq g_01534a64_;\n',K)):
 for zz1 in ('H.m_0 = 0; H.m_4 = 0; H.m_8 = 0; L* l = (L*)&H.m_16; l->a = 0; l->b = 0; l->c = 0;','H.m_0 = 0; H.m_4 = 0; H.m_8 = 0; L* l = (L*)(u32)&H.m_16; l->c = 0; l->a = 0; l->b = 0;'):
  for t in ('u32 r = A; if (!(r == 0 || r == 1002)) return -1; r = B; if (!(r == 0 || r == 1002)) return -1; r = C; if (!(r == 0 || r == 1002)) return -1; return 0;','u32 r = A; if (r == 0 || r == 1002) { r = B; if (r == 0 || r == 1002) { r = C; if (r == 0 || r == 1002) return 0; } } return -1;','int e; u32 r = A; if (r == 0 || r == 1002) { r = B; if (r == 0 || r == 1002) { r = C; e = 0; if (r == 0 || r == 1002) goto out; } } e = -1; out: return e;'):
   t=t.replace('= A','= stub_00a41c3c(34, 4, fn_00a5cf2c, 1, fn_00a5ee8c)').replace('= B','= stub_00a41c3c(32, 4, 0, 1, fn_00a5ee40)').replace('= C','= stub_00a41c3c(33, 4, 0, 1, fn_00a5ee40)')
   O.append(('struct L { int a, b, c; };\n'+hh_.replace('u64','int'),k('V.m_0(&H.m_12, 3216, n); %s H.m_16 = stub_00a5dd7c(); H.m_20 = stub_00a5dd7c(); H.m_24 = stub_00a5dd7c(); %s'%(zz1,t))))
go('00a5cdd4','int n','i',O,'int',900)
OB='struct Ob { char z[104]; Pq m_104; }; struct Sl { int m_0, m_4; void* m_8; int m_12; void* m_16; }; struct Ow { char z[36]; int m_36; }; struct V2t { int z[10]; int (*m_40)(void*); }; extern "C" { extern const V2t g_01354468_; }\n'
O=[]
for bod in ('u32 h = V.m_16(H.m_12, mk(b->m_104)) + 3168; Sl* s = (Sl*)h; s->m_0 = a; s->m_4 = w->m_36; s->m_8 = p; s->m_16 = u; s->m_12 = g_01354468_.m_40(p); *o = h; return 0;','u32 h = V.m_16(H.m_12, mk(b->m_104)) + 3168; int k = w->m_36; Sl* s = (Sl*)h; s->m_0 = a; s->m_4 = k; s->m_8 = p; s->m_16 = u; s->m_12 = g_01354468_.m_40(p); *o = h; return 0;'):
 for ps in ('int','void*'):
  O.append((W(OB).replace('Ob* (*m_16)','u32 (*m_16)').replace('int (*m_40)(void*)','int (*m_40)(%s)'%ps).replace('void* m_8;',ps+' m_8;')+MK+U('00a59cc8','Ow*','Ob*'),K('if (z || !a || !p || !o || !w) return -21; Ob* b = stub_00a59cc8(w); if (!b) return -11; %s'%bod)))
go('00a5d3e8','u32* o, int z, int p, void* u, int a, Ow* w','PjiiPviP2Ow',O[:3:2],'int',900)
go('00a5d3e8','u32* o, int z, void* p, void* u, int a, Ow* w','PjiPvS0_iP2Ow',O[1::2],'int',900)
O=[]
h='struct Oe { char z[56]; char m_56[4]; int m_60; u8 m_64; int m_68, m_72, m_76, m_80, m_84, m_88; };\n'
for r in ('int','void*'):
 hh_=h+U('00a4163c','void*, int*',r)+U('00a4189c','void*, void*',r)
 b='if (!p || !o) return -21; if (!stub_00a4163c(p, &o->m_60)) return -10; if (!stub_00a4189c(p, o->m_56)) return -10; if (!stub_00a4189c(p, &o->m_64)) return -10; if (o->m_64 == 0) return 0; if (!stub_00a4163c(p, &q->m_68)) return -10; if (!stub_00a4163c(p, &q->m_72)) return -10; if (o->m_64 > 1) { if (!stub_00a4163c(p, &q->m_76)) return -10; } if (o->m_64 == 4) { if (!stub_00a4163c(p, &q->m_84)) return -10; if (!stub_00a4163c(p, &q->m_80)) return -10; if (!stub_00a4163c(p, &q->m_88)) return -10; } return 0;'
 O.append((hh_,'Oe* q = o; '+b))
 g=b.replace('return -10','goto er').replace('return 0','goto ok')
 O.append((hh_,'Oe* q = o; if (!p || !o) return -21; if (!stub_00a4163c(p, &o->m_60)) { er: return -10; } '+g.split('goto er; ',1)[1].replace('goto ok','return 0')))
go('00a5e604','void* p, Oe* o','PvP2Oe',O,'int',900)
