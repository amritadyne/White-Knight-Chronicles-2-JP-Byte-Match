exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
O=[]
for gd in GD('Gi','g_015349c8_','{(void*)1}')[1:]:
 H='struct Gi { void* m_0; int m_4; }; struct Vq { int (*m_0)(int*, int, u16); }; '+gd+'extern "C" { extern void* g_01365ccc_[]; extern Vq g_013547b8_; }\nstatic inline int in(u16 n) { if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; return g_013547b8_.m_0(&g_015349c8_.m_4, 84, n); }\nstatic inline void i0() { if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; }\n'
 for b in ('return g.m_4 ? -1 : in(n);','int r = -1; if (g.m_4) return r; r = in(n); return r;','if (g.m_4) return -1; int r = in(n); return r;','int r = -1; if (!g.m_4) { i0(); r = g_013547b8_.m_0(&g.m_4, 84, n); } return r;','if (!g.m_4) return in(n); return -1;','if (!g.m_4) { i0(); return g_013547b8_.m_0(&g.m_4, 84, n); } else return -1;'):
  O.append((H,b.replace('g.','g_015349c8_.')))
go('00a588bc','u16 n','t',O,'int')
JB='struct Jb { int m_0; u8 m_4; int m_8; u32 m_12; int y[9]; int m_52, m_56; int y2[2]; int m_68, m_72; };\n'
O=[(JB+'struct Ou { int a[%d]; };\nextern "C" { u32 fn_00a343e4(Jb*, Ou*, void*); void* memset(void*, int, u32); }\n'%n,z+s+' return fn_00a343e4(&j, &o, b);') for n in (12,9) for z in ('Ou o; Jb j __attribute__((aligned(16))); memset(&j, 0, 76); ','Ou o; Jb j; memset(&j, 0, 76); ','Ou o; Jb j = { 0 }; ') for s in ('j.m_0 = a; j.m_4 = 80; j.m_8 = c; j.m_12 = 0xffff; j.m_52 = 256; j.m_56 = d; j.m_72 = e; j.m_68 = 0;','j.m_0 = a; j.m_8 = c; j.m_4 = 80; j.m_52 = 256; j.m_12 = 0xffff; j.m_56 = d; j.m_72 = e; j.m_68 = 0;')]
go('00a59228','int a, void* b, int c, int d, int e','iPviii',O,'u32')
O=[('struct X8 { int z[2]; int m_8; }; struct Xx { u32 m_0; X8* m_4; int m_8; }; struct Ft { int z[11]; %s (*m_44)(u32, %s, int, const u8*); }; '%(r0,at)+gd+'extern "C" void fn_00a401d8(const u8*, u16*);\n'+stub('u32','stub_00a4f8d4',ar),('%s k = 0xffff; if (t == 27) { u16 w; fn_00a401d8(p, &w); k = w; p += 2; n -= 2; } if (n != 64) return 2; G->m_44(x->m_0 & 0x3fffffff, k, x->m_4->m_8, p); u32 r = 0; if (x->m_8 == 3) { r = stub_00a4f8d4(%s); if (r == 0) x->m_8 = 4; } return r;'%(kt,'x' if ar=='Xx*' else '(u32)x')).replace('G','g_01534420_')) for r0 in ('void','int') for at in ('u16',) for kt in ('u32','int') for ar in ('Xx*','u32') for gd in GD('Ft*','g_01534420_','{(Ft*)1}')]
go('00a4fb0c','Xx* x, int t, const u8* p, int n','P2XxiPKhi',O,'u32')
O=[]
for pt in ('struct Pp { int a, b; };','struct Pp { int a, b; Pp() {} Pp(const Pp& o) : a(o.a), b(o.b) {} };','struct Pp { int a, b; Pp() {} Pp(const Pp& o) { b = o.b; a = o.a; } };'):
 PP=pt+' struct Vt { int z[3]; void (*m_12)(void*, Pp); u32 (*m_16)(void*, Pp); }; extern "C" { extern %sVt g_01354784_; }\n'
 for cn in ('','const '):
  q='void* g_015349d0_[2] = {(void*)1};\n'
  h=PP%cn+q+stub('int','stub_00a5a344','int')+stub('int','stub_00a5a0d8','int')+'static inline u32 cl(Pp p) { return g_01354784_.m_16(g_015349d0_[0], p); }\n'
  for v in ('Pp v = *p;','Pp v; v.b = p->b; v.a = p->a;','Pp v; v.a = p->a; v.b = p->b;','int vb = p->b; int va = p->a;'):
   for c in ('cl(v)','g_01354784_.m_16(g_015349d0_[0], v)'):
    b=v+' int r = stub_00a5a344(1); if (r) return r; for (;;) { if (!C) return r; r = stub_00a5a0d8(1); if (r) return r; }'
    if 'va' in v: b=b.replace('if (!C)','Pp v; v.b = vb; v.a = va; if (!C)')
    O.append((h,b.replace('C',c)))
go('00a5a53c','int, const Pp* p','iPK2Pp',O,'int')
S13='struct S3 { char '+', '.join('c%d'%i for i in range(13))+'; };\nstruct S4 { char a[12]; char z; };\nstruct S5 { char a[13]; };\n'
O=[(S13,b) for b in ('if (!d) return -21; *(S3*)d = *(const S3*)"200912101400"; return 0;','if (!d) return -21; *(S5*)d = *(const S5*)"200912101400"; return 0;','if (!d) return -21; *(S4*)d = *(const S4*)"200912101400"; return 0;')]
go('00a5a8ac','char* d','Pc',O,'int')
VV='struct Ev { int m_0; u16 m_4; int m_8, m_12; }; struct Vv { int z[6]; void (*m_24)(Ev*, int, void*); char m_28[24]; int m_52, m_56, m_60; int y[2]; u32 m_72; };\n'
O=[]
for st in ('u32 st = v->m_72 >> 28;',):
 for sw in ('switch (k) { case 3: case 6: break; case 4: case 5: if (st <= 1) return; break; default: return; }','switch (k) { case 4: case 5: if (st > 1) break; return; case 3: case 6: break; default: return; }','if (k > 5) { if (k != 6) return; } else if (k >= 4) { if (st <= 1) return; } else if (k != 3) return;'):
  for s in ('Ev e; e.m_0 = k; e.m_4 = d; e.m_8 = c; e.m_12 = g; v->m_52 = b; v->m_56 = a; v->m_60 = d == 0;','Ev e; e.m_0 = k; e.m_12 = g; e.m_8 = c; v->m_52 = b; v->m_56 = a; v->m_60 = d == 0; e.m_4 = d;','Ev e; e.m_0 = k; e.m_12 = g; e.m_8 = c; e.m_4 = d; v->m_52 = b; v->m_56 = a; v->m_60 = d == 0;'):
   O.append((VV,st+sw+' '+s+' v->m_24(&e, 0, v->m_28);'))
go('00a5bba0','Vv* v, u32 k, int a, int b, int c, int d, int g','P2Vvjiiiii',O,'void')
AR=('struct Pr { u32 a[2]; };','struct Pr { u8 a[8]; };','struct Pr { u16 a[4]; };')
O=[]
for ar in AR:
 for o2 in ('Pr','u64','K8'):
  for t in ('void*','u32'):
   for i,q in enumerate(('extern "C" { extern Gq g_01534a64_; }\n','Gq g_01534a64_ = {{1}};\n')):
    d=stub('void','stub_00a5c778','void*')
    O.append((ar.replace('u8 a[8];','u8 a[8] __attribute__((aligned(4)));')+' struct K8 { u64 v; }; struct Vt { int z[3]; void (*m_12)(%s, %s); void* (*m_16)(%s, Pr); %s (*m_20)(%s, void*); }; extern "C" { extern Vt g_01354784_; }\nstruct Gq { int z[3]; %s m_12; }; struct Vv { int z[26]; union { Pr m_104; int w[2]; }; }; '%(t,o2,t,o2,t,t)+q+d,'void* t = g_01354784_.m_16(g_01534a64_.m_12, v->m_104); if (t) { stub_00a5c778(t); g_01354784_.m_12(g_01534a64_.m_12, g_01354784_.m_20(g_01534a64_.m_12, t)); } v->w[0] = 0; v->w[1] = 0;'))
go('00a5c9c4','Vv* v','P2Vv',O,'void')
O=[(GS.replace('struct Pr { u32 a, b; };',ar)+'struct Cx { Pr m_0[16]; u32 m_128, m_132; };\n'+gd+EX%'Pr','fn_00bc80a0(g.m_1408, 0, 256); for (int i = 0; i < 16; i++) fn_00a3cf08(&g.m_1668[i], s->m_0[i]); g.m_1924 = s->m_128; g.m_1928 = fn_00a2e6f8(s->m_132); g.m_1664(g.m_1668); g.m_1664 = 0;'.replace('g.','g_01531688_.')) for ar in AR[:1]+AR[2:] for gd in GD('Gs','g_01531688_')]
go('00a3224c','const Cx* s','PK2Cx',O,'void')
O=[]
for ar in AR[:1]+AR[2:]:
 for gd in GD('Gs','g_01531688_'):
   for l in ('for (int i = 0; i < 256; i++) { E32* e = &g.m_1932[i]; IF }','for (E32* e = g.m_1932; e != g.m_1932 + 256; e++) { IF }','E32* e = g.m_1932; for (int i = 0; i < 256; i++, e++) { IF }'):
    for c in ('if (fn_00a3ce74(e->m_4, k) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }','if (fn_00a3ce74(e->m_4, k) && e->m_0 == 2 && (u16)id == (u16)e->m_12) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }'):
     O.append((ar+' struct E32 { u8 m_0; Pr m_4; u32 m_12; Pr m_16, m_24; }; struct Gs { char z[1932]; E32 m_1932[256]; }; '+gd+'extern "C" { int fn_00a3ce2c(Pr); int fn_00a3ce74(Pr, Pr); void fn_00a43fc8(Pr*, Pr*); }\n',('if (fn_00a3ce2c(k)) return; '+l.replace('IF',c)).replace('g.','g_01531688_.')))
go('00a331e0','Pr k, u32 id','2Prj',O,'void')
