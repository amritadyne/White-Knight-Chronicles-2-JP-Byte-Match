import os,re,itertools
exec(open(os.environ['S']+'/u2/i.py').read().split('# record writers')[0])
SN='struct Sn { char z0[4]; Sn* m_4; int m_8; int m_12; u8 m_16, m_17; short m_18; u32 z20; const char* m_24; u32 z28; short m_32; char z34[6]; short m_40; char z42[6]; float m_48, m_52; int z56; char m_60[52]; int m_112; char z116[96]; short m_212, m_214, m_216; char z218[71]; u8 m_289; char z290[2]; char m_292; u8 m_293; char z294[2]; u32 m_296; const char* m_300; char z304[81]; signed char m_385; short m_386; int m_388; float m_392; int z396[2]; float m_404; };\n'
def E(a,sig,m,bodies,rt='void'): go(a,[H+rt+' f(%s) { %s }\n// as ._Z1f%s %s\n'%(sig,b,m,a) for b in bodies])
def stub(sig,name,args): return 'static %s __attribute__((noinline)) %s(%s) { %s }\n'%(sig,name,args,'__asm__ volatile ("" : : : "memory");' if sig=='void' else sig+' r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r;')
H=SN+'extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); int fn_00a9c3ac(int); void fn_00a9d480(int, int); void fn_00a9dde4(int, int); void fn_00a9e92c(int, int); }\n'
G1=lambda n,k:['Sn* s = fn_00a9c84c(id, "%s"); if (s) { int q = 0; int t = (int)(v * 4096.0f); if (t > -1) { q = t; if (t > 16384) q = 16384; } fn_00aa6e64(s->m_60, %d, q); }'%(n,k)]
E('00a9d370','int id, float v','if',G1('SetFilterOutGain',25)); E('00a9d3f8','int id, float v','if',G1('SetFilterInGain',24))
E('00a9d480','int id, int x','ii',['Sn* s = fn_00a9c84c(id, "SetLfeBoostLevel"); if (s) { int q = -4096; if (x > -4097) { q = x; if (x > 4096) q = 4096; } fn_00aa6e64(s->m_60, 19, q); }'])
for a,t in (('00a9d53c','fn_00a9d480'),('00a9dfcc','fn_00a9dde4'),('00a9ea14','fn_00a9e92c')):
    H0=H; H+='' ; E(a,'int id, int x','ii',[t+'(id, fn_00a9c3ac(x < -128 ? -128 : x > 128 ? 128 : x));','int q = -128; if (x >= -128) { q = x; if (x > 128) q = 128; } '+t+'(id, fn_00a9c3ac(q));',t+'(id, fn_00a9c3ac(x >= -128 ? (x <= 128 ? x : 128) : -128));','if (x < -128) x = -128; else if (x > 128) x = 128; '+t+'(id, fn_00a9c3ac(x));'])
G2=lambda n,k:['Sn* s = fn_00a9c84c(id, "%s"); if (s) { int q = 16384; if (v < 4.0f) { q = 0; if (!(v < 0.0f)) q = (int)(v * 4096.0f); } fn_00aa6e64(s->m_60, %d, q); }'%(n,k)]
E('00a9d81c','int id, float v','if',G2('SetSpeed',14)); E('00a9d8a8','int id, float v','if',G2('SetPitch',13))
H=SN+'struct G1 { u32 z[2]; Sn* m_8; u32 y; Sn* m_16; }; extern G1 g_01538b14_, g_01538a80_;\n'
for a,g in (('00a9c1c4','g_01538b14_.m_8'),('00a93740','g_01538a80_.m_16')):
    E(a,'Sn** o','PP2Sn',['int n = 0; Sn* s = %s; while (s->m_8 >= 0) { *o++ = s; n++; s = s->m_4; } return n;'%g,'int n = 0; for (Sn* s = %s; s->m_8 >= 0; s = s->m_4) { *o++ = s; n++; } return n;'%g],'int')
L=lambda c:['int n = 0; for (Sn* s = g_01538b14_.m_8; s->m_8 >= 0; s = s->m_4) { if (s->m_289 & 2) continue; if (all || s->m_385 <= 0) { %s *o++ = s; n++; } } return n;'%c,'int n = 0; for (Sn* s = g_01538b14_.m_8; s->m_8 >= 0; s = s->m_4) { if (!(s->m_289 & 2) && (all != 0 || s->m_385 <= 0)) { %s *o++ = s; n++; } } return n;'%c]
E('00a9c218','Sn** o, int all','PP2Sni',L(''),'int'); E('00a9c294','Sn** o, int k, int all','PP2Snii',L('if (s->m_18 != k) continue;'),'int'); E('00a9c320','Sn** o, int k, int all','PP2Snii',L('if (s->m_32 != k) continue;'),'int')
H='''struct Dv { char z[272]; int m_272; char y[36]; void* m_312; }; struct Rc { int id; Dv* m_4; u32 m_8; int m_12; }; struct Gr { u32 a; Rc* m_4; int m_8, m_12; }; extern Gr g_0153abd0_; extern "C" int fn_00aacba8(); extern "C" void fn_00ab5f84();
static inline Rc* fi() { int t = fn_00aacba8(); for (int i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv* dv() { Rc* r = fi(); return &r->m_4[r->m_12]; }
'''
E('00aaa568','','v',['return dv()->m_272;'],'int'); E('00aaa614','int x','i',['dv()->m_272 = x;']); E('00aaa1b4','','v',['return dv()->m_312;'],'void*'); E('00aaa2a8','void* x','Pv',['Dv* d = dv(); void* o = d->m_312; if (x == 0) x = (void*)fn_00ab5f84; d->m_312 = x; return o;','Dv* d = dv(); void* o = d->m_312; if (x) d->m_312 = x; else d->m_312 = (void*)fn_00ab5f84; return o;'],'void*')
H='''struct Fh { u32 m_0; u8 m_4, m_5, m_6, m_7; u32 z[3]; int m_20, m_24, m_28; char y[648]; }; struct Gf { u32 a; Fh* m_4; int m_8; }; extern Gf g_0153d1d0_; extern int g_0141c3d0_[]; extern u32 g_014324a8_[]; extern const char* const g_014324b0_[]; extern "C" int fn_00ab5c10(u32, const char*, int, const char*, ...);
static inline Fh* fh(int h, const char* n) { if (h >= 0 && h <= g_0153d1d0_.m_8 - 1) { Fh* s = &g_0153d1d0_.m_4[h]; if (s->m_4 != 0 && s->m_7 != 1) return s; } if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 237, "'%s%s' unknown file handle ID (%d)\\n", g_014324b0_[0], n, h); return 0; }
'''
for a,n,o in (('00ab3218','GetOpenQueue',20),('00ab32e0','GetOpenDevice',24)): E(a,'int h','i',['Fh* s = fh(h, "%s"); if (s) return s->m_%d; return -1;'%(n,o),'Fh* s = fh(h, "%s"); return s ? s->m_%d : -1;'%(n,o),'int r = -1; Fh* s = fh(h, "%s"); if (s) r = s->m_%d; return r;'%(n,o)],'int')
