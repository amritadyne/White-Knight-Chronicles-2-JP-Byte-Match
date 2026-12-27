import os,bat,itertools,re
GG=lambda *a:0
exec(open(os.environ['S']+'/u2/b1.py').read().split("W='if (n &&")[0])
DB=D
def st(sig,name,args): return 'static %s __attribute__((noinline)) %s(%s) { %s }\n'%(sig,name,args,'__asm__ volatile ("" : : : "memory");' if sig=='void' else sig+' r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r;')
D+='#define MN(a,b) ((a)<(b)?(a):(b))\n#define MX(a,b) ((a)>(b)?(a):(b))\nextern "C" void* fn_00bc8580(void*, const void*, u32);\n'
D+=st('int','stub_00a79d60','int')+st('char*','stub_00a79da0','int, int')+st('int','stub_00a79b54','int, int')+st('char*','stub_00a79e60','int')+st('int','stub_00a79bdc','int')+st('char*','stub_00a79ea0','int')+st('int','stub_00a79cf8','int')+st('int','stub_00a7a2f0','int, int')+st('int','stub_00a7a434','int, int')
O=[]
for l in ['int w = p->m_56 + n; while (p->m_44 <= w) w -= p->m_44; p->m_56 = w; p->m_64 += n;','int w = p->m_56 + n; if (p->m_44 <= w) do { w -= p->m_44; } while (p->m_44 <= w); p->m_56 = w; p->m_64 += n;']:
    X_='if ((n < stub_00a79d60(id) ? n : stub_00a79d60(id)) < 0) n = 0; else n = (n < stub_00a79d60(id) ? n : stub_00a79d60(id));'
    O+=['Bm* p = stub_00a799c0(id, "IncBuf"); if (p == 0) return 0; '+X_+' if (n > 0) { fn_00a92520(); '+l+' fn_00a91634(); } return n;','Bm* p = stub_00a799c0(id, "IncBuf"); if (p) { '+X_+' if (n > 0) { fn_00a92520(); '+l+' fn_00a91634(); } return n; } return 0;','Bm* p = stub_00a799c0(id, "IncBuf"); if (p) { '+X_+' if (n > 0) { fn_00a92520(); '+l+' fn_00a91634(); } } else n = 0; return n;']
G('00a7a434',D,'int f(int id, int n)','_Z1fii',O)
O=[]
for lp in range(4):
  def L(calc,av,body,args):
    m='MN(n - r, %s)'%av
    return ['while (r < n) { %s int k = %s; if (k <= 0) break; %s }'%(calc,m,body),'for (r = 0; r < n; ) { %s int k = %s; if (k <= 0) break; %s }'%(calc,m,body),'if (n > 0) do { %s int k = %s; if (k <= 0) break; %s } while (r < n);'%(calc,m,body),'while (n > r) { %s int k = n - r; k = MN(k, %s); if (k <= 0) break; %s }'%(calc,av,body)][lp]
  O.append((L('int o = a + r;','stub_00a79b54(id, o)','fn_00bc8580(d + r, stub_00a79da0(id, o), k); r += k;',0),L('','stub_00a79bdc(id)','fn_00bc8580(d + r, stub_00a79e60(id), k); r += k; stub_00a7a2f0(id, k);',0),L('','stub_00a79cf8(id)','fn_00bc8580(stub_00a79ea0(id), d + r, k); r += k; stub_00a7a434(id, k); p->m_21 = 1;',0)))
def three(i,nm): return [x+y for x,y in itertools.chain.from_iterable([[('int r = 0; Bm* p = stub_00a799c0(id, "%s"); if (p) { '%nm,o[i]+' } return r;'),('Bm* p = stub_00a799c0(id, "%s"); int r = 0; if (p) { '%nm,o[i]+' } return r;')] for o in O])]
G('00a7a634',D,'int f(int id, int a, char* d, int n)','_Z1fiiPci',three(0,'Read'))
G('00a7a744',D,'int f(int id, char* d, int n)','_Z1fiPci',three(1,'Read'))
G('00a7a824',D,'int f(int id, const char* d, int n)','_Z1fiPKci',three(2,'Write'))
# init
D='''struct Ls { Ls* a; Ls* b; int c; int d; }; struct Gi { u32 m_0; Ls* m_4; Ls* m_8; int m_12, m_16; Ls* m_20; Ls* m_24; int m_28, m_32; u32 m_36; int m_40; }; extern Gi g_01534a84_;
extern "C" { void fn_00aa5bb0(const char*, int*, int); void* fn_00aa6780(int, int); void fn_00aa4abc(void*, u32, int, int, int); }
'''
GG('00a7b020',D,'int f()','_Z1fv',[a+' fn_00aa5bb0("sgx-bmg-nslot", &g->m_40, 32); g->m_36 = (u32)fn_00aa6780(g->m_40 * 88, 1); if (g->m_36 == 0) return 0; '+b+' fn_00aa4abc(&g->m_20, g->m_36, g->m_40, 88, 0); g->m_0 = 1; return 1;' for a in ['Gi* g = &g_01534a84_; *g = Gi();','Gi* g = &g_01534a84_; g->m_0 = 0; g->m_4 = 0; g->m_8 = 0; g->m_12 = 0; g->m_16 = 0; g->m_20 = 0; g->m_24 = 0; g->m_28 = 0; g->m_32 = 0; g->m_36 = 0; g->m_40 = 0;'] for b in ['Ls* l = (Ls*)&g->m_4; l->b = l; l->a = l; l->c = -1; l->d = 0; Ls* k = (Ls*)&g->m_20; k->b = k; k->a = k; k->c = -1; k->d = 0;','Ls* l = (Ls*)&g->m_4; l->a = l; l->b = l; l->c = -1; l->d = 0; Ls* k = (Ls*)&g->m_20; k->a = k; k->b = k; k->c = -1; k->d = 0;']])
D='struct Bu { u16 m_0; u8 m_2, m_3; short m_4, m_6; Bu* m_8; Bu* m_12; Bu* m_16; int m_20; };\n'+st('Bu*','stub_00a7b1f4','Bu*')
G('00a7b280','struct Bu { u16 m_0; u8 m_2, m_3; short m_4, m_6; Bu* m_8; Bu* m_12; Bu* m_16; int m_20; };\n','Bu* f(Bu* p)','_Z1fP2Bu',['if (p->m_0 == 768) return p; for (Bu* q = p->m_16; q; q = q->m_12) { Bu* r = f(q); if (r) return r; } return 0;','if (p->m_0 == 0x300) return p; Bu* q = p->m_16; while (q) { Bu* r = f(q); if (r != 0) return r; q = q->m_12; } return 0;'])
G('00a7b3ac',D,'Bu* f(Bu* p)','_Z1fP2Bu',['for (Bu* q = p->m_16; q; q = q->m_12) { if (q->m_4 <= q->m_6) continue; if (q->m_2 != 0 && q->m_4 > q->m_6 && (u16)(p->m_0 - 768) <= 1) continue; if (stub_00a7b1f4(q)) return q; if (q->m_16) { Bu* r = f(q); if (r) return r; } } return 0;','Bu* q; for (q = p->m_16; q; q = q->m_12) { if (q->m_4 > q->m_6) { if (q->m_2 != 0 && q->m_4 > q->m_6 && (p->m_0 == 768 || p->m_0 == 769)) continue; if (stub_00a7b1f4(q)) return q; if (q->m_16) { Bu* r = f(q); if (r) return r; } } } return 0;','Bu* q; for (q = p->m_16; q; q = q->m_12) { if (q->m_4 <= q->m_6) continue; if (q->m_2 && q->m_4 > q->m_6 && (p->m_0 == 768 || p->m_0 == 769)) continue; if (stub_00a7b1f4(q)) break; if (q->m_16) { Bu* r = f(q); if (r) return r; } } return q;'])
GG=lambda *a:0
O=[]
for a in ['int t = c->m_20; for (Bu* q = c->m_12; q; q = q->m_12) { int u = q->m_20; q->m_20 = t; t = u; } p->m_16->m_20 = t;','Bu* q = c; int t = q->m_20; while (q->m_12) { q = q->m_12; int u = q->m_20; q->m_20 = t; t = u; } c->m_20 = t;','int t = c->m_20; for (Bu* q = c; q->m_12; q = q->m_12) { int u = q->m_12->m_20; q->m_12->m_20 = t; t = u; } c->m_20 = t;']:
    O.append('if (p->m_0 == 768) { Bu* c = p->m_16; if (c) { '+a+' } } for (Bu* q = p->m_16; q; q = q->m_12) f(q);')
    O.append('if (p->m_0 == 768) { if (p->m_16) { Bu* c = p->m_16; '+a+' } } Bu* k = p->m_16; while (k) { f(k); k = k->m_12; }')
G('00a7b49c',D,'void f(Bu* p)','_Z1fP2Bu',O)
