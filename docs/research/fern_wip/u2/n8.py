zz=open(__import__('os').environ['S']+'/u2/n7.py').read(); exec(zz[:zz.index("# 410f8")]); s=zz[zz.index("# 41c68"):zz.index("# 437ac")]
exec(s.split("O=[]\n")[0])
# 41c68
gd='extern "C" { extern Bk g_015346b8_; }\n'
O=[]
for at in ('int','u32'):
 for nt in ('u32','int'):
  h='struct Fd { char z[48]; void* m_48; };'+gb.replace('m_20, m_24','m_20; %s m_24'%nt)+gd+U('00a41c5c','u32, u32, u32'); h=h.replace('int* m_16','%s* m_16'%at).replace('(*m_0)(int','(*m_0)(u32')
  for b in ('if (!G.m_16) return 5; AT k = G.m_16[n]; if (G.m_24 < (u32)k) return 1003; G.m_16[n] = k + 1; u32 r = stub_00a41c5c(k, n, a); if (r) return r; *o = k; if (G.m_0) G.m_0(k, n); return r;','if (!G.m_16) return 5; AT k = G.m_16[n]; if (!((u32)G.m_24 >= (u32)k)) return 1003; G.m_16[n] = k + 1; u32 r = stub_00a41c5c(k, n, a); if (r) return r; *o = k; if (G.m_0) G.m_0(k, n); return r;','if (!G.m_16) return 5; u32 l = G.m_24; AT k = G.m_16[n]; if ((u32)k > l) return 1003; G.m_16[n] = k + 1; u32 r = stub_00a41c5c(k, n, a); if (r) return r; *o = k; if (G.m_0) G.m_0(k, n); return r;'):
   O.append((h,b.replace('G.','g_015346b8_.').replace('AT',at)))
A('00a41c68','u32* o, u32 n, u32 a','Pjjj',O,'u32',1200)
O=[]
F=lambda x:'if (%s) fn_00a3fc2c(&%s); '%(x,x)
P1=lambda F:'if (!G.m_36) return 1000; if (--G.m_36 == 0) { if (G.m_32) { for (int i = 0; i < 256; i++) { %s } %s } %s%s%s%s G.m_8 = 0; } return 0;'%(F('G.m_32[i].m_48'),F('G.m_32')[len('if (G.m_32) '):] if F('X')[:2]=='if' else F('G.m_32'),F('G.m_16'),F('G.m_12'),F('G.m_40'),F('G.m_28'))
h0='struct Fd { char z[48]; void* m_48; };'+gb+X('int','00a3fc2c','void**')
fr='static inline void fr(void** p) { if (*p) fn_00a3fc2c(p); }\n'
b1=P1(F); b2=P1(lambda x:'fr((void**)&%s); '%x)
b1=b1.replace('(&G','((void**)&G')
for d in ('extern "C" { extern Bk g_015346b8_; }\n','extern "C" Bk g_015346b8_ = {0};\n','extern "C" Bk g_015346b8_ = {0, 1};\n','extern "C" Bk g_015346b8_;\nextern "C" Bk g_015346b8_;\n','extern "C" Bk* const pg_;\n'):
 for b in (b1,b2): O.append((h0+fr+d.replace('extern "C" Bk g_015346b8_;\nextern "C" Bk g_015346b8_;','Bk g_015346b8_;'),b.replace('G.','g_015346b8_.')))
O=[(a.replace('extern "C" Bk* const pg_;','extern "C" { extern Bk g_015346b8_; }')+'static inline Bk* gp() { return (Bk*)(u32)&g_015346b8_; }\n' if 'pg_' in a else a, b.replace('g_015346b8_.','gp()->') if 'pg_' in a else b) for a,b in O]
O+=[(O[0][0],'Bk* g = (Bk*)(u32)&g_015346b8_; '+b1.replace('G.','g->')),(O[0][0],'u32 g = (u32)&g_015346b8_; '+b1.replace('G.','((Bk*)g)->'))]
A('00a42198','','v',O,'u32',1200)
h='struct T16 { int v[4]; }; struct Rr { int m_0, m_4, m_8, m_12; int m_16[4]; int m_32[2]; char m_40[72]; char m_112[32]; int m_144; };\n'
h1=h+X('int','00a4163c','void*, int*').replace('extern "C" int fn_','extern "C" int fn_')
hh_=h+U('00a4163c','void*, int*','int')+U('00a4635c','void*, int*')+U('00a46304','void*, int*')+U('00a41278','void*, char*, int','int')
B='stub_00a4163c(b, &r->m_0); stub_00a4163c(b, &r->m_4); stub_00a4163c(b, &r->m_8); stub_00a4163c(b, &r->m_12); '
E='stub_00a41278(b, r->m_40, 72); stub_00a41278(b, r->m_112, 32); stub_00a4163c(b, &r->m_144); '
O=[]
for x in ('u32 e = stub_00a4635c(b, r->m_16); if (e) return e; e = stub_00a46304(b, r->m_32); if (e) return e; '+E+'return 0;','u32 e = stub_00a4635c(b, r->m_16); if (e) return e; u32 f = stub_00a46304(b, r->m_32); if (f) { e = f; return e; } '+E+'return e;','u32 e = stub_00a4635c(b, r->m_16); if (e) return e; u32 f = stub_00a46304(b, r->m_32); if (f) return f; '+E+'return f;','u32 e = stub_00a4635c(b, r->m_16); if (!e) { u32 f = stub_00a46304(b, r->m_32); if (!f) { %s } else e = f; } return e;'%E):
  O.append((hh_,B+x)); O.append((hh_.replace('static int __attribute__((noinline)) stub_00a41278','static u32 __attribute__((noinline)) stub_00a41278'),B+x))
A('00a463cc','void* b, Rr* r','PvP2Rr',O,'u32',1200)
