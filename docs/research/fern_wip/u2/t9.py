exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
T7=open(S+'/u2/t7.py').read(); T8=open(S+'/u2/t8.py').read()
for a,s1,s2,x,y in (('00ab5ce4','stub_00ab57b0','stub_00ab556c','"="','"\\t "'),('00aa59b8','stub_00aa5934','stub_00aa56f0','"="','"\\t "')):
  H='extern "C" { int fn_00bc97a0(const char*, const char*); char* fn_00bc87a0(char*, const char*); }\n'+stub('const char*',s1,'const char*, char*')+stub('const char*',s2,'const char*, char*, const char*, const char*')
  O=[]
  O+=['char b[1024]; if (&s) { const char* p = &s; for (;;) { char c[1024]; p = %s(p, b); if (!*p && !b[0]) break; const char* v = %s(b, c, %s, %s); if (fn_00bc97a0(c, k) == 0) { fn_00bc87a0(o, v); return 1; } } } return 0;'%(s1,s2,x,y)]
  O+=['if (&s) { const char* p = &s; for (;;) { char b[1024]; char c[1024]; p = %s(p, b); if (!*p && !b[0]) break; const char* v = %s(b, c, %s, %s); if (fn_00bc97a0(c, k) == 0) { fn_00bc87a0(o, v); return 1; } } } return 0;'%(s1,s2,x,y)]
  O+=['char b[1024]; char c[1024]; if (&s) { const char* p = &s; for (;;) { p = %s(p, b); if (!*p && !b[0]) break; const char* v = %s(b, &c[0], %s, %s); if (fn_00bc97a0(&c[0], k) == 0) { fn_00bc87a0(o, v); return 1; } } } return 0;'%(s1,s2,x,y)]
  O+=['struct { char b[1024]; char c[1024]; } t; if (&s) { const char* p = &s; for (;;) { p = %s(p, t.b); if (!*p && !t.b[0]) break; const char* v = %s(t.b, t.c, %s, %s); if (fn_00bc97a0(t.c, k) == 0) { fn_00bc87a0(o, v); return 1; } } } return 0;'%(s1,s2,x,y)]
  O+=['char b[2][1024]; if (&s) { const char* p = &s; for (;;) { p = %s(p, b[0]); if (!*p && !b[0][0]) break; const char* v = %s(b[0], b[1], %s, %s); if (fn_00bc97a0(b[1], k) == 0) { fn_00bc87a0(o, v); return 1; } } } return 0;'%(s1,s2,x,y)]
  E(a,'const char& s, const char* k, char* o','RKcPS_Pc',O,'int')
  H+='static inline const char* t2(const char* b, char* c) { return %s(b, c, %s, %s); }\n'%(s2,x,y)
  E(a,'const char& s, const char* k, char* o','RKcPS_Pc',['char b[1024]; char c[1024]; if (&s) { const char* p = &s; for (;;) { p = %s(p, b); if (!*p && !b[0]) break; const char* v = t2(b, c); if (fn_00bc97a0(c, k) == 0) { fn_00bc87a0(o, v); return 1; } } } return 0;'%s1],'int')
for a,s2 in (('00aa5934','stub_00aa56f0'),('00ab57b0','stub_00ab556c')):
  H=stub('const char*',s2,'const char*, char*, const char*, const char*')
  H+='static inline const char* t2(const char* b, char* c, const char* d, const char* e) { return %s(b, c, d, e); }\nstatic inline const char* t3(const char* b, char* c, const char* d, const char* e) { do { b = %s(b, c, d, e); } while (*b && !*c); return b; }\nstatic inline const char* t4(const char* b, char& c, const char* d, const char* e) { return %s(b, &c, d, e); }\nextern const char d_[]; extern const char e_[];\n'.replace('%s',s2)
  Y=', ";\\n", "\\r\\t "'
  E(a,'const char* s, char* o','PKcPc',['do { s = t2(s, o%s); } while (*s && !*o); return s;'%Y,'return t3(s, o%s);'%Y,'do { s = t4(s, *o%s); } while (*s && !*o); return s;'%Y,'const char* p = s; char* q = o; do { p = %s(p, q%s); } while (*p && !*o); return p;'%(s2,Y),'char* q = o; for (;;) { s = %s(s, q, (const char*)(u32)";\\n", (const char*)(u32)"\\r\\t "); if (!*s || *o) break; } return s;'%s2],'const char*')
exec(T8[T8.index("H='struct Cv") if "H='struct Cv" in T8 else 0:1] or '')
i=T7.index("H='struct Cv { int z[8]"); exec(T7[i:T7.index("E('00ab0ecc'",i)]); H=H.replace('int z[8]','int z4[4]; long long z8[2]')
E('00ab0ecc','int a, int b, int c, int d, Rq* q','iiiiP2Rq',['Cv s; Cv* p = &s; long long r = -1; if (fn_00aac920(p, "sgs-file-rsema")) { fn_00aae8bc(p); stub_00ab0d38(p, a, b, c, d, q, fn_00ab0aa4); fn_00aac6b4(p); fn_00aac898(p); r = s.z8[0]; } return r;'],'long long')
i=T7.index("g=open(S+'/gm/u2_00ab2ea0"); exec(T7[i:T7.index("for a,sg,mg,n,k in",i)]); H=H.replace(ZR,'static inline void zr(u64* p) { p[2] = 0; p[4] = 0; p[0] = 0; p[1] = 0; p[3] = 0; }'); H0=H
for z in itertools.permutations((0,1,3)):
 for q0 in ((2,4),(4,2)):
  pass
for a,sg,mg,n,k in (('00ab1b70','void* p, char* o, int n','PvPci','n','9'),('00ab1c5c','void* p, char* o','PvPc','544','8')):
  O=[]
  for d in ('Rq t; char b[512]; char* c = b; *c = 0;','Rq t; union { char b[512]; char c0[1]; }; char* c = &c0[0]; *c = 0;','Rq t; char b[512]; char& e = b[0]; e = 0; char* c = &e;','Rq t; struct { char b[512]; } bb; char* b = bb.b; char* c = bb.b; *c = 0;'):
   for u in ('q->m_16 = b;','q->m_16 = c;'):
    O.append('int a, h; %s int r = stub_00ab18e4(p, &a, &h, c); if (r >= 0) { Rq* q = &t; zr((u64*)q); %s q->m_20 = o; q->m_32 = %s; q->m_36 = !(fn_00aaa6c8() & 0x20000); q->m_37 = 0; r = fn_00ab0ecc(h, a, 1, %s, q); } return r;'%(d,u,n,k))
  H=H0+'extern "C" char* strcpy(char*, const char*); extern "C" void* memset(void*, int, unsigned long);\n'
  O+=[O[0].replace('char* c = b; *c = 0;',z).replace('&h, c)','&h, b)') for z in ('__builtin_strcpy(b, "");','__builtin_memset(b, 0, 1);','b[0] = 0;')]
  E(a,sg,mg,O,'int')
