zz=open(__import__('os').environ['S']+'/u2/n7.py').read(); exec(zz[:zz.index("# 410f8")]); s=zz[zz.index("# 41c68"):zz.index("# 437ac")]
exec(s.split("O=[]\n")[0])
gd='extern "C" { extern Bk g_015346b8_; }\n'
O=[]
h='struct Fd { char z[48]; void* m_48; };'+gb+gd+U('00a41c5c','u32, u32, u32'); h=h.replace('int* m_16','u32* m_16').replace('(*m_0)(int','(*m_0)(u32')
T=' G.m_16[n] = k + 1; u32 r = stub_00a41c5c(k, n, a); if (r) return r; *o = k; if (G.m_0) G.m_0(k, n); return r;'
for b in ('if (!G.m_16) return 5; u32 k = G.m_16[n]; u32 l = G.m_24; if (k > l) return 1003;','u32 k, l; if (!G.m_16) return 5; k = G.m_16[n]; l = G.m_24; if (k > l) return 1003;','u32 l, k; if (!G.m_16) return 5; k = G.m_16[n]; l = G.m_24; if (k > l) return 1003;','if (!G.m_16) return 5; u32* p = &G.m_16[n]; u32 k = *p; u32 l = G.m_24; if (l < k) return 1003;','if (!G.m_16) return 5; if (G.m_16[n] > G.m_24) return 1003; u32 k = G.m_16[n];','if (!G.m_16) return 5; if (G.m_16[n] > G.m_24) return 1003; u32 k = G.m_16[n]++;'): O.append((h,(b+(T if '++' not in b else T.replace(' G.m_16[n] = k + 1;',''))).replace('G.','g_015346b8_.')))
A('00a41c68','u32* o, u32 n, u32 a','Pjjj',O,'u32',1200)
O=[]
gb2=gb.replace('void* m_12;','int* m_12;').replace('void* m_28;','int* m_28;').replace('void* m_40;','int* m_40;')
F=lambda x:'if (%s) fn_00a3fc2c((void**)&%s); '%(x,x)
b1='if (!G.m_36) return 1000; if (--G.m_36 == 0) { if (G.m_32) { for (int i = 0; i < 256; i++) { %s } %s } %s%s%s%s G.m_8 = 0; } return 0;'%(F('G.m_32[i].m_48'),F('G.m_32')[len('if (G.m_32) '):],F('G.m_16'),F('G.m_12'),F('G.m_40'),F('G.m_28'))
O=[('struct Fd { char z[48]; void* m_48; };'+gb2+X('int','00a3fc2c','void**')+d,b1.replace('G.','g_015346b8_.')) for d in ('extern "C" Bk g_015346b8_ = {0};\n','extern "C" { extern Bk g_015346b8_; }\n')]
A('00a42198','','v',O,'u32',1200)
h=h0='struct Fd { char z[48]; void* m_48; }; void fn_x();'+gb2.replace('void (*m_0)(int, u32)','void* m_0')
O=[]
for d in ('extern "C" Bk g_015346b8_ = {0};\n','extern "C" { extern Bk g_015346b8_; }\n'):
 h=h0+d+X('u32','00a40024','void**, u32')+X('void','00a4322c','')+U('00a41c5c','int, int, void (*)()')
 b='if (n > 256 || k > 256) return 2; if (g.m_8 == 1) { g.m_36++; return 0; } g.m_24 = n; g.m_20 = k; g.m_44 = a; g.m_72 = b; u32 r = F(&g.m_16, k * 4); if (r) return r; u32 m = n * k; u32 e = F(&g.m_12, m * 16); if (e) return e; e = F(&g.m_40, g.m_44 * 3); if (e) return e; e = F(&g.m_28, m * 4); if (e) return e; g.m_8 = 1; g.m_36++; e = stub_00a41c5c(2, 0, fn_00a4322c); if (e) return e; g.m_48 = r; return r;'
 for bb in (b,b.replace('g.m_24 = n; g.m_20 = k;','g.m_20 = k; g.m_24 = n;')): O.append((h,bb.replace('F(&g','fn_00a40024((void**)&g').replace('g.','g_015346b8_.')))
A('00a43094','u32 a, u32 n, u32 k, void* b','jjjPv',O,'u32',900)
# 488c0
h='struct Pt { u32 m_0; union { int m_4; u8 m_4b[4]; }; }; extern "C" { char* strncpy(char*, const char*, unsigned int); int sprintf(char*, const char*, ...); extern const char g_01201b80_[]; void fn_00a3f318(u32, char*, u32); }\n'
O=[]
for d in ('fn_00a3f318(a, o, n)','stub_00a3f318(a, o, n)'):
 for cc in ('case 4: case 5: case 6: case 7: { a = 0; ((u8*)&a)[0] = p->m_4b[0]; ((u8*)&a)[1] = p->m_4b[1]; ((u8*)&a)[2] = p->m_4b[2]; ((u8*)&a)[3] = p->m_4b[3]; %s; return; }'%d,):
  for ex in ('o[n - 1] = 0;',):
   O.append((h+stub('void','stub_00a3f318','u32, char*, u32'),'u32 a = 0; switch (p->m_0) { case 0: strncpy(o, (const char*)&p->m_4, n); %s break; case 1: case 2: case 3: sprintf(o, g_01201b80_, p->m_4); break; %s case 8: strncpy(o, "NAT Address", n); %s break; case 9: a = 0; %s break; default: strncpy(o, "ERROR", n); %s }'%(ex,cc,ex,cc.split('a = 0; ')[1].replace(' return; }',''),ex)))
A('00a488c0','const Pt* p, char* o, u32 n','PK2PtPcj',O,'void',1200)
