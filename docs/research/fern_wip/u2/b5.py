exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
import itertools
O=[]
L4811=EE('sgxps3.c',4811,'unsupported channels (%d)\\n','n')
for w in ('while (g_01534ce0_.m_4 >= 0 && g_01534ce0_.m_4 <= 5) W;','if (g_01534ce0_.m_4 >= 0) { while (g_01534ce0_.m_4 <= 5) { W; if (g_01534ce0_.m_4 < 0) break; } }'):
 for ms in ('fn_00bc80a0(&g_01534ce0_.m_496, 0, 8192);','fn_00bc80a0((char*)&g_01534ce0_ + 496, 0, 8192);','fn_00bc80a0((void*)((u32)&g_01534ce0_ + 496), 0, 8192);','char* q = g_01534ce0_.m_496.c; fn_00bc80a0(q, 0, 8192);'):
  for rt in ('void','void*','int'):
   for gd in (0,1,2):
    for st in ('g_01534ce0_.m_484 = 1; g_01534ce0_.m_8688 = 0; g_01534ce0_.m_8692 = k; g_01534ce0_.m_8694 = n;','g_01534ce0_.m_484 = 1; g_01534ce0_.m_8692 = k; g_01534ce0_.m_8694 = n; g_01534ce0_.m_8688 = 0;'):
     h=DL+'struct Bf { char c[8192]; }; struct Gv { int m_0; volatile int m_4; char z0[476]; int m_484; int z1[2]; Bf m_496; int m_8688; s16 m_8692, m_8694; }; %s\nextern "C" { void fn_00a935d8(double); %s fn_00bc80a0(void*, int, u32); }\n'%(['extern "C" { extern Gv g_01534ce0_; }','Gv g_01534ce0_ = {1};','extern "C" { extern Gv g_01534ce0_[]; }'][gd],rt)
     b='if (g_01534ce0_.m_484) { %s return 0; } if (!((u32)k <= 1 || k == 16 || k == 17)) { %s return 0; } if ((u32)n - 1 > 1 && n != 6 && n != 8) { %s return 0; } %s %s %s return 1;'%(EE('sgxps3.c',4791,'already opened (%d,%d)\\n','k','n'),EE('sgxps3.c',4802,'unsupported format (%d)\\n','k'),L4811,ms,st,w.replace('W','fn_00a935d8(0.001f)'))
     if gd==2: b=b.replace('g_01534ce0_','g_01534ce0_[0]')
     O.append((h,b))
G('00a89220','int k, int n','ii',O,'int',w=1200)
t=open(S+'/u2/b4.py').read(); 
exec(t[t.index("t=open(S+'/u2/a1.py')"):t.index("O=[]\nfor sw")]) if 0 else None
t0=open(S+'/u2/a1.py').read(); exec(t0[t0.index("LE='"):t0.index("# GetWave")])
t0=open(S+'/u2/b1.py').read(); exec(t0[t0.index("H=DL+LE"):t0.index("for sw in")])
C={'0':'case 0: n = stub_00a95398(id, a, 0); if (!n) return 0; break; ','2':'case 2: n = fn_00a95188(id, a, b); if (!n) return 0; break; ','1':'case 1: { int c; n = fn_00a952ac(id, a, &c); if (!n) return 0; for (int i = 0; i < c; i++) { if (n->m_24 <= b && n->m_25 >= b && n->m_4) { o = le(n->m_4); goto x; } n = (Nm*)((char*)n + le(n->m_8)); } return 0; } ','d':'default: %s return 0; '%e}
O=[]
for p in itertools.permutations('012d'):
 for q in ('o = le(n->m_4); if (n->m_4 == 0) return g_012043a0_; x: return s->m_20 + o;','o = le(n->m_4); if (n->m_4 == 0) goto y; x: return s->m_20 + o; y: return g_012043a0_;','o = le(n->m_4); if (n->m_4) { x: return s->m_20 + o; } else return g_012043a0_;'):
  for nd in ('Nm* n;','Nm* n = 0;'):
   for gg in ('if (!s || !s->m_20) return 0;',):
    O.append((H,'Rs* s = fn_00a93b0c(id, "ReqToName"); '+gg+' '+nd+' int o; switch (k) { '+''.join(C[c] for c in p)+'} '+q))
G('00a95480','int id, int k, int a, int b','iiii',O,'const char*',w=700)
