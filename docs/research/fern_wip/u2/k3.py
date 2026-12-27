import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/h6.py').read(); exec(t[:t.index("H='''typedef long")])
H='struct Sl { int m_0; char m_4[8]; char m_12[16]; char m_28[572]; }; struct Gs { u32 a[2]; Sl m_8[16]; }; extern Gs g_0153abe0_; extern "C" int fn_00bc97a0(const char*, const char*);\n'+'extern "C" int fn_00ab51a4(const char*, const char*);\n'
for D in ('',): 
  H0=H
  for H in (H0,H0.replace('extern Gs g_0153abe0_;','Gs g_0153abe0_;')):
    for a,m,c in (('00aab868','m_28','fn_00ab51a4(n, s->m_28)'),('00aab930','m_12','fn_00bc97a0(s->m_12, n) == 0')):
        O=[]
        for l in ('Sl* s = g_0153abe0_.m_8; for (int i = 0; i < 16; i++, s++) { if (s->m_0 < 0) continue; if (s->M[0] == 0) continue; if (C) return i; } return -1;','Sl* s = g_0153abe0_.m_8; for (int i = 0; i < 16; i++, s++) { if (s->m_0 >= 0 && s->M[0] && C) return i; } return -1;','for (int i = 0; i < 16; i++) { Sl* s = &g_0153abe0_.m_8[i]; if (s->m_0 < 0) continue; const char* q = s->M; if (*q == 0) continue; if (C) return i; } return -1;','for (int i = 0; i < 16; i++) { Sl* s = &g_0153abe0_.m_8[i]; if (s->m_0 >= 0) { if (s->M[0]) { if (C) return i; } } } return -1;','int i; for (i = 0; i < 16; i++) { if (g_0153abe0_.m_8[i].m_0 >= 0 && g_0153abe0_.m_8[i].M[0] && C) return i; } return -1;'.replace('C)',c.replace('s->','g_0153abe0_.m_8[i].')+')')): O.append(l.replace('C)',c+')').replace('M',m))
        E(a,'const char* n','PKc',O,'int')
AL='struct Al { virtual void* v0(void*, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); }; extern Ap g_0141c5d8_;\n'
H=AL+'''struct RB { RB(int); virtual ~RB(); void b(); void nm(const char*); char z[212]; u8 m_216; u32 m_220, m_224; char y[44]; }; struct RC : RB { void* m_272; RC(int); virtual ~RC(); }; extern u8 g_0141c61c_; extern "C" void fn_00adea8c(const char*, u32, u32, u32);
'''
B0='u32 n = m_224 * m_220; m_272 = g_0141c5d8_.m_8->v0((void*)n, 0x100c010c, 0, 0); if (m_272 == 0) { fn_00adea8c("ramcache(%lux%lu) failed to initialize: couldn\'t allocate %u bytes\\n", m_224, m_220, n); m_216 = 1; }'
go('00ab7b60',[H+'RC::RC(int a) : RB(a) { %s }\n// as ._ZN2RCC1Ei 00ab7b60\n'%B0,H+'RC::RC(int a) : RB(a) { %s }\n// as ._ZN2RCC1Ei 00ab7b60\n'%B0.replace('m_272 = g','void* q = m_272 = g').replace('if (m_272 == 0)','if (!q)')])
go('00ab7c1c',[H+'RC::RC(int a) : RB(a) { %s }\n// as ._ZN2RCC2Ei 00ab7c1c\n'%B0])
for a,k in (('00ab8dc0','D1'),('00ab8e74','D2')):
    go(a,[H+'RC::~RC() { if (m_272) g_0141c5d8_.m_8->v4(m_272, 0x100c010c, 0, 0); if (!g_0141c61c_) nm("RAM cache"); }\n// as ._ZN2RC%sEv %s\n'%(k,a),H+'RC::~RC() { if (m_272) g_0141c5d8_.m_8->v4(m_272, 0x100c010c, 0, 0); if (g_0141c61c_) return; nm("RAM cache"); }\n// as ._ZN2RC%sEv %s\n'%(k,a)])
H='struct Cc { u32 v; char z[216]; u32 m_220; }; struct Rg { char z[48]; long long m_48; long long q; long long m_64; };\n'
e='(int)((r->m_64 + r->m_48 - 1) / c->m_220 - r->m_48 / c->m_220 + 1)'
E('00ab70b8','Cc* c, Rg* r','P2CcP2Rg',['if (r->m_64 <= 0) return 0; if (r->m_64 >= (long long)c->m_220 * 0x7ffffffe) return 0x7fffffff; return %s;'%e,'if (r->m_64 <= 0) return 0; long long b = c->m_220; if (r->m_64 >= b * 0x7ffffffe) return 0x7fffffff; return (int)((r->m_64 + r->m_48 - 1) / b - r->m_48 / b + 1);','if (r->m_64 <= 0) return 0; long long b = c->m_220; if (r->m_64 >= b * 0x7ffffffe) return 0x7fffffff; return (int)((r->m_64 + r->m_48 - 1) / b) - (int)(r->m_48 / b) + 1;'],'int')
H='typedef __builtin_va_list va_list; extern void (*g_014324b4_)(const char*); extern "C" int fn_01056944(char*, const char*, va_list);\n'
E('00ab5b60','const char* s, ...','PKcz',['char b[1024]; va_list v; __builtin_va_start(v, s); fn_01056944(b, s, v); __builtin_va_end(v); g_014324b4_(b);'])
H='struct Fl { virtual const char* v0(); virtual const char* v4(); virtual const char* v8(); virtual const char* v12(u32); }; struct Ps { char z[64]; Fl* m_64; char y[252]; u32 m_320; };\n'
E('00abea30','Ps* p, u32 k','P2Psj',['switch (k - p->m_320) { case 0: return "PSARC_DECOMPRESS1_64K"; case 1: return "PSARC_DECOMPRESS2_64K"; case 2: return "PSARC_DECOMPRESS3_64K"; case 3: return "PSARC_DECOMPRESS4_64K"; } return p->m_64->v12(k);','u32 i = k - p->m_320; if (i == 0) return "PSARC_DECOMPRESS1_64K"; if (i == 1) return "PSARC_DECOMPRESS2_64K"; if (i == 2) return "PSARC_DECOMPRESS3_64K"; if (i == 3) return "PSARC_DECOMPRESS4_64K"; return p->m_64->v12(k);','switch (k - p->m_320) { default: return p->m_64->v12(k); case 0: return "PSARC_DECOMPRESS1_64K"; case 1: return "PSARC_DECOMPRESS2_64K"; case 2: return "PSARC_DECOMPRESS3_64K"; case 3: return "PSARC_DECOMPRESS4_64K"; }'],'const char*')
H='extern const u8 g_011bdf50_[]; \n'
E('00abeb38','const char*const* a, const char*const* b','PKPKcS2_',['const char* x = *a; const char* y = *b; int i = 0; char p, q; do { p = g_011bdf50_[(u8)x[i]]; q = g_011bdf50_[(u8)y[i]]; i++; } while (p && q && p == q); if (p == 0) return -(q != 0); if (q == 0) return 1; return p - q;'],'int')
H='struct Rq { char z[20]; u32 m_20, m_24; }; struct Rm { char z[220]; u32 m_220; char y[48]; char* m_272; }; struct Ap { u32 a[4]; void (*m_16)(void*, void*, u32); }; extern Ap g_0141c5d8_; extern "C" void fn_00bc8580(void*, const void*, u32);\n'
E('00ab776c','Rm* c, int h, int i, void* s, Rq* r','P2RmiiPvP2Rq',['char* d = c->m_272 + i * c->m_220; if (r->m_20 > 4095) g_0141c5d8_.m_16(d, s, r->m_20); else fn_00bc8580(d, s, r->m_20); r->m_24 = r->m_20; return true;','char* d = c->m_272 + c->m_220 * i; if (r->m_20 >= 4096) g_0141c5d8_.m_16(d, s, r->m_20); else __builtin_memcpy(d, s, r->m_20); r->m_24 = r->m_20; return true;'],'bool')
