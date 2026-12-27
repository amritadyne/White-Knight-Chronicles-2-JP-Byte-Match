exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
AT='#include <ppu_intrinsics.h>\n#define likely(x) __builtin_expect(!!(x), 1)\n#define unlikely(x) __builtin_expect(!!(x), 0)\nstatic inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }\nstatic inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }\nstatic inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }\nstatic inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }\n'
GG='struct Md { char z[56]; Md* m_56; }; struct Gg { volatile u32 m_0; char z[36]; Md* m_40; }; extern "C" { extern Gg g_0153d208_; void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adf308(void*, const char*); void fn_00adfefc(void*); void fn_00ab6ca0(void*, u32, u32); void* fn_00ab6da8(u32, u32, u32); }\n'
O=[]
for c in ('if (cas(&g_0153d208_.m_0, 0, (u32)m)) return;','if (casr(&g_0153d208_.m_0, 0, (u32)m) == 0) return;','if (casi(&g_0153d208_.m_0, 0, (u32)m) == 0) return;'):
 for nn in ('Mx* m = new Mx("s_mediaListLock");','Mx* m = (Mx*)fn_00ab6da8(40, 0x10420000, 3); fn_00adf308(m, "s_mediaListLock");'):
  h=AT+GG+'struct Mx { char z[40]; Mx(const char* n) { fn_00adf308(this, n); } ~Mx() { fn_00adfefc(this); } static void* operator new(__SIZE_TYPE__ n) { return fn_00ab6da8(n, 0x10420000, 3); } static void operator delete(void* p) { fn_00ab6ca0(p, 0x10420000, 3); } };\n'
  O.append((h,'if (ld(&g_0153d208_.m_0)) return; %s %s delete m;'%(nn,c)))
A('00ac8030','','v',O,'void',900)
O=[]
h=AT+GG+stub('void','stub_00ac8030','')
for lp in ('Md** q = &g_0153d208_.m_40; while (*q && *q != p) q = &(*q)->m_56; if (*q == p) *q = p->m_56;','Md** q = &g_0153d208_.m_40; while (*q && p != *q) q = &(*q)->m_56; if (p == *q) *q = p->m_56;','for (Md** q = &g_0153d208_.m_40; ; q = &(*q)->m_56) { if (p == *q) { *q = p->m_56; break; } if (!*q) break; }','for (Md** q = &g_0153d208_.m_40; *q; q = &(*q)->m_56) { if (p == *q) { *q = p->m_56; break; } }'):
 for dt in ('extern "C" int fn_00c5eb48(void*);\n','extern "C" void fn_00c5eb48(void*);\n'):
  O.append((h+dt,'fn_00c5eb48(p); stub_00ac8030(); void* l = (void*)ld(&g_0153d208_.m_0); fn_00adfe40(l); %s fn_00adfd88(l);'%lp))
A('00ac8dd8','Md* p','P2Md',O,'void',900)
O=[]
h=AT+GG+stub('void','stub_00ac8030','')+stub('void','stub_00ac7fc0','Md*, u32*, const char***')+'extern "C" int fn_00ac7e60(const char*, const char*);\n'
for lp in ('for (Md* m = g_0153d208_.m_40; m && !r; m = m->m_56) { u32 n = 0; const char** v = 0; stub_00ac7fc0(m, &n, &v); for (u32 i = 0; i < n; i++) { if (v[i] && !fn_00ac7e60(v[i], s)) { r = m; break; } } }','for (Md* m = g_0153d208_.m_40; m; m = m->m_56) { u32 n = 0; const char** v = 0; stub_00ac7fc0(m, &n, &v); for (u32 i = 0; i < n; i++) { if (v[i] && !fn_00ac7e60(v[i], s)) { r = m; goto e; } } } e:'):
 for od in ('u32 n = 0; const char** v = 0;','const char** v = 0; u32 n = 0;','u32 n; const char** v; v = 0; n = 0;'):
  O.append((h,'Md* r = 0; if (s) { stub_00ac8030(); void* l = (void*)ld(&g_0153d208_.m_0); fn_00adfe40(l); %s fn_00adfd88(l); } return r;'%lp.replace('u32 n = 0; const char** v = 0;',od)))
A('00ac8bac','const char* s','PKc',O,'Md*',900)
AL='struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;\n'
h=AL+'struct Nd { Nd* m_0; char z[124]; void* m_128; }; struct Lc { char z[300]; }; struct Da { char z[152]; char m_152[164]; Nd* m_316; char y[216]; char m_536[40]; Lc m_576[8]; }; extern "C" { void fn_00adeb80(void*); void fn_00adead4(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void* fn_00bc80a0(void*, int, u32); }\n'
O=[]
for lp in ('for (Nd* e = p->m_316; e; e = e->m_0) { if (e->m_128) g_0141c5d8_.m_8->v4(e->m_128, 0x10610200, 0, 0); e->m_128 = 0; }',):
 O.append((h,'fn_00adeb80(p->m_152); %s fn_00adfe40(p->m_536); fn_00bc80a0(p->m_576, 0, 2400); fn_00adfd88(p->m_536); fn_00adead4(p->m_152);'%lp))
A('00ac0860','Da* p','P2Da',O,'void',900)
O=[]
h='struct Ov { char z[16]; u16 m_16, m_18; char m_20[256]; char m_276[256]; }; extern "C" { int fn_00bcdd80(const char*, const char*, u32); void fn_00ac85a8(const char*, char*); }\n'+stub('void','stub_00ac7a50','char*, const char*, int')
for t in ('char b[256]; int n = q->m_16; if (n && fn_00bcdd80(s, q->m_20, n)) return 0; if (s[n] != 47 && s[n] != 0) return 0; stub_00ac7a50(b, q->m_276, 256); stub_00ac7a50(b + q->m_18, s + q->m_16, 256 - q->m_18); fn_00ac85a8(b, o); return 1;',):
 O.append((h,t)); O.append((h,t.replace('int n','u32 n'))); O.append((h,t.replace('n && ','q->m_16 != 0 && ')));O.append((h,'int n = 0; '+t.replace('int n = q->m_16; if (n && ','if (q->m_16 && ').replace(' if (s[n]',' n = q->m_16; if (s[n]')))
 O.append((h,'int n = 0; '+t.replace('int n = q->m_16; if (n && fn_00bcdd80(s, q->m_20, n)) return 0;','if (q->m_16) { n = q->m_16; if (fn_00bcdd80(s, q->m_20, n)) return 0; }')))
A('00acafd0','const char* s, const Ov* q, char* o','PKcPK2OvPc',O,'int',900)
