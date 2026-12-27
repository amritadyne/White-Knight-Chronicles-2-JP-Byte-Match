zz=open(__import__('os').environ['S']+'/u2/n1.py').read()
exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
s=zz[zz.index("\nh=U('00a2e6f8','u32')"):zz.index("\nh='struct Nd")].replace('(*m_76)(int,','(*m_76)(u32,').replace('(*m_28)(int,','(*m_28)(u32,').replace('int m_1096; int m_1100','u32 m_1096; u32 m_1100')
exec(s)
O=[]
h0='struct Cx { char z[1028]; int m_1028; char y[60]; int m_1092; };\n'
for pt in ('u32','Cx*'):
 h=h0+'struct Nd { char z[12]; int m_12, m_16; char y[48]; TT* m_68; }; struct Gv { char z[36]; Nd* (*m_36)(int); char y[180]; void (*m_220)(PT, int); char x[24]; u32 m_248; char w[32]; int m_284; }; extern "C" { extern Gv* g_01531660_; }\n'.replace('PT',pt)
 for tt in ('Gv*',):
  for l in ('for (u32 i = 0; i < G->m_248; i++) { Nd* n = G->m_36(i); if (n && (n->m_16 == c->m_1028 || n->m_12 == c->m_1028)) n->m_68[id] = 0; }','for (u32 i = 0; i < G->m_248; i++) { Nd* n = G->m_36(i); if (n) { int k = c->m_1028; if (n->m_16 == k || n->m_12 == k) n->m_68[id] = 0; } }','for (u32 i = 0; i < G->m_248; ++i) { Nd* n = G->m_36(i); if (!n) continue; if (n->m_16 != c->m_1028 && n->m_12 != c->m_1028) continue; n->m_68[id] = 0; }'):
   O.append((h.replace('TT',tt),('if (c->m_1092 != 2) return; Gv* g = G; if (!g || !on || !g->m_284) return; g->m_220(%s, id); '%('(u32)c' if pt=='u32' else 'c')+l).replace('G->','g_01531660_->').replace('= G;','= g_01531660_;')))
go('00a2ffc4','u16 id, int on, Cx* c','tiP2Cx',O,'void',900)
h='struct Sx; struct Ev { Sx* s; u32 a; }; struct E2 { Sx* s; int m_4, m_8, m_12, m_16; }; struct Sx { char z[1072]; int m_1072; char y[116]; void (*m_1192)(E2*); int m_1196; char x[72]; void (*m_1272[4])(Ev*); u32 m_1288[4]; u32 m_1304; };\n'
O=[]
for l in ('e.a = s->m_1288[i]; s->m_1272[i](&e);','int* q = 0; e.a = s->m_1288[i]; s->m_1272[i](&e);'):
 for dc in ('Ev e; E2 v;','E2 v; Ev e;'):
  for ini in ('memset(&v, 0, 20);',):
   for st in ('s->m_1072 = 4; v.m_8 = k; v.m_16 = s->m_1196; v.m_4 = 4; v.s = s;','v.s = s; s->m_1072 = 4; v.m_4 = 4; v.m_8 = k; v.m_12 = 0; v.m_16 = s->m_1196;'):
    for sw in ('case 0: k = 0; break; case 1: k = 1; break; case 2: k = 10; break; case 3: k = 11; break; case 4: k = 12; break; case 5: k = 13; break; case 6: k = 14; break; case 7: k = 15; break; default: return;','case 7: k = 15; break; case 6: k = 14; break; case 5: k = 13; break; case 4: k = 12; break; case 3: k = 11; break; case 2: k = 10; break; case 1: k = 1; break; case 0: k = 0; break; default: return;'):
     O.append(('extern "C" void* memset(void*, int, unsigned int);\n'+h,'%s e.s = s; for (u32 i = 0; i < s->m_1304; i++) { %s } int k; switch (t) { %s } if (s->m_1192) { %s %s s->m_1192(&v); }'%(dc,l,sw,ini,st)))
go('00a30af4','Sx* s, u32 t','P2Sxj',O,'void',900)
h=U('00a2e4f8','int*, Cx*')+U('00a2e57c','int*, Cx*')+'struct Gw { char z[88]; void (*m_88)(int, int*); }; extern "C" { extern Gw* g_01531664_; } struct Cx { char z[1080]; int m_1080; char y[8]; int m_1092; int m_1096; int m_1100; };\n'
O=[(h,'u32 r = 3; if (o && c) { o[2] = 0; o[0] = 0; o[1] = 0; r = stub_00a2e4f8(o, c); if (r) return r; r = stub_00a2e57c(o + 1, c); if (r) return r; if (c->m_1092 == 2) { int t = 0; g_01531664_->m_88(c->m_1100, &t); o[2] = o[1] + t; } else o[2] = o[1] + c->m_1080; } return r;'),(h,'if (!o) return 3; if (!c) return 3; o[2] = 0; o[0] = 0; o[1] = 0; u32 r = stub_00a2e4f8(o, c); if (r == 0) { u32 e = stub_00a2e57c(o + 1, c); if (e) return e; if (c->m_1092 == 2) { int t = 0; g_01531664_->m_88(c->m_1100, &t); o[2] = o[1] + t; } else o[2] = o[1] + c->m_1080; } return r;')]
go('00a3103c','int* o, Cx* c','PiP2Cx',O,'u32',900)
h=U('00a2e6f8','u32')+U('00a3def8','int')+X('void','00a3cf08','void*, u64')+'struct En { u8 m_0; int m_4, m_8; char y[16]; void (*m_28)(int, void*, int); }; struct Gx { char z[1932]; En m_1932[256]; int m_10124; }; extern "C" { extern Gx g_01531688_; void* memset(void*, int, unsigned int); }\n'
O=[]
for l in ('En* e = &g_01531688_.m_1932[i]; ','En& ee = g_01531688_.m_1932[i]; En* e = &ee; '):
 for c in ('if (e->m_0 == 1 || e->m_0 == 2) e->m_0 = 4; else if (e->m_0 != 4) continue;','u8 s = e->m_0; if (s == 1 || s == 2) { e->m_0 = 4; } else if (s != 4) continue;','switch (e->m_0) { case 1: case 2: e->m_0 = 4; case 4: break; default: continue; }'):
  for n in ('int i = 0; i < 255','u32 i = 0; i < 255'):
   O.append((h,'char b[16]; for (%s; i++) { %s %s fn_00a3cf08(b, ((u64)(u32)e->m_4 << 32) | (u32)e->m_8); if (e->m_28) { e->m_28(13, b, 0); e->m_28 = 0; } e->m_0 = 0; } if (g_01531688_.m_10124) { u32 r = stub_00a2e6f8(stub_00a3def8(0)); if (r) return r; g_01531688_.m_10124 = 0; } memset(g_01531688_.m_1932, 0, 8192); return 0;'.replace('stub_00a3def8(0)','stub_00a3def8()')%(n,l,c)))
O=[(a.replace("stub_00a3def8(int)","stub_00a3def8()"),b) for a,b in O]
go('00a32acc','','v',O,'u32',900)
