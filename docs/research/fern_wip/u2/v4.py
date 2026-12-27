exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
V3=open(S+'/u2/v3.py').read(); 
V1=open(S+'/u2/v1.py').read(); AS=V1[V1.index("AS='")+4:V1.index("\\n'\n",V1.index("AS='"))]+'\n'
i=V3.index("LK='"); exec(V3[i:V3.index("E('00ac0614'")])
H=H.replace('volatile int m_124','At m_124').replace('struct Nn','struct At { volatile int v; }; static inline int ra(const At* a) { int v = a->v; __asm__ volatile ("isync" : : : "memory"); return v; }\nstruct Nn',1)
B='fn_00adecdc(&p->m_152); Nn* s; for (s = p->m_316; s; s = s->m_0) if (strcmp(s->m_140, n) == 0) break; '
E('00ac0614','Pp* p, const char* n','P2PpPKc',[B+'int r; if (__builtin_expect(s != 0, 0)) r = ra(&s->m_124); else r = 0; fn_00adec30(&p->m_152); return r;',B+'int r = 0; if (__builtin_expect(s != 0, 0)) r = ra(&s->m_124); fn_00adec30(&p->m_152); return r;',B+'int r = __builtin_expect(s != 0, 0) ? ra(&s->m_124) : 0; fn_00adec30(&p->m_152); return r;',
 'Mx* m = &p->m_152; '+B.replace('&p->m_152','m')+'int r; if (__builtin_expect(s != 0, 0)) r = ra(&s->m_124); else r = 0; fn_00adec30(m); return r;'],'int')
H='struct Oo { int z; }; struct Tt { Oo* m[2]; };\n'+stub('void','stub_00ac0a48','void*, Oo*, void*')
E('00ac0b88','void* p, Tt* s, void* c','PvP2TtS_',['for (int i = 0; i < 2; i++) { stub_00ac0a48(p, s->m[i], c); s->m[i] = 0; }','Oo** q = s->m; for (int i = 0; i < 2; i++, q++) { stub_00ac0a48(p, *q, c); *q = 0; }','Oo** q = s->m; stub_00ac0a48(p, *q, c); *q++ = 0; stub_00ac0a48(p, *q, c); *q = 0;','Oo** q = s->m; Oo** r = q; stub_00ac0a48(p, *r, c); s->m[0] = 0; r++; stub_00ac0a48(p, *r, c); *r = 0;'])
H=LK+'struct E3 { int z[3]; int m_12; int y; int m_20, m_24, m_28; }; struct P2 { char z[328]; Mx m_328; char m_368[16]; E3 m_384[3]; };\nstatic inline void se(E3* e) { e->m_20 = 1; e->m_24 = 0; }\n'
O=[]
for u in ('se(&p->m_384[i]);','E3* e = &p->m_384[i]; e->m_20 = 1; e->m_24 = 0;'):
  O+=['if (!id) return; fn_00adfe40(&p->m_328); for (int i = 0; i < 3; i++) if (p->m_384[i].m_12 == id) { %s fn_00adfc28((Mx*)p->m_368); break; } fn_00adfd88(&p->m_328);'%u,'if (!id) return; Mx* m = &p->m_328; fn_00adfe40(m); for (int i = 0; i < 3; i++) if (p->m_384[i].m_12 == id) { %s fn_00adfc28((Mx*)p->m_368); fn_00adfd88(m); return; } fn_00adfd88(m);'%u]
E('00ac0c04','P2* p, int id','P2P2i',O)
H=AS+'extern "C" int fn_00bcdd80(const char*, const char*, u32);\nstruct Pp { char z[248]; int m_248; const char* m_252[8]; u32 m_284[8]; };\n'
E('00ac0178','Pp* p, const char* s','P2PpPKc',['u32 n = strlen(s); int k = p->m_248; for (int i = 0; %s; i++) { u32 l = p->m_284[i]; %s }'%(c,b) for c in ('i != k','k != i','i < k') for b in ('if (n > l && fn_00bcdd80(p->m_252[i], s + (n - l), l) == 0) { n -= l; break; } } return n;{','u32 d = n - l; if (n > l) { if (fn_00bcdd80(p->m_252[i], s + d, l) == 0) { n = d; break; } } } return n;{','if (n > l) { u32 d = n - l; if (!fn_00bcdd80(p->m_252[i], s + d, l)) return d; } } return n;{','const char* q = p->m_252[i]; u32 d = n - l; const char* e = s + d; if (n > l && !fn_00bcdd80(q, e, l)) { n = d; break; } } return n;{')],'u32')
H=AS+'extern "C" int fn_00bcdd80(const char*, const char*, u32);\n'
E('00ac78c0','const char* h, const char* s, u32 n','PKcS0_j',['u32 l = strlen(s); char c = *s; if (__builtin_expect(!c, 0)) return h; const char* q = h; while (l < n) { char d = *q; n--; if (__builtin_expect(!d, 0)) break; if (__builtin_expect(c == d, 0) && fn_00bcdd80(q, s, l) == 0) return q; q++; } return 0;','u32 l = strlen(s); const char c = *s; if (__builtin_expect(c == 0, 0)) return h; for (; l < n; h++) { char d = *h; n--; if (__builtin_expect(d == 0, 0)) return 0; if (__builtin_expect(c == d, 0)) if (fn_00bcdd80(h, s, l) == 0) return h; } return 0;'],'const char*')
i=V3.index("H=LK+'struct Nq"); exec(V3[i:V3.index("E('00aca384'",i) if 0 else V3.index("\nH='typedef unsigned long long u64; struct S80",i)].replace('extern Gl g_0153d208_','Gl g_0153d208_'))
H=re.sub('Pp','Pp','struct S80 { void *m_0, *m_4, *m_8; int p; u64 m_16; int m_24; S80() : @1 { } }; struct S2 { void *m_0, *m_4; S2() : m_0(0), m_4(0) { } }; struct Pq { char z[48]; void* m_48; S2 m_52; int y[3]; S2 m_72; S80 m_80; char x[40]; int m_152; char w[60]; int m_216; u32 m_220, m_224; Pq(void* a); };\n')
H0=H; Os=[]
for a in ('00aca384','00aca484'):
 Os=[]
 for x in ('m_8(0), m_24(0)','m_0(0), m_4(0), m_8(0), m_16(0), m_24(0)','m_8(0), m_16(0), m_24(0)'):
  for y in ('m_80.m_0 = 0; m_52.m_0 = a; m_80.m_4 = 0; m_80.m_16 = 0; m_152 = 0;','m_52.m_0 = a; m_80.m_0 = 0; m_80.m_4 = 0; m_80.m_16 = 0; m_152 = 0;','m_152 = 0; m_52.m_0 = a;'):
   Os.append('#include "wkc2.h"\n'.replace('#include "wkc2.h"\n','')+H0.replace('@1',x)+'Pq::Pq(void* a) : m_48(0), m_216(0), m_220(0x46494f53), m_224(0x6f626a20) { '+y+' }\n// as ._ZN2PqC1EPv %s\n'%a)
 go(a,Os)
i=V3.index("H='typedef long long s64; struct Th"); exec(V3[i:V3.index("\nE('00ab6a40'")].split('\nH=')[0].replace('s64 v; int','s64 v = 0; int'))
H='extern const unsigned short* g_01435078_[]; extern "C" int fn_00bcb570(const char*, char**, int);\n'
O=[]
for t in ('const u8* q = (const u8*)s; if (q[0] == 48 && q[1] == 120) {','if (*(const u8*)s == 48 && ((const u8*)s)[1] == 120) {'):
 for q in ('u32 v = 0; for (char c = *s; c; c = *++s) { int k = g_01435078_[0][c]; if (k & 1) { if (k & 32) v = v * 16 + c - 48; else v = v * 16 + (k & 16 ? c - 32 : c) - 55; } } return v; }','u32 v = 0; for (int c = *s; c; c = *++s) { u32 k = g_01435078_[0][c]; if (k & 1) { v *= 16; if (k & 32) v = v + c - 48; else { int d = c; if (k & 16) d = c - 32; v = v + d - 55; } } } return v; }','u32 v = 0; const unsigned short* t = g_01435078_[0]; for (int c = *s; c; c = *++s) { if (t[c] & 1) { if (t[c] & 32) v = v * 16 + c - 48; else v = v * 16 + (t[c] & 16 ? c - 32 : c) - 55; } } return v; }'):
  O.append(t+q+' return fn_00bcb570(s, 0, 10);')
E('00ab6a40','const char* s','PKc',O,'u32')
