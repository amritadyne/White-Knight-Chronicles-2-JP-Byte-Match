exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
UK='union K8 { u64 v; u32 w[2]; }; struct Pr { u32 a, b; }; static inline u64 mk(const Pr& p) { return ((u64)p.a << 32) | p.b; }\n'
O=[]
for gd in GD('Gs','g_01531688_'):
 for pt in ('K8','u64'):
  for l in ('for (int i = 0; i < 256; i++) { E32* e = &g.m_1932[i]; IF }','for (E32* e = g.m_1932; e != g.m_1932 + 256; e++) { IF }','E32* e = g.m_1932; for (int i = 0; i < 256; i++, e++) { IF }','for (u32 i = 0; i < 256; i++) { E32& e_ = g.m_1932[i]; E32* e = &e_; IF }'):
   for c in ('if (fn_00a3ce74(mk(e->m_4), K) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }','if (fn_00a3ce74(mk(e->m_4), K) && e->m_0 == 2 && (u16)id == (u16)e->m_12) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }'):
     O.append((UK+'struct E32 { u8 m_0; Pr m_4; u32 m_12; Pr m_16, m_24; }; struct Gs { char z[1932]; E32 m_1932[256]; }; '+gd+'extern "C" { int fn_00a3ce2c(%s); int fn_00a3ce74(u64, %s); void fn_00a43fc8(Pr*, Pr*); }\n'%(pt,pt),('if (fn_00a3ce2c(K)) return; '+l.replace('IF',c)).replace('K)','k.v)' if pt=='u64' else 'k)').replace('g.','g_01531688_.')))
go('00a331e0','K8 k, u32 id','2K8j',O,'void')
O=[]
for o2 in ('K8','u64','Kz'):
  for t in ('void*','u32'):
   for i,q in enumerate(('extern "C" { extern Gq g_01534a64_; }\n','Gq g_01534a64_ = {{1}};\n')):
    d=stub('void','stub_00a5c778','void*')
    r2='u64' if o2=='u64' else o2
    for cs in ('','const '):
     r_='K8' if o2=='u64' else o2
     b='void* t = g_01354784_.m_16(g_01534a64_.m_12, mk(v->m_104)); if (t) { stub_00a5c778(t); %s o = g_01354784_.m_20(g_01534a64_.m_12, t); g_01354784_.m_12(g_01534a64_.m_12, o%s); } v->m_104.a = 0; v->m_104.b = 0;'%(r_,'.v' if o2=='u64' else '')
     O.append((UK+'struct Kz { u64 v; }; struct Vt { int z[3]; void (*m_12)(%s, %s); void* (*m_16)(%s, u64); %s (*m_20)(%s, void*); }; extern "C" { extern %sVt g_01354784_; }\nstruct Gq { int z[3]; %s m_12; }; struct Vv { int z[26]; Pr m_104; }; '%(t,o2,t,r_,t,cs,t)+q+d,b))
go('00a5c9c4','Vv* v','P2Vv',O,'void')
O=[]
for st in ('static inline u32 q(const Vv* v) { return v->m_72 >> 28; }\n',''):
 for h in ('u32 st = v->m_72 >> 28; ','u32 st = q(v); '):
  if 'q(v)' in h and not st: continue
  for w in ('switch (k) { case 3: case 6: go(v, k, a, b, c, d, g); break; case 4: case 5: if (st > 1) go(v, k, a, b, c, d, g); }','if (k > 5) { if (k == 6) go(v, k, a, b, c, d, g); } else if (k >= 4) { if (st > 1) go(v, k, a, b, c, d, g); } else if (k == 3) go(v, k, a, b, c, d, g);','switch (k) { case 4: case 5: if (st <= 1) return; case 3: case 6: go(v, k, a, b, c, d, g); }'):
   for vd in ('struct Vv { int z[6]; void (*m_24)(Ev*, int, void*); char m_28[24]; int m_52, m_56, m_60; int y[2]; u32 m_72; };','struct Vv { int z[6]; void (*m_24)(Ev*, int, void*); char m_28[24]; int m_52, m_56, m_60; int y[2]; u32 m_72 : 4; u32 m_x : 28; };'):
    O.append(('struct Ev { int m_0; u16 m_4; int m_8, m_12; };\n'+vd+'\n'+st+'static inline void go(Vv* v, u32 k, int a, int b, int c, int d, int g) { Ev e; e.m_0 = k; e.m_4 = d; e.m_8 = c; e.m_12 = g; v->m_52 = b; v->m_56 = a; v->m_60 = d == 0; v->m_24(&e, 0, v->m_28); }\n',(h+w).replace('>> 28','') if ': 4' in vd and 'q(v)' not in h else h+w))
go('00a5bba0','Vv* v, u32 k, int a, int b, int c, int d, int g','P2Vvjiiiii',O,'void')
O=[]
for u8 in ('int','u32','void*'):
 for ft in ('u32','int'):
  for gd in GD('Ft*','g_01534420_','{(Ft*)1}')+['extern "C" { extern Ft* g_01534420_[]; }\n']:
   for tl in ('u32 r = 0; if (x->m_8 == 3) { r = stub_00a4f8d4(x); if (r == 0) x->m_8 = 4; } return r;','if (x->m_8 != 3) return 0; u32 r = stub_00a4f8d4(x); if (r) return r; x->m_8 = 4; return r;'):
    O.append(('struct X8 { int z[2]; %s m_8; }; struct Xx { u32 m_0; X8* m_4; int m_8; }; struct Ft { int z[11]; void (*m_44)(u32, u16, %s, const u8*); }; '%(u8,u8)+gd+'extern "C" void fn_00a401d8(const u8*, u16*);\n'+stub('u32','stub_00a4f8d4','Xx*'),('u32 k = 0xffff; if (t == 27) { u16 w; fn_00a401d8(p, &w); k = w; p += 2; n -= 2; } if (n != 64) return 2; G->m_44(x->m_0 & 0x3fffffff, k, x->m_4->m_8, p); '+tl).replace('G','g_01534420_[0]' if '[]' in gd else 'g_01534420_')))
go('00a4fb0c','Xx* x, int t, const u8* p, int n','P2XxiPKhi',O,'u32')
O=[]
q='void* g_015349d0_[2] = {(void*)1};\n'
for q in (q,'extern "C" { extern void* g_015349d0_[]; }\n'):
 for pf in ('const ',''):
  h='struct Pp { int a, b; }; struct Vt { int z[3]; void (*m_12)(void*, Pp); u32 (*m_16)(void*, Pp); }; extern "C" { extern const Vt g_01354784_; }\n'+q+stub('int','stub_00a5a344','int')+stub('int','stub_00a5a0d8','int')+'static inline u32 cl(int a, int b) { Pp p; p.b = b; p.a = a; return g_01354784_.m_16(g_015349d0_[0], p); }\nstatic inline u32 c2(Pp q) { Pp p; p.b = q.b; p.a = q.a; return g_01354784_.m_16(g_015349d0_[0], p); }\n'
  for b in ('int vb = p->b; int va = p->a; int r = stub_00a5a344(1); if (r) return r; for (;;) { if (!cl(va, vb)) return r; r = stub_00a5a0d8(1); if (r) return r; }','Pp v = *p; int r = stub_00a5a344(1); if (r) return r; for (;;) { if (!c2(v)) return r; r = stub_00a5a0d8(1); if (r) return r; }','Pp v; v.b = p->b; v.a = p->a; int r = stub_00a5a344(1); if (r) return r; for (;;) { if (!c2(v)) return r; r = stub_00a5a0d8(1); if (r) return r; }'):
   O.append((h,b))
go('00a5a53c','int, const Pp* p','iPK2Pp',O,'int'); go('00a5a53c','int, Pp* p','iP2Pp',O,'int')
B='extern "C" { int fn_00a4163c(void*, char*); %s fn_00a4176c(void*, char*); %s fn_00a4189c(void*, char*); %s }\n'
O=[(B%(x,y,'int fn_x(void*, char*);'),'if (%sfn_00a4163c(h, o + 0) && %sfn_00a4176c(h, o + 4) && %s && fn_00a4189c(h, o + 12)) return 0; return -21;'%('',cx,c3)) for x in ('int','void*','u32') for y in ('int','void*','u32') for cx in ('','(int)') for c3 in ('fn_00a4163c(h, o + 8)','(u32)fn_00a4163c(h, o + 8)','fn_00a4163c(h, o + 8) != 0','(fn_00a4163c(h, o + 8) ? 1 : 0)')]
O+=[(h.replace('int fn_00a4163c','void* fn_00a4163c'),b.replace('(u32)','(int)')) for h,b in O]
go('00a5dabc','void* h, char* o','PvPc',O,'int')
