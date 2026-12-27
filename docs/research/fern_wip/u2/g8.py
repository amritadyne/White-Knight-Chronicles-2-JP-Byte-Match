exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
O=[]
for vs in ('int a, b;','u32 a, b;'):
 for gt in ('void*','u32'):
  for i,q in enumerate(('extern "C" { extern Gq g_01534a64_; }\n','Gq g_01534a64_ = {{1}};\n')):
   for ex in ('((u64)(u32)v->m_104 << 32) | (u32)v->m_108','(u32)v->m_108 | ((u64)(u32)v->m_104 << 32)','((u64)(u32)v->m_104 << 32) + (u32)v->m_108'):
    for z in ('v->m_104 = 0; v->m_108 = 0;','v->m_104 = v->m_108 = 0;'):
     O.append(('struct Kz { u64 v; }; struct Vt { int z[3]; void (*m_12)(%s, Kz); void* (*m_16)(%s, u64); Kz (*m_20)(%s, void*); }; extern "C" { extern Vt g_01354784_; }\nstruct Gq { int z[3]; %s m_12; }; struct Vv { int z[26]; %s }; '%(gt,gt,gt,gt,vs.replace('a, b','m_104, m_108'))+q+stub('void','stub_00a5c778','void*'),'void* t = g_01354784_.m_16(g_01534a64_.m_12, %s); if (t) { stub_00a5c778(t); g_01354784_.m_12(g_01534a64_.m_12, g_01354784_.m_20(g_01534a64_.m_12, t)); } %s'%(ex,z)))
go('00a5c9c4','Vv* v','P2Vv',O,'void')
O=[]
for gd in GD('Gs','g_01531688_'):
 for tl in ('g.m_1664(g.m_1668); g.m_1664 = 0;','g.m_1664(&g.m_1668[0]); g.m_1664 = 0;'):
  for ex in ('((u64)s->m_0[i].a << 32) | s->m_0[i].b','s->m_0[i].b | ((u64)s->m_0[i].a << 32)','((u64)s->m_0[i].a << 32) + s->m_0[i].b','mk(s, i)','mj(s->m_0, i)'):
   for lp in ('for (int i = 0; i < 16; i++)','for (u32 i = 0; i < 16; i++)'):
    O.append((GS+'struct Cx { Pr m_0[16]; u32 m_128, m_132; };\nstatic inline u64 mk(const Cx* s, int i) { return ((u64)s->m_0[i].a << 32) | s->m_0[i].b; }\nstatic inline u64 mj(const Pr* s, int i) { return ((u64)s[i].a << 32) | s[i].b; }\n'+gd+EX%'u64',('fn_00bc80a0(g.m_1408, 0, 256); %s fn_00a3cf08(&g.m_1668[i], X); g.m_1924 = s->m_128; g.m_1928 = fn_00a2e6f8(s->m_132); '%lp+tl).replace('X',ex).replace('g.','g_01531688_.')))
go('00a3224c','const Cx* s','PK2Cx',O,'void')
O=[]
for u8 in ('int','u32','void*'):
 for ft in ('u32','int'):
  for gd in GD('Ft*','g_01534420_','{(Ft*)1}')+('extern "C" { extern Ft* g_01534420_[]; }\n',):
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
