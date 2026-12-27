exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
E=U('00a2e6f8','u32')+U('00a32a04','')+U('00a329c8','')
L='u32 r = stub_00a2e6f8(stub_00a32a04()); if (r) return r; '
UN='u32 e = stub_00a2e6f8(stub_00a329c8()); if (e) return e; return k;'
h=E+'struct Gv { char z[68]; int (*m_68)(void*, int); }; extern "C" { extern Gv* g_01531660_; }\n'
O=[(h,'if (!a) return 3; '+L+x+UN) for x in ('if (!o) return 3; Gv* g = g_01531660_; u32 k = 0; if (g) { *o = g->m_68(a, b); } else { *o = 0; k = 15; } ','if (!o) return 3; Gv* g = g_01531660_; u32 k; if (g) { k = 0; *o = g->m_68(a, b); } else { k = 15; *o = 0; } ','if (!o) return 3; Gv* g = g_01531660_; u32 k = 0; if (g) { *o = g->m_68(a, b); } else { *o = r; k = 15; } ')]
O+=[(h,b.replace('if (!a) return 3; ','if (!a) return 3; ').replace('if (r) return r; if (!o) return 3;','if (r) return r; if (o == 0) return 3;')) for h,b in O[:1]]
go('00a2af5c','int* o, void* a, int b','PiPvi',O,'u32',900)
O=[]
for l in ('u32','void*'):
 for a9 in ('u32 j','void* j'):
  h=E+'struct Gv { char z[20]; u32 (*m_20)(void*, int, int, int, int, int, int, void*, %s); }; extern "C" { extern Gv* g_01531660_; }\n'%a9.split()[0]
  O.append((h,L+'u32 k = 15; Gv* g = g_01531660_; if (g) k = g->m_20(a, b, c, d, e_, f, g_, h, j); '+UN)); O.append((h,'u32 k = 15; '+L+'Gv* g = g_01531660_; if (g) k = g->m_20(a, b, c, d, e_, f, g_, h, j); '+UN))
  go('00a2b398','void* a, int b, int c, int d, int e_, int f, int g_, void* h, %s'%a9,'PviiiiiiS_%s'%('j' if 'u32' in a9 else 'S_'),O[-2:],'u32',300)
 break
h='struct Kn { char z[12]; int m_12; char y[16]; int m_32; }; struct Cx { Kn* m_0[256]; Kn* m_1024; char z[56]; int m_1084; }; struct Fs { int m_0; int m_4[9]; int m_40; };\n'+X('void','00a2dd4c','int*, int').replace('extern "C" void fn_','extern "C" void fn_')
Z=['o->m_40 = 0; o->m_0 = 256; %s'%' '.join('o->m_4[%d] = 0;'%i for i in range(9)),'o->m_0 = 256; %s o->m_40 = 0;'%' '.join('o->m_4[%d] = 0;'%i for i in range(9))]
O=[];O2=[]
for hx in (h,h.replace(X('void','00a2dd4c','int*, int'),stub('void','stub_00a2dd4c','int*, int'))):
 F='stub_00a2dd4c' if 'stub' in hx else 'fn_00a2dd4c'
 for z in Z:
  for lp in ('for (int i = 0; i < c->m_1084; i++) { Kn* k = c->m_0[i]; %s }',):
   for t in ('if (c->m_1024 != k && k && k->m_32 && (u32)(k->m_12 - 4) <= 1) F(o->m_4, i);','if (c->m_1024 == k) continue; if (!k) continue; if (!k->m_32) continue; if (k->m_12 == 4 || k->m_12 == 5) F(o->m_4, i);'):
    O.append((hx,'if (!c || !o) return 3; %s o->m_40 = c->m_1084; %s return 0;'%(z,lp%t.replace('F(',F+'('))))
   for t in ('if (k && c->m_1024 != k && k->m_32) F(o->m_4, i);',):
    O2.append((hx,'if (!c || !o) return 3; %s o->m_40 = c->m_1084; %s return 0;'%(z,lp%t.replace('F(',F+'('))))
go('00a2e1d8','Cx* c, Fs* o','P2CxP2Fs',O,'u32',900)
go('00a2e30c','Cx* c, Fs* o','P2CxP2Fs',O2,'u32',900)
h=U('00a2e6f8','u32')+'struct Gv { char z[76]; u32 (*m_76)(int, int*, int*, int*, int*); }; struct Gw { char z[28]; u32 (*m_28)(int, int*, int*, int*, int*); }; extern "C" { extern Gv* g_01531654_; extern Gw* g_01531664_; } struct Cx { char z[1092]; int m_1092; int m_1096; int m_1100; };\n'
SR='if (a) *a = p; if (b) *b = q; if (c) *c = s; if (d) *d = t; return 0;'
O=[(h,'int %s; if (!x) return 3; u32 r; if (x->m_1092 == 2) r = stub_00a2e6f8(g_01531664_->m_28(x->m_1100, &p, &q, &s, &t)); else r = stub_00a2e6f8(g_01531654_->m_76(x->m_1096, &p, &q, &s, &t)); if (r) return r; %s'%(v,SR)) for v in ('t, s, q, p','p, q, s, t')]
O+=[(h,'int %s; if (!x) return 3; if (x->m_1092 == 2) { u32 r = stub_00a2e6f8(g_01531664_->m_28(x->m_1100, &p, &q, &s, &t)); if (r) return r; } else { u32 r = stub_00a2e6f8(g_01531654_->m_76(x->m_1096, &p, &q, &s, &t)); if (r) return r; } %s'%(v,SR)) for v in ('t, s, q, p','p, q, s, t')]
go('00a2f470','Cx* x, int* a, int* b, int* c, int* d','P2CxPiS1_S1_S1_',O,'u32',900)
h='struct Nd { char z[12]; int m_12, m_16; char y[48]; int* m_68; }; struct Gv { char z[36]; Nd* (*m_36)(int); char y[180]; void (*m_220)(Cx*, int); char x[24]; u32 m_248; char w[32]; int m_284; }; extern "C" { extern Gv* g_01531660_; }\n'
h='struct Cx { char z[1028]; int m_1028; char y[60]; int m_1092; };\n'+h
O=[(h,'if (c->m_1092 != 2) return; Gv* g = G; if (!g || !on || !g->m_284) return; g->m_220(c, id); for (u32 i = 0; i < G->m_248; i++) { Nd* n = G->m_36(i); if (n && %s) n->m_68[id] = 0; }'.replace('G->','g_01531660_->').replace('= G;','= g_01531660_;')%k) for k in ('n->m_16 == c->m_1028 && n->m_12 == c->m_1028','(n->m_16 == c->m_1028 || n->m_12 == c->m_1028)')]
for t in ('u16','int'): go('00a2ffc4','%s id, int on, Cx* c'%t,'%siP2Cx'%('t' if t=='u16' else 'i'),[(a,b.replace('id','id' if t=='u16' else '(u16)id')) for a,b in O],'void',900)
