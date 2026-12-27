exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H=SY+DL+'''struct Ev4 { u64 a, b, c, d; }; struct Gp { char z[4608]; u32 m_4608; }; extern Gp g_01537780_; extern "C" { int fn_00bcdd50(void*, void*); void fn_0105b1a8(int); }
static inline int rcv(u32 q, Ev4* e, u64 t) { register u64 r3 __asm__("3") = q; register u64 r4 __asm__("4") = (u64)(u32)e; register u64 r5 __asm__("5") = t; register u64 r6 __asm__("6"); register u64 r7 __asm__("7"); register u64 r11 __asm__("11") = 130; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r5), "=r"(r6), "=r"(r7), "+r"(r11) : : "r0", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); ORD return r3; }
'''
F=EE('sgxps3ps3.c',567,'failed to SPURS printf server (%X)\\n','r')
O=[]
for od in ('e->a = r4; e->b = r5; e->c = r6; e->d = r7;','e->c = r6; e->a = r4; e->b = r5; e->d = r7;'):
 for b in ('Ev4 e; int r; for (;;) { r = rcv(g_01537780_.m_4608, &e, 0); if (r) break; if (e.a == 0xfee1deadu) { fn_0105b1a8(0); break; } r = sy2(190, (u32)e.b, (u32)fn_00bcdd50((void*)e.b, (void*)e.d)); if (r) break; }','Ev4 e; int r; do { r = rcv(g_01537780_.m_4608, &e, 0); if (r) break; if (e.a == 0xfee1deadu) { fn_0105b1a8(0); break; } u32 t = e.b; r = sy2(190, t, (u32)fn_00bcdd50((void*)t, (void*)e.d)); } while (r == 0);'):
  O.append((H.replace('ORD',od),b+' '+F+' fn_0105b1a8(-1);'))
G('00a933f0','','v',O,w=600)
H=SY+'static inline u64 tb() { register u64 r3 __asm__("3"); register u64 r11 __asm__("11") = 147; __asm__ volatile ("sc" : "=r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }\n'
G('00a93508','u64 a, u64 b','yy',['return (double)(a - b) / (double)tb();','u64 f = tb(); return (double)(a - b) / (double)f;','u64 d = a - b; return (double)d / (double)tb();','return (float)((double)(a - b) / (double)sy1(147, 0));'],'float')
JQ='union Du { u64 u; struct { u32 a, b; } s; }; struct Jq { char h[48]; Du fl[2122]; int m_17024; int y; Du cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228, m_20232, m_20236; } __attribute__((aligned(128)));\n'
H=SY+DL+JQ+'extern "C" int fn_0105af08(void*, int);\n'+stub('void','stub_00a9152c','Jq*')
F=EE('sgxps3ps3.c',1114,'failed to job mutex lock (%X)\\n','r')
O=[]
for st in ('q->m_20224 = 0; q->m_20228 = 0; q->m_17024 = 0; q->m_19096 = 0; q->m_20236 = 0;','q->m_20236 = 0; q->m_17024 = 0; q->m_19096 = 0; q->m_20224 = 0; q->m_20228 = 0;','q->m_17024 = 0; q->m_19096 = 0; q->m_20224 = 0; q->m_20228 = 0; q->m_20236 = 0;'):
 for hp in ('static inline void put(Jq* q, void* p) { u64 v = ((u32)p & ~255u) | 15; if (q->m_19096 < q->m_19100 && q->cmd[q->m_19096].u == v) { q->m_19096++; return; } stub_00a9152c(q); q->cmd[q->m_19096].u = v; q->m_19096++; q->m_20236 = 1; }\n','static inline void put(Jq* q, void* p) { if (q->m_19096 >= q->m_19100 || q->cmd[q->m_19096].u != (((u32)p & ~255u) | 15)) { stub_00a9152c(q); q->m_20236 = 1; q->cmd[q->m_19096].u = ((u32)p & ~255u) | 15; } q->m_19096++; }\n'):
  for hq in ('put(q, (char*)q + 384);','put(q, &q->fl[42]);'):
   O.append((H+hp,'int r = fn_0105af08((char*)q + 512, 0); if (r) { %s } '%F+st+' '+hq))
G('00a91ba8','Jq* q','P2Jq',O,w=700)
