t=open(__import__('os').environ['S']+'/u2/w7.py').read(); exec(t[:t.index("T8='struct")])
JQ='typedef long long s64; struct Jb { char h[48]; s64 d[10]; }; struct Jq { char z[640]; Jb jobs[128]; int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228; };\n'
H=JQ
O=[]
for e in ('(u16)q->m_20228 | 0x30000','0x30000 | (u16)q->m_20228'):
 for a in ('q->m_20224 += (q->m_20228 + 3) & ~3;','q->m_20224 = q->m_20224 + ((q->m_20228 + 3) & ~3);'):
  for c in ('if (q->m_17024 > 0 && (int)q->jobs[q->m_17024 - 1].d[0] >= 0) q->m_19096 += 3; else q->m_19096 += 2; q->m_17024++;','int n = q->m_17024; if (n > 0 && (int)q->jobs[n - 1].d[0] >= 0) { q->m_17024 = n + 1; q->m_19096 += 3; } else { q->m_17024 = n + 1; q->m_19096 += 2; }','if (q->m_17024 <= 0 || (int)q->jobs[q->m_17024 - 1].d[0] < 0) q->m_19096 += 2; else q->m_19096 += 3; q->m_17024++;'):
   O.append('q->jobs[q->m_17024].d[2] = %s; %s %s'%(e,a,c))
E('00a90180','Jq* q','P2Jq',O)
H=JQ+'extern char g_012ffb80_[]; extern "C" void fn_00a91cf0(void*, int, int, int, int, int, int, int, int);\n'+stub('void','stub_00a90180','void*')
H=H.replace('extern "C" void fn_00a91cf0(','').replace('void*, int, int, int, int, int, int, int, int);','')+stub('void','stub_00a91cf0','void*, int, u32, int, int, int, int, int, int')
O=[]
for sz in ('(9480 + 15) / 16','((u32)g_00002508_ + 15) >> 4'):
 O.append('stub_00a91cf0(q, (int)g_012ffb80_, %s, 0, 0, 0, 0, d, a); q->jobs[q->m_17024].d[8] = b; q->jobs[q->m_17024].d[9] = c; stub_00a90180(q);'%sz)
H+='extern char g_00002508_[];\n'
O=[o.replace('(u32)g_00002508_','(u32)(int)g_00002508_') if 0 else o for o in O]
E('00a921c4','Jq* q, int a, int b, int c, int d','P2Jqiiii',O)
F=LL('g_0141b690_','1',('00aa5d44','g_0143156c_'),'sgx/sgxps3ps3.c',1922,"couldn't append tag slot (%d,%d)\\n",'%s','a')
O=[]
H='struct In { char z[40]; int v[4]; }; struct Gp { char z[80]; u16* m_80; int m_84; char y[88]; In m_176; char x[48]; int m_280, x1, m_288, m_292; }; Gp g_01537780_; extern int g_0141b690_[]; extern void* g_0143156c_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);\n'.replace('void*, const char*, int, const','void*, const char*, int, const')
G='g_01537780_.'
for a in ('G.m_80[G.m_280] = a; G.m_280 = (G.m_280 + 1) % G.m_84; G.m_288++; G.m_176.v[G.m_292]++;','G.m_80[G.m_280] = a; G.m_288++; G.m_280 = (G.m_280 + 1) % G.m_84; G.m_176.v[G.m_292]++;','G.m_288++; G.m_80[G.m_280] = a; G.m_280 = (G.m_280 + 1) % G.m_84; G.m_176.v[G.m_292]++;','int h = G.m_280; G.m_80[h] = a; G.m_280 = (h + 1) % G.m_84; G.m_176.v[G.m_292]++; G.m_288++;','G.m_176.v[G.m_292]++; G.m_80[G.m_280] = a; G.m_280 = (G.m_280 + 1) % G.m_84; G.m_288++;'):
 for c in ('if (G.m_288 >= G.m_84) { %s return; } %s','if (G.m_84 > G.m_288) { X } else { %s }'):
  b=c.replace('X',a)%((F%'G.m_288') if 'X' in c else (F%'G.m_288',a)); O.append(b.replace('G.',G))
E('00a90388','int a','i',O); E('00a90388','u16 a','t',O)
