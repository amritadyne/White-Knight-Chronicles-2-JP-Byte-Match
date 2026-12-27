exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t=open(S+'/u2/a1.py').read(); exec(t[t.index("LE='"):t.index("# GetWave")])
O=[]
H=DL+LE+'struct Nm { u32 m_0; u32 m_4; u32 m_8; char z[12]; s8 m_24, m_25; }; struct Rs { char z[20]; char* m_20; }; extern const char g_012043a0_[]; extern "C" { Rs* fn_00a93b0c(int, const char*); Nm* fn_00a95188(int, int, int); Nm* fn_00a952ac(int, int, int*); }\n'+stub('Nm*','stub_00a95398','int, int, void*')
e=EE('sgxres.c',1094,'unknown request type (%d)\\n','k')
for sw in ('le','bs'):
 for q in ('if (n->m_4 == 0) return ""; return s->m_20 + SW(n->m_4);','return n->m_4 ? s->m_20 + SW(n->m_4) : "";','if (n->m_4) return s->m_20 + SW(n->m_4); return "";'):
  for d in ('case 0: n = stub_00a95398(id, a, 0); if (!n) return 0; break; case 2: n = fn_00a95188(id, a, b); if (!n) return 0; break; case 1: { int c; n = fn_00a952ac(id, a, &c); if (!n) return 0; for (int i = 0; i < c; i++) { if (n->m_24 <= b && n->m_25 >= b && n->m_4) break; n = (Nm*)((char*)n + SW(n->m_8)); } if (i == c) return 0; break; } default: %s return 0;',
   'case 0: n = stub_00a95398(id, a, 0); if (!n) return 0; Q break; case 2: n = fn_00a95188(id, a, b); if (!n) return 0; Q break; case 1: { int c; n = fn_00a952ac(id, a, &c); if (!n) return 0; for (int i = 0; i < c; i++) { if (n->m_24 <= b && n->m_25 >= b && n->m_4) return s->m_20 + SW(n->m_4); n = (Nm*)((char*)n + SW(n->m_8)); } return 0; } default: %s return 0;',
   'case 0: n = stub_00a95398(id, a, 0); if (!n) return 0; break; case 1: { int c; n = fn_00a952ac(id, a, &c); if (!n) return 0; for (int i = 0; i < c; i++, n = (Nm*)((char*)n + SW(n->m_8))) { if (n->m_24 <= b && b <= n->m_25 && n->m_4) return s->m_20 + SW(n->m_4); } return 0; } case 2: n = fn_00a95188(id, a, b); if (!n) return 0; break; default: %s return 0;'):
    if 'i == c' in d: d=d.replace('for (int i = 0','int i; for (i = 0')
    O.append((H,('Rs* s = fn_00a93b0c(id, "ReqToName"); if (!s || !s->m_20) return 0; Nm* n; switch (k) { '+(d%e).replace(' Q ',' ')+' } '+q).replace('SW',sw).replace('""','g_012043a0_') ))
G('00a95480','int id, int k, int a, int b','iiii',O,'const char*',w=1500)
t=open(S+'/u2/z20.py').read(); exec(t[t.index("H='''struct Js"):t.index("O=[]")]); H0=H
O=[]
for ty in ('float','double'):
 h=(DL+(H0%ty)).replace('int m_8696; ','').replace('void* fn_','void* fn_')
 h=DL+'struct Gv { int m_0; volatile int m_4; char z0[476]; int m_484; int z1[2]; char m_496[8192]; int m_8688; s16 m_8692, m_8694; }; extern "C" { extern Gv g_01534ce0_; void fn_00a935d8(%s); RT fn_00bc80a0(void*, int, u32); }\n'%ty
 for rt in ('void','void*'):
  for a in ('u32','int'):
   for c in ('if ((u32)n - 1 > 1 && n != 6 && n != 8)','if (n != 1 && n != 2 && n != 6 && n != 8)'):
    for f_ in ('if (!((u32)k <= 1 || k == 16 || k == 17))','if (k != 0 && k != 1 && k != 16 && k != 17)'):
     for st in ('g_01534ce0_.m_8692 = k; g_01534ce0_.m_8694 = n; g_01534ce0_.m_8688 = 0; g_01534ce0_.m_484 = 1;','g_01534ce0_.m_484 = 1; g_01534ce0_.m_8692 = k; g_01534ce0_.m_8688 = 0; g_01534ce0_.m_8694 = n;','g_01534ce0_.m_484 = 1; g_01534ce0_.m_8688 = 0; g_01534ce0_.m_8692 = k; g_01534ce0_.m_8694 = n;'):
      O.append((h.replace('RT',rt),'if (g_01534ce0_.m_484) { %s return 0; } %s { %s return 0; } %s { %s return 0; } fn_00bc80a0(g_01534ce0_.m_496, 0, 8192); %s while (g_01534ce0_.m_4 >= 0 && g_01534ce0_.m_4 <= 5) fn_00a935d8(0.001f); return 1;'%(EE('sgxps3.c',4791,'already opened (%d,%d)\\n','k','n'),f_,EE('sgxps3.c',4802,'unsupported format (%d)\\n','k'),c,EE('sgxps3.c',4811,'unsupported channels (%d)\\n','n'),st)))
G('00a89220','int k, int n','ii',O,'int',w=1200)
