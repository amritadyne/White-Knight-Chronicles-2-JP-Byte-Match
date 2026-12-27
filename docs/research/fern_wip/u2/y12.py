exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
# 00aa85ec option int
t='struct Ct { u16 z; }; extern "C" { extern u16* g_01435078_[]; int fn_00aa82f4(const char*, char*, u32, const char*); int fn_00aa809c(int, char*, int); int fn_00bcb570(const char*, int, int); extern const char g_01205590_[]; }\n'
O=[]
for lp in ('for (char* p = b; *p; p++) if (!(g_01435078_[0][*p] & 32) && *p != 45 && *p != 43 && *p != 46) { if (o) *o = fn_00aa809c(k, b, d); return r; }','char* p = b; while (*p) { if (!(g_01435078_[0][*p] & 32) && *p != 45 && *p != 43 && *p != 46) { if (o) *o = fn_00aa809c(k, b, d); return r; } p++; }','char c; for (char* p = b; (c = *p) != 0; p++) if (!(g_01435078_[0][c] & 32) && c != 45 && c != 43 && c != 46) { if (o) *o = fn_00aa809c(k, b, d); return r; }'):
 for hd in ('if (!b[0]) { if (o) *o = d; return r; }','if (b[0] == 0) { if (o) *o = d; } else {'):
  tl=' if (o) *o = fn_00bcb570(b, 0, 10); return r;' if 'else' not in hd else ' if (o) *o = fn_00bcb570(b, 0, 10); } return r;'
  O.append((t,'char b[32]; char* r = (char*)fn_00aa82f4(s, b, 32, g_01205590_); %s %s%s'%(hd,lp,tl)))
G('00aa85ec','const char* s, int* o, int k, int d','PKcPiii',O,'char*',w=600)
e=EE('filectxt.c',252,"'%sPushContext' context stack overflow\\n",'g_014324b0_[0]').replace('source/sgx/','source/sgsfile/')
e=e.replace('g_0141b690_','g_0141c3d0_').replace('g_0143156c_','g_014324a8_').replace('fn_00aa5d44','fn_00ab5c10')
print(e)
t=DS+'struct Cx { char b[316]; }; struct Tc { int id; Cx* p; int n; int i; }; struct Fs { int z; Tc* m_4; int m_8; int m_12; }; extern "C" { extern Fs g_0153abd0_; int fn_00aacba8(); }\n'
O=[]
for fi in ('Tc* c = 0; int id = fn_00aacba8(); for (int i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == id) { c = &g_0153abd0_.m_4[i]; goto f; } c = &g_0153abd0_.m_4[g_0153abd0_.m_12]; f: ',):
 for bd in ('if (c->n <= c->i + 1) { %s return 0; } c->p[c->i + 1] = c->p[c->i]; c->i++; return 1;'%e,'if (c->i + 1 >= c->n) { %s return 0; } __builtin_memcpy(&c->p[c->i + 1], &c->p[c->i], 316); c->i++; return 1;'%e,'if (c->i + 1 >= c->n) { %s return 0; } Cx* q = &c->p[c->i]; q[1] = q[0]; c->i++; return 1;'%e):
  O.append((t,fi+bd))
  O.append((t+'static inline Tc* cur() { int id = fn_00aacba8(); for (int i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == id) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }\n','Tc* c = cur(); '+bd))
  O.append((t+'static inline Tc* cur() { int id = fn_00aacba8(); Tc* p = g_0153abd0_.m_4; for (int i = 0; i < g_0153abd0_.m_8; i++, p++) if (p->id == id) return p; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }\n','Tc* c = cur(); '+bd))
G('00aa9d34','','v',O,'int',w=600)
def SE(l,m,*a): return EE('fileps3.c',l,m,*a).replace('source/sgx/','source/sgsfile/').replace('g_0141b690_','g_0141c3d0_').replace('g_0143156c_','g_014324a8_').replace('fn_00aa5d44','fn_00ab5c10')
t=DS+'typedef long long s64; struct Th { u32 a, b; s64 m_8; }; extern "C" { Th* fn_00ab5b38(int); int fn_0105af68(s64*, void (*)(), int, int, u32, int, const char*); void fn_00aacd28(); }\n'+stub('void','stub_00aacaf8','Th*')
O=[]
e1=SE(418,"can't allocate thread buffer\\n"); e2=SE(428,'failed to create thread (%s)\\n','nm')
O.append((t,'if (sz <= 0) sz = 16384; Th* h = fn_00ab5b38(16); if (h) { h->a = fn; h->b = arg; h->m_8 = -1; if (fn_0105af68(&h->m_8, fn_00aacd28, (int)h, pr, sz, 1, nm) == 0) return h; %s } else { %s } stub_00aacaf8(h); return 0;'%(e2,e1)))
O.append((t,'if (sz <= 0) sz = 16384; Th* h = fn_00ab5b38(16); if (!h) { %s goto x; } h->a = fn; h->b = arg; h->m_8 = -1; if (fn_0105af68(&h->m_8, fn_00aacd28, (int)h, pr, sz, 1, nm) != 0) { %s goto x; } return h; x: stub_00aacaf8(h); return 0;'%(e1,e2)))
O.append((t.replace('Th* fn_00ab5b38','int fn_00ab5b38'),O[1][1].replace('Th* h = fn','int q = fn').replace('if (!h)','Th* h = (Th*)q; if (!q)').replace('(int)h, pr','q, pr')))
G('00aacbd8','const char* nm, u32 fn, int pr, int sz, u32 arg','PKcjiij',O,'Th*',w=600)
