import os,re,itertools
t=open(os.environ['S']+'/u2/h1.py').read()
exec(t[:t.index("H=SN+'extern")])
H=stub('int','stub_00a9c3ac','int')+stub('void','stub_00a9d480','int, int')+stub('void','stub_00a9dde4','int, int')+stub('void','stub_00a9e92c','int, int')
for a,t_ in (('00a9d53c','stub_00a9d480'),('00a9dfcc','stub_00a9dde4'),('00a9ea14','stub_00a9e92c')):
    E(a,'int id, int x','ii',[t_+'(id, stub_00a9c3ac(x < -128 ? -128 : x > 128 ? 128 : x));','int q = -128; if (x >= -128) { q = x; if (x > 128) q = 128; } '+t_+'(id, stub_00a9c3ac(q));','if (x < -128) x = -128; else if (x > 128) x = 128; '+t_+'(id, stub_00a9c3ac(x));'])
H=SN.replace('Sn* m_4;','u32 m_4;')+'struct G1 { u32 z[2]; u32 m_8; u32 y; u32 m_16; }; extern G1 g_01538b14_, g_01538a80_;\n#define P(x) ((Sn*)(x))\n'
for a,g in (('00a9c1c4','g_01538b14_.m_8'),('00a93740','g_01538a80_.m_16')):
    E(a,'u32* o','Pj',['int n = 0; u32 s = %s; while (P(s)->m_8 >= 0) { *o++ = s; n++; s = P(s)->m_4; } return n;'%g,'int n = 0; for (u32 s = %s; P(s)->m_8 >= 0; s = P(s)->m_4) { *o = s; o++; n++; } return n;'%g,'int n = 0; for (u32 s = %s; P(s)->m_8 >= 0; s = P(s)->m_4) { o[n] = s; n++; } return n;'%g],'int')
    H1=H; H=SN+'struct G1 { u32 z[2]; Sn* m_8; u32 y; Sn* m_16; }; extern G1 g_01538b14_, g_01538a80_;\n'
    E(a,'Sn** o','PP2Sn',['int n = 0; Sn* s = %s; while (s->m_8 >= 0) { Sn* x = s->m_4; *o++ = s; n++; s = x; } return n;'%g,'int n = 0; for (Sn* s = %s, *x; s->m_8 >= 0; s = x) { x = s->m_4; *o++ = s; n++; } return n;'%g],'int'); H=H1
L=lambda c:['int n = 0; for (u32 s = g_01538b14_.m_8; P(s)->m_8 >= 0; s = P(s)->m_4) { if (P(s)->m_289 & 2) continue; if (all || P(s)->m_385 <= 0) { %s *o++ = s; n++; } } return n;'%c,'int n = 0; for (u32 s = g_01538b14_.m_8; P(s)->m_8 >= 0; s = P(s)->m_4) { if ((P(s)->m_289 & 2) || (!all && P(s)->m_385 > 0)) continue; %s *o++ = s; n++; } return n;'%c,'int n = 0; for (u32 s = g_01538b14_.m_8; P(s)->m_8 >= 0; s = P(s)->m_4) { if (P(s)->m_289 & 2) continue; if (all == 0) { if (P(s)->m_385 > 0) continue; } %s *o++ = s; n++; } return n;'%c]
E('00a9c218','u32* o, int all','Pji',L(''),'int'); E('00a9c294','u32* o, int k, int all','Pjii',L('if (P(s)->m_18 != k) continue;'),'int'); E('00a9c320','u32* o, int k, int all','Pjii',L('if (P(s)->m_32 != k) continue;'),'int')
Hd='''struct Dv { char z[272]; int m_272; char y[36]; void* m_312; }; struct Rc { int id; Dv* m_4; u32 m_8; int m_12; }; struct Gr { u32 a; Rc* m_4; int m_8, m_12; }; extern Gr g_0153abd0_; extern "C" int fn_00aacba8(); extern "C" void fn_00ab5f84();
'''
FI=['static inline Rc* fi() { int t = fn_00aacba8(); for (int i = 0; i < g_0153abd0_.m_8; i++) { Rc* r = &g_0153abd0_.m_4[i]; if (r->id == t) return r; } return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }',
'static inline Rc* fi() { int t = fn_00aacba8(); Gr* g = &g_0153abd0_; for (int i = 0; i < g->m_8; i++) { Rc* r = g->m_4 + i; if (r->id == t) return r; } return g->m_4 + g->m_12; }',
'static inline Rc* fi() { int t = fn_00aacba8(); for (int i = 0; i < g_0153abd0_.m_8; i++) { u32 r = (u32)g_0153abd0_.m_4 + i * 16; if (((Rc*)r)->id == t) return (Rc*)r; } return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }',
'static inline Rc* fi() { int t = fn_00aacba8(); Rc* a = g_0153abd0_.m_4; int n = g_0153abd0_.m_8; for (int i = 0; i < n; i++) if (a[i].id == t) return &a[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }',
'static inline Rc* fi() { int t = fn_00aacba8(); Rc* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }',
'static inline Rc* fi() { int t = fn_00aacba8(); Rc* a = g_0153abd0_.m_4; for (int i = 0; i < g_0153abd0_.m_8; i++, a++) if (a->id == t) return a; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }']
O=[Hd+f+'\nstatic inline Dv* dv() { Rc* r = fi(); return &r->m_4[r->m_12]; }\nint f() { return dv()->m_272; }\n// as ._Z1fv 00aaa568\n' for f in FI]
go('00aaa568',O)
