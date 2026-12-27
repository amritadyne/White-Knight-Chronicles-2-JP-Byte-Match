exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H=SY+DL+'''struct Ev4 { u64 a, b, c, d; }; struct Gp { char z[4608]; u32 m_4608; }; extern Gp g_01537780_; extern "C" { int fn_00bcdd50(void*, void*); void fn_0105b1a8(int); }
static inline int snd(u32 a, u32 b) { return sy2(190, a, b); }
static inline int rcv(u32 q, Ev4* e, u64 t) { register u64 r3 __asm__("3") = q; register u64 r4 __asm__("4") = (u64)(u32)e; register u64 r5 __asm__("5") = t; register u64 r6 __asm__("6"); register u64 r7 __asm__("7"); register u64 r11 __asm__("11") = 130; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r5), "=r"(r6), "=r"(r7), "+r"(r11) : : "r0", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); ORD return r3; }
'''
F=EE('sgxps3ps3.c',567,'failed to SPURS printf server (%X)\\n','r')
O=[]
for od in ('e->a = r4; e->b = r5; e->c = r6; e->d = r7;','e->c = r6; e->a = r4; e->b = r5; e->d = r7;'):
 for b in ('Ev4 e; int r; for (;;) { r = rcv(g_01537780_.m_4608, &e, 0); if (r) break; if (e.a == 0xfee1deadu) { fn_0105b1a8(0); break; } r = snd(e.b, fn_00bcdd50((void*)e.b, (void*)e.d)); if (r) break; }','Ev4 e; int r; do { r = rcv(g_01537780_.m_4608, &e, 0); if (r) break; if (e.a == 0xfee1deadu) { fn_0105b1a8(0); break; } u32 t = e.b; r = snd(t, fn_00bcdd50((void*)t, (void*)e.d)); } while (r == 0);'):
  O.append((H.replace('ORD',od),b+' '+F+' fn_0105b1a8(-1);'))
G('00a933f0','','v',O,w=600)
JQ='union Du { u64 u; struct { u32 a, b; } s; }; struct Jq { char h[48]; Du fl[2122]; int m_17024; int y; Du cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228, m_20232, m_20236; } __attribute__((aligned(128)));\n'
H=SY+DL+JQ+'extern "C" int fn_0105af08(void*, int);\n'+stub('void','stub_00a9152c','Jq*')
F=EE('sgxps3ps3.c',1114,'failed to job mutex lock (%X)\\n','r')
O=[]
for st in ('q->m_20224 = 0; q->m_20228 = 0; q->m_17024 = 0; q->m_19096 = 0; q->m_20236 = 0;','q->m_20236 = 0; q->m_17024 = 0; q->m_19096 = 0; q->m_20224 = 0; q->m_20228 = 0;','q->m_17024 = 0; q->m_19096 = 0; q->m_20224 = 0; q->m_20228 = 0; q->m_20236 = 0;'):
 for hp in ('static inline void put(Jq* q, void* p) { u64 v = ((u32)p & ~127u) | 15; if (q->m_19096 < q->m_19100 && q->cmd[q->m_19096].u == v) { q->m_19096++; return; } stub_00a9152c(q); q->cmd[q->m_19096].u = v; q->m_19096++; q->m_20236 = 1; }\n','static inline void put(Jq* q, void* p) { if (q->m_19096 >= q->m_19100 || q->cmd[q->m_19096].u != (((u32)p & ~127u) | 15)) { stub_00a9152c(q); q->m_20236 = 1; q->cmd[q->m_19096].u = ((u32)p & ~127u) | 15; } q->m_19096++; }\n'):
  for hq in ('put(q, (char*)q + 384);','put(q, &q->fl[42]);'):
   O.append((H+hp,'int r = fn_0105af08((char*)q + 512, 0); if (r) { %s } '%F+st+' '+hq))
G('00a91ba8','Jq* q','P2Jq',O,w=700)

H=JQ.replace('union Du','typedef long long s64; union Du',1)+'extern "C" { void fn_01059308(Jq*); void fn_01059408(Jq*); }\n'
G('00a9152c','Jq* q','P2Jq',['if (q && q->m_20232) { fn_01059308(q); fn_01059408(q); q->m_20232 = 0; }'])
H='struct Cm { int a, b, c; int y[8]; }; struct Sq; '+stub('int','stub_00a97dfc','Sq*, int, int')+stub('int','stub_00a988d8','Sq*, Cm*')
O=[]
for n in ('int y[4];','int y[8];','int y[1];','int y[6];','s64 y[3];'):
 for b in ('Cm c; c.b = V; if (n) { c.a = 2; c.c = 1; stub_00a988d8(q, &c); } else { c.a = 4; c.c = 0; stub_00a988d8(q, &c); }','int v = V; if (n) { Cm c; c.a = 2; c.b = v; c.c = 1; stub_00a988d8(q, &c); return; } Cm c; c.a = 4; c.b = v; c.c = n; stub_00a988d8(q, &c);','Cm c; int v = V; if (n) { c.a = 2; c.b = v; c.c = 1; stub_00a988d8(q, &c); } else { c.a = 4; c.b = v; c.c = n; stub_00a988d8(q, &c); }'):
  O.append((('typedef long long s64; '+H).replace('int y[8];',n),b.replace('V','stub_00a97dfc(q, a, b)')))
G('00a98998','Sq* q, int a, int b, int n','P2Sqiii',O)
G('00a98998','Sq* q, int a, int b, int n','P2Sqiii',[(h,b.replace(' return; }',' return 0; }').replace('stub_00a988d8(q, &c);','return stub_00a988d8(q, &c);').replace('return stub_00a988d8(q, &c); return 0;','return stub_00a988d8(q, &c);')) for h,b in O],'int')
