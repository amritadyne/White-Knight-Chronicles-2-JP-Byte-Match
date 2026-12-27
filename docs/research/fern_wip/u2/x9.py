t=open(__import__('os').environ['S']+'/u2/w7.py').read(); exec(t[:t.index("T8='struct")])
JQ='typedef long long s64; union Wa { s64 d[10]; u64 u[10]; }; struct Jb { char h[48]; Wa w; }; struct Jq { char h[48]; u64 fl[2122]; int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228; };\n'
H=JQ
O=[]
for e in ('(u16)q->m_20228 | 0x30000','0x30000 | (u16)q->m_20228'):
 for a in ('q->m_20224 += (q->m_20228 + 3) & ~3;','q->m_20224 = q->m_20224 + ((q->m_20228 + 3) & ~3);'):
  for c in ('if (q->m_17024 > 0 && (int)q->fl[(q->m_17024 - 1) * 16 + 80] >= 0) q->m_19096 += 3; else q->m_19096 += 2; q->m_17024++;','int n = q->m_17024; if (n > 0 && (int)q->fl[(n - 1) * 16 + 80] >= 0) { q->m_17024 = n + 1; q->m_19096 += 3; } else { q->m_17024 = n + 1; q->m_19096 += 2; }','if (q->m_17024 <= 0 || (int)q->fl[(q->m_17024 - 1) * 16 + 80] < 0) q->m_19096 += 2; else q->m_19096 += 3; q->m_17024++;'):
   O.append('q->fl[q->m_17024 * 16 + 82] = %s; %s %s'%(e,a,c))
E('00a90180','Jq* q','P2Jq',O)
H=JQ+'extern char g_012ffb80_[]; extern "C" void fn_00a91cf0(void*, int, int, int, int, int, int, int, int);\n'+stub('void','stub_00a90180','void*')
H=H.replace('extern "C" void fn_00a91cf0(','').replace('void*, int, int, int, int, int, int, int, int);','')+stub('void','stub_00a91cf0','void*, int, u16, int, int, int, int, int, int')
O=[]
for sz in ('(9480 + 15) / 16','((u32)g_00002508_ + 15) >> 4'):
 O.append('stub_00a91cf0(q, (int)g_012ffb80_, %s, 0, 0, 0, 0, d, a); q->fl[q->m_17024 * 16 + 88] = b; q->fl[q->m_17024 * 16 + 89] = c; stub_00a90180(q);'%sz)
H+='extern char g_00002508_[];\n'
O=[o.replace('(u32)g_00002508_','(u32)(int)g_00002508_') if 0 else o for o in O]
E('00a921c4','Jq* q, int a, int b, int c, int d','P2Jqiiii',O)
F=LL('g_0141b690_','1',('00aa5d44','g_0143156c_'),'sgx/sgxps3ps3.c',1922,"couldn't append tag slot (%d,%d)\\n",'%s','a')
O=[]
H='struct In { char z[40]; int v[4]; }; struct Gp { char z[40]; int m_40[10]; u16* m_80; int m_84; char y[192]; int m_280, x1, m_288, m_292; }; Gp g_01537780_; extern int g_0141b690_[]; extern void* g_0143156c_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);\n'.replace('void*, const char*, int, const','void*, const char*, int, const')
G='g_01537780_.'
for a in ('G.m_80[G.m_280] = a; G.m_280 = (G.m_280 + 1) % G.m_84; G.m_288++; G.m_40[G.m_292 + 44]++;','G.m_80[G.m_280] = a; G.m_288++; G.m_280 = (G.m_280 + 1) % G.m_84; G.m_40[G.m_292 + 44]++;','G.m_288++; G.m_80[G.m_280] = a; G.m_280 = (G.m_280 + 1) % G.m_84; G.m_40[G.m_292 + 44]++;','int h = G.m_280; G.m_80[h] = a; G.m_280 = (h + 1) % G.m_84; G.m_40[G.m_292 + 44]++; G.m_288++;','G.m_40[G.m_292 + 44]++; G.m_80[G.m_280] = a; G.m_280 = (G.m_280 + 1) % G.m_84; G.m_288++;'):
 for c in ('if (G.m_288 >= G.m_84) { %s return; } %s','if (G.m_84 > G.m_288) { X } else { %s }'):
  FF=F.replace('%s, a);','G.m_288, a);'); b=c.replace('X',a,1) if 'X' in c else c; b=b.replace('%s',FF,1).replace('%s',a,1); b=b.replace('% G.m_84','% G.m_84'); O.append(b.replace('G.',G))
E('00a90388','int a','i',O); E('00a90388','u16 a','t',O)

RS=open(S+'/keep/hj_00a949cc.cpp').read(); RS=RS[RS.index('\n')+1:RS.index('int f(')]
H=RS
H=RS+'struct Mk { u32 a, b, c; };\n'
O=[]
for ch in ('if (r && r->m_40 && i >= 0 && i <= r->m_48 - 1 && j >= 0 && j <= (int)le(r->m_40->v[i][0]) - 1) { %s } return %s;',):
  for bd in ('Mk* m = (Mk*)(r->m_20 + le(r->m_40->v[i][1])) + j; k = 1; if (o) { %s }','k = 1; Mk* m = &((Mk*)(r->m_20 + le(r->m_40->v[i][1])))[j]; if (o) { %s }','Mk* m = (Mk*)(r->m_20 + le(r->m_40->v[i][1]) + j * 12); k = 1; if (o) { %s }'):
   for cp in ('o->a = (int)r->m_20 + le(m->a); o->b = le(m->b); o->c = le(m->c);','o->b = le(m->b); o->a = (int)r->m_20 + le(m->a); o->c = le(m->c);','Mk t = *m; t.a = le(t.a); t.b = le(t.b); t.c = le(t.c); *o = t;'):
    O.append('Rs* r = stub_00a93b0c(id, "GetWaveMarkerInfo"); int k = 0; '+ch%(bd%cp,'k'))
E('00a93d88','int id, int i, int j, Mk* o','iiiP2Mk',O,'int')
s=open(S+'/keep/hj_00a93978.cpp').read().replace('fn_00bc97a0(const char*, const char*);','fn_00bc97a0(const char*, const char*) __attribute__((pure));'); H=s[s.index('\n')+1:s.index('void* f(')]
O=[]
for a0 in ('int lo = 0; int hi = x->m_8 - 1; u32* a = x->m_12;','int hi = x->m_8 - 1; u32* a = x->m_12; int lo = 0;','int lo = 0, hi = x->m_8 - 1; const char* n1 = n; u32* a = x->m_12;'):
  for s0 in ('const char* s; if (v == 0) s = ""; else s = (const char*)(b + q);','const char* s = v ? (const char*)(b + q) : "";','const char* s = v == 0 ? "" : (const char*)(b + q);'):
    for cc in ('if (c > 0) hi = m - 1; else if (c < 0) lo = m + 1; else { *o = m; return x->m_16; }','if (c <= 0) { if (c >= 0) { *o = m; return x->m_16; } lo = m + 1; } else hi = m - 1;','if (c > 0) { hi = m - 1; continue; } if (c < 0) { lo = m + 1; continue; } *o = m; return x->m_16;'):
      for w in ('while (lo <= hi) {',):
       O.append('u32 b = x->m_0; if (b == 0) return 0; '+a0+' '+w+' int m = ((hi - lo) >> 1) + lo; u32 v = a[m]; u32 q = le(v); '+s0+' int c = fn_00bc97a0(s, n); '+cc+' } int w = x->m_4; if (w >= 0 && *d < 0) *d = w; return 0;')
       O.append(O[-1].replace(a0,a0.replace(' u32* a = x->m_12;','')).replace('a[m]','x->m_12[m]'))
E('00a93978','Ix* x, const char* n, int* o, int* d','P2IxPKcPiS3_',O,'void*')
