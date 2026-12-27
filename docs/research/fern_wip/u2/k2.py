import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/h6.py').read(); exec(t[:t.index("H='''typedef long")])
t9=open(S+'/u2/h9.py').read(); FI=t9[t9.index("FI='")+4:t9.index("'\nimport sys")]
H='struct Dv { u32 a[2]; char m_8[308]; }; struct Rc { int id; Dv* m_4; u32 m_8; int m_12; }; struct Gr { u32 a; Rc* m_4; int m_8, m_12; }; extern Gr g_0153abd0_; extern "C" int fn_00aacba8();\n'+FI+'\nstatic inline Dv* dv() { Rc* r = fi(); return &r->m_4[r->m_12]; }\n'
E('00aaa984','','v',['return dv()->m_8;'],'char*')
H='struct Sl { int m_0; char m_4[8]; char m_12[16]; char m_28[572]; }; struct Gs { u32 a[2]; Sl m_8[16]; }; extern Gs g_0153abe0_; extern "C" int fn_00bc97a0(const char*, const char*);\n'+stub('int','stub_00ab51a4','const char*, const char*')
for l in ('for (int i = 0; i < 16; i++) { Sl* s = &g_0153abe0_.m_8[i]; if (s->m_0 >= 0 && s->M[0] && C) return i; } return -1;','for (int i = 0; i < 16; i++) { if (g_0153abe0_.m_8[i].m_0 < 0) continue; if (g_0153abe0_.m_8[i].M[0] == 0) continue; if (C) return i; } return -1;'):
    E('00aab868','const char* n','PKc',[l.replace('C)','stub_00ab51a4(n, g_0153abe0_.m_8[i].m_28))').replace('M[0]','m_28[0]')],'int')
    E('00aab930','const char* n','PKc',[l.replace('C)','fn_00bc97a0(g_0153abe0_.m_8[i].m_12, n) == 0)').replace('M[0]','m_12[0]')],'int')
AL='struct Al { virtual void* v0(void*, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); }; extern Ap g_0141c5d8_;\n'
H=AL+'static inline const u32& mx(const u32& a, const u32& b) { return a < b ? b : a; }\nstatic inline const u32& mx2(const u32& a, const u32& b) { return b > a ? b : a; }\n'
W=['g_0141c5d8_.m_8->V(p, A | mx(2, n), 0, 0);','g_0141c5d8_.m_8->V(p, A | mx2(2, n), 0, 0);','g_0141c5d8_.m_8->V(p, A | mx2(n, 2), 0, 0);','g_0141c5d8_.m_8->V(p, A | mx(n, 2), 0, 0);']
for a,v,A,p,sg,rt in (('00ab6ca0','v4','f | 256','void* p, u32 f, u32 n','Pvjj','void'),('00ab6e3c','v4','f','void* p, u32 f, u32 n','Pvjj','void'),('00ab6da8','v0','f | 256','void* p, u32 f, u32 n','Pvjj','void*'),('00ab6ec8','v0','f','void* p, u32 f, u32 n','Pvjj','void*')):
    E(a,sg.replace and p,sg,[('return ' if rt!='void' else '')+w.replace('V(',v+'(').replace('A',A) for w in W]+[('return ' if rt!='void' else '')+w.replace('V(',v+'(').replace('A | ','').replace('0, 0)','0, 0)').replace('mx','(%s) | mx'%A) for w in W[:1]],rt)
H=AL+'''struct RB { RB(const char*); virtual ~RB(); char z[212]; u8 m_216; u32 m_220, m_224; char y[44]; void* m_272; void b(); }; extern u8 g_0141c61c_; extern "C" { void fn_00ab79b8(void*); void fn_00ab7904(void*); void fn_00ab8b9c(void*, const char*); void fn_00adea8c(const char*, u32, u32, u32); }
'''
F=H
VT='extern u32 g_01365ee8[]; struct RC { u32 v; char z[212]; u8 m_216; u32 m_220, m_224; char y[44]; void* m_272; };\n'
H=F+VT
E('00ab7b60','RC* t','P2RC',['fn_00ab79b8(t); t->v = (u32)(g_01365ee8 + 2); u32 n = t->m_224 * t->m_220; t->m_272 = g_0141c5d8_.m_8->v0((void*)n, 0x100c010c, 0, 0); if (t->m_272 == 0) { fn_00adea8c("ramcache(%lux%lu) failed to initialize: couldn\'t allocate %u bytes\\n", t->m_224, t->m_220, n); t->m_216 = 1; }'])
E('00ab8dc0','RC* t','P2RC',['t->v = (u32)(g_01365ee8 + 2); if (t->m_272) g_0141c5d8_.m_8->v4(t->m_272, 0x100c010c, 0, 0); if (!g_0141c61c_) fn_00ab8b9c(t, "RAM cache"); fn_00ab7904(t);'])
H='struct Cc { u32 v; char z[216]; u32 m_220; }; struct Rg { char z[48]; s64 m_48; s64 q; s64 m_64; };\n'.replace('s64','long long')
E('00ab70b8','Cc* c, Rg* r','P2CcP2Rg',['int n = 0; if (r->m_64 > 0 && r->m_64 < (long long)c->m_220 * 0x7fffffffLL) n = (r->m_64 + r->m_48 - 1) / c->m_220 - r->m_48 / c->m_220 + 1; return n;','if (r->m_64 <= 0) return 0; if (r->m_64 >= (long long)c->m_220 * 0x7fffffff) return 0; return (int)((r->m_64 + r->m_48 - 1) / c->m_220 - r->m_48 / c->m_220 + 1);','int n = 0; long long b = c->m_220; if (r->m_64 > 0 && r->m_64 < b * 0x7fffffff) { long long e = (r->m_48 + r->m_64 - 1) / b; long long s = r->m_48 / b; n = e - s + 1; } return n;'],'int')
H='typedef __builtin_va_list va_list; struct Io { virtual void v0(const char*); }; extern Io g_014324b4_; extern "C" int fn_01056944(char*, const char*, va_list);\n'
E('00ab5b60','const char* s, ...','PKcz',['char b[1024]; va_list v; __builtin_va_start(v, s); fn_01056944(b, s, v); __builtin_va_end(v); (&g_014324b4_)->v0(b);'])
H='extern "C" { int fn_00ab5ce4(int, const char*, char*); int fn_00bcb570(const char*, int, int); void fn_00ab5b60(const char*, ...); } extern int g_0141c3d0_[];\n'
E('00ab5df0','int a, const char* k, int* o, int d','iPKcPii',['char b[16]; if (fn_00ab5ce4(a, k, b) == 0) *o = d; else { *o = fn_00bcb570(b, 0, 10); if (g_0141c3d0_[0] & 4) fn_00ab5b60("sgsfile : %s=%d\\n", k, *o); } return *o;','char b[16]; if (fn_00ab5ce4(a, k, b) != 0) { *o = fn_00bcb570(b, 0, 10); if (g_0141c3d0_[0] & 4) fn_00ab5b60("sgsfile : %s=%d\\n", k, *o); } else *o = d; return *o;'],'int')
