exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
T7=open(S+'/u2/t7.py').read()
def seg(a,b,T=None): T=T or T7; return T[T.index(a):T.index(b,T.index(a))]
exec(seg("H='struct Ee","E('00aaec08'"))
B=B.replace('q.m_28 <= e->m_12','e->m_12 >= q.m_28')
O=[x+y for x in ('if (!&q || i < 0 || q.m_4 <= i) return 0; ',) for y in ()]
E('00aaec08','Qq& q, int i','R2Qqi',[B%'!&q ||'],'void*'); H=H.replace('volatile int m_28','int m_28').replace('int m_0, m_4, m_8, m_12;','int m_0, m_4, m_8; volatile int m_12;'); E('00aaec08','Qq& q, int i','R2Qqi',[B%'!&q ||'],'void*')
exec(seg("H='struct Dx","H0=H;")); H0=H
H=H0.replace('void* fn_00aabb8c(int, const char*);','')+stub('void*','stub_00aabb8c','int, const char*')+stub('void','stub_00aac0d0','int')
E('00aac1c4','u32 i','j',['if (i > 15 || !stub_00aabb8c(i, 0)) return; stub_00aac0d0(i); Gx* g = &g_0153abe0_; memset(&g->m_8[i], 0, 600); g->m_8[i].m_0 = -1; g->m_9608[i] = 0;','if (i <= 15 && stub_00aabb8c(i, 0)) { stub_00aac0d0(i); Gx* g = &g_0153abe0_; memset(&g->m_8[i], 0, 600); g->m_8[i].m_0 = -1; g->m_9608[i] = 0; }','if (i <= 15) { if (!stub_00aabb8c(i, 0)) return; stub_00aac0d0(i); Gx* g = &g_0153abe0_; memset(&g->m_8[i], 0, 600); g->m_8[i].m_0 = -1; g->m_9608[i] = 0; }'])
H=H0+stub('void','stub_00aac4b0','int, const char*')+'extern "C" void fn_00aabc3c(int, const char*);\n'
E('00aac5b8','int d, const char* s','iPKc',['if (fn_00aabb8c(d, "SetDevicePrefDir")) { char b[%d]; char* o = b; %s *o = 0; fn_00aabc3c(d, b); stub_00aac4b0(d, s); }'%(n,q) for n in (512,) for q in ("char c = *s; if (c == '/') { *o++ = c; s++; } while (*s && *s != '/') *o++ = *s++;","if (*s == '/') { *o++ = '/'; s++; } while (*s && *s != '/') *o++ = *s++;","if (*s == '/') { *o = *s; s++; o++; } while (*s && *s != '/') { *o = *s; o++; s++; }","int c = *s; if (c == '/') { *o++ = c; s++; } while (*s && *s != '/') *o++ = *s++;","if (*s == '/') { *o++ = *s; s++; } while (*s != 0 && *s != '/') { *o++ = *s; s++; }")])
H='typedef long long s64; struct Dy; struct Rq { u8 m_0, m_1, m_2, m_3; int z[9]; }; typedef s64 (*Pf)(Dy*, int, Rq*); struct Dy { char z[540]; Pf m_540[15]; }; extern "C" Dy* fn_00aabb8c(int, const char*);\n'
E('00aabf70','int id, u32 op, Rq* q','ijP2Rq',['Dy* d = fn_00aabb8c(id, "CallDeviceProc"); if (!d || op > 14) return -1; Rq t; if (!q) { __builtin_memset(&t, 0, 40); q = &t; t.m_0 = id; t.m_3 = op; } if (!d->m_540[op]) return 0; return d->m_540[op](d, op, q);'],'s64')
H=E0+'extern "C" { int fn_00a94ce8(int, const char*, int*, int*, int*); int fn_00a95e00(const char*, int*, int*, int*, int*); }\n'+stub('int','stub_00aa924c','int, int')
L=LOG('sgxconf.c',742,'unknown config name (%s)\\n','n')
H2=H; H+='static inline int gc(int* i, const char* n, int* t, int* a, int* b) { return *i >= 0 ? fn_00a94ce8(*i, n, t, a, b) : fn_00a95e00(n, i, t, a, b); } static inline int gd(int& i, const char* n, int* t, int* a, int* b) { if (i < 0) return fn_00a95e00(n, &i, t, a, b); return fn_00a94ce8(i, n, t, a, b); } static inline int ge(int& i, const char* n, int* t, int* a, int* b) { if (i >= 0) return fn_00a94ce8(i, n, t, a, b); return fn_00a95e00(n, &i, t, a, b); }\n'
E('00aa9580','int id, const char* n','iPKc',['int t, a, b; if (%s && t == 18) return stub_00aa924c(id, a); %s return 0;'%(q,L) for q in ('gc(&id, n, &t, &a, &b)','gd(id, n, &t, &a, &b)','ge(id, n, &t, &a, &b)','(id < 0 ? fn_00a95e00(n, &id, &t, &a, &b) : fn_00a94ce8(id, n, &t, &a, &b))')],'int')
exec(seg("H='struct Cv { int z[8]","E('00ab0ecc'")); H=H.replace('int z[8]','u32 z[8]')
E('00ab0ecc','int a, int b, int c, int d, Rq* q','iiiiP2Rq',['Cv s; Cv* p = &s; long long r = -1; if (fn_00aac920(p, "sgs-file-rsema")) { fn_00aae8bc(p); stub_00ab0d38(p, a, b, c, d, q, fn_00ab0aa4); fn_00aac6b4(p); fn_00aac898(p); r = p->z[4]; } return r;'],'long long')
exec(seg("g=open(S+'/gm/u2_00ab2ea0","for a,sg,mg,n,k in")); H+='static inline int op(void* p, int* a, int* h, char* b) { *b = 0; return stub_00ab18e4(p, a, h, b); }\n'; H0=H
for a,sg,mg,n,k in (('00ab1b70','void* p, char* o, int n','PvPci','n','9'),('00ab1c5c','void* p, char* o','PvPc','544','8')):
  O=[]
  for z in itertools.permutations(range(5)):
    H=H0.replace(ZR,'static inline void zr(u64* p) { '+' '.join('p[%d] = 0;'%i for i in z)+' }')
    O.append(H+'int f(%s) { int a, h; Rq t; char b[512]; int r = op(p, &a, &h, b); if (r >= 0) { Rq* q = &t; zr((u64*)q); t.m_16 = b; t.m_20 = o; t.m_32 = %s; t.m_36 = !(fn_00aaa6c8() & 0x20000); t.m_37 = 0; r = fn_00ab0ecc(h, a, 1, %s, q); } return r; }\n// as ._Z1f%s %s\n'%(sg,n,k,mg,a))
  go(a,O)
for a,s1,s2,x,y in (('00ab5ce4','stub_00ab57b0','stub_00ab556c','"="','"\\t "'),('00aa59b8','stub_00aa5934','stub_00aa56f0','"="','"\\t "')):
  H='extern "C" { int fn_00bc97a0(const char*, const char*); char* fn_00bc87a0(char*, const char*); }\n'+stub('const char*',s1,'const char*, char*')+stub('const char*',s2,'const char*, char*, const char*, const char*')
  H+='static inline int cm(char* b, char* c, const char* k, char* o) { const char* v = %s(b, c, %s, %s); if (fn_00bc97a0(c, k)) return 0; fn_00bc87a0(o, v); return 1; }\n'%(s2,x,y)
  E(a,'const char& s, const char* k, char* o','RKcPS_Pc',['char b[1024]; char c[1024]; if (&s) for (const char* p = &s; (p = %s(p, b)), *p || b[0];) if (cm(b, c, k, o)) return 1; return 0;'%s1,'char b[1024]; char c[1024]; const char* p = &s; if (!&s) return 0; for (;;) { p = %s(p, b); if (!*p && !b[0]) return 0; char* w = c; const char* v = %s(b, w, %s, %s); if (fn_00bc97a0(w, k) == 0) { fn_00bc87a0(o, v); return 1; } }'%(s1,s2,x,y)],'int')
# derive
g=open(S+'/gm/u2_00ab5df0.cpp').read(); go('00aa5bb0',[g.replace('fn_00ab5ce4','stub_00aa59b8').replace('int stub_00aa59b8(int, const char*, char*);','').replace('extern int g_0141c3d0_[];','extern int g_0141b690_[];\n'+stub('int','stub_00aa59b8','int, const char*, char*')).replace('g_0141c3d0_','g_0141b690_').replace('fn_00ab5b60','fn_00aa5b28').replace('sgsfile : %s','{} %s'.format('')).replace('00ab5df0','00aa5bb0')])
g=open(S+'/gm/u2_00ab5b60.cpp').read(); print(g[-900:])
