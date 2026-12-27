exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t=open(S+'/u2/a1.py').read(); exec(t[t.index("LE='"):t.index("# GetWave")])
t=open(S+'/u2/b1.py').read(); exec(t[t.index("H=DL+LE"):t.index("for sw in")])
def fx(s): return s
O=[]
for sw in ('le','bs'):
 for bt in ('char*','u32','int'):
  for oo in ('o + s->m_20','s->m_20 + o'):
   for q in ('o = SW(n->m_4); if (n->m_4 != 0) { x: return RR; } return g_012043a0_; ','o = SW(n->m_4); if (__builtin_expect(n->m_4 == 0, 0)) return g_012043a0_;','o = SW(n->m_4); if (n->m_4 == 0) return g_012043a0_;','o = SW(n->m_4); if (o == 0) return g_012043a0_;','if (n->m_4) o = SW(n->m_4); else return g_012043a0_;'):
    for ot in ('int','u32'):
     for lp in ('for (int i = 0; i < c; i++) { if (n->m_24 <= b && n->m_25 >= b && n->m_4) { o = SW(n->m_4); goto x; } n = (Nm*)((char*)n + SW(n->m_8)); } return 0;','int i; for (i = 0; i < c; i++) { if (n->m_24 <= b && n->m_25 >= b && n->m_4) break; n = (Nm*)((char*)n + SW(n->m_8)); } if (i >= c) return 0; o = SW(n->m_4); goto x;'):
      cv='' if bt=='char*' else '(const char*)'
      O.append((H.replace('char* m_20;','%s m_20;'%bt),fx('Rs* s = fn_00a93b0c(id, "ReqToName"); if (!s || !s->m_20) return 0; Nm* n; %s o; switch (k) { '%ot+('case 0: n = stub_00a95398(id, a, 0); if (!n) return 0; break; case 2: n = fn_00a95188(id, a, b); if (!n) return 0; break; case 1: { int c; n = fn_00a952ac(id, a, &c); if (!n) return 0; '+lp+' } default: %s return 0;'%e)+' } '+q+(' x' if 'x:' not in q else 'zz')+': return '+cv+'('+oo+');').replace('SW',sw).replace('RR',cv+'('+oo+')')))
G('00a95480','int id, int k, int a, int b','iiii',O,'const char*',w=1500)
t=open(S+'/u2/b1.py').read(); i=t.index("O=[]\nfor ty in"); exec(t[i:t.index("G('00a89220'")].replace("h=(DL+(H0%ty)).replace('int m_8696; ','').replace('void* fn_','void* fn_')",'0'))
O=[(h,b.replace('fn_00bc80a0(g_01534ce0_.m_496, 0, 8192);',x).replace('m_484 = 1',y)) for h,b in O[:12] for x in ('fn_00bc80a0(g_01534ce0_.m_496, 0, 8192);','fn_00bc80a0(&g_01534ce0_.m_496, 0, sizeof(g_01534ce0_.m_496));') for y in ('m_484 = 1','m_484 = true')]
O=[(h.replace('extern Gv g_01534ce0_; ','').replace('extern "C" { void fn_00a935d8','Gv g_01534ce0_ = {1};\nextern "C" { void fn_00a935d8'),b) for h,b in O]
print(O[0][0][-300:])
O+=[(h.replace('int m_484;','volatile int m_484;'),b) for h,b in O]+[(h.replace('int m_484;','u32 m_484;').replace('int m_8688','char* m_8688'),b) for h,b in O]
O+=[(h,b.replace('return 1;','return true;')) for h,b in O]
G('00a89220','int k, int n','ii',O,'int',w=1800)
G('00a89220','int k, int n','ii',O,'bool',w=300)
