exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
rg='struct Rg { u16 a0, b0, c0, a6, b6, c6; s16 v[32]; };\n'
lk='extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
RD=['((M) | ((H) | (L)))','(((M) | (H)) | (L))','(((L) | (M)) | (H))']
WR=['(((M) | (m)) | ((H) | (L)))','((((M) | (H)) | (L)) | (m))','(((M) | ((H) | (L))) | (m))','((m) | ((M) | ((H) | (L))))','(((L) | (M) | (H)) | (m))']
MA=[]
for r in RD:
 for w in WR:
  for ps in (0,1):
   L,M,H='((u16*)t)[k/2]','((u16*)t)[k/2+1] << 16','(u64)((u16*)t)[k/2+2] << 32'
   gm='#define GM(t,k) '+r.replace('M',M).replace('H',H).replace('L',L)
   if ps: l2,m2,h2='*q0','*q1 << 16','(u64)*q2 << 32'; pre='u16* p = (u16*)t; u16* q0 = p + k/2; u16* q1 = p + k/2 + 1; u16* q2 = p + k/2 + 2; '; po='*q0 = z; *q1 = z >> 16; *q2 = z >> 32;'
   else: l2,m2,h2='p[k/2]','p[k/2+1] << 16','(u64)p[k/2+2] << 32'; pre='u16* p = (u16*)t; '; po='p[k/2] = z; p[k/2+1] = z >> 16; p[k/2+2] = z >> 32;'
   MA.append(gm+'\n#define OM(t,k,m) { %ss64 z = %s; %s }\n'%(pre,w.replace('M',m2).replace('H',h2).replace('L',l2),po))

h='struct Pt { int a, b; }; struct Gg { int z[11]; int m_44; Pt m_48[81]; int m_696; }; extern Gg g_01538b14_; struct Vo { char z[17]; s8 m_17; char y[14]; s16 m_32, y2, m_36, y3, m_40, m_42; char x[16]; Rg m_60; };\nextern "C" void fn_00aa6e64(Rg*, int, int);\n'
O=[]
for m in MA:
 for tst in ('(s64)GM(t, 6) >> n & 1',):
  for lk2 in ('if (g_01538b14_.m_696) x = v->m_17 >= 0 ? x : 0;',):
   for od in ('OM(t, 0, (u64)1 << n); OM(t, 6, (u64)1 << n);','OM(t, 6, (u64)1 << n); OM(t, 0, (u64)1 << n);'):
     O.append((rg+m+'static inline void st(Rg* t, int n, int x) { if ((%s) && ((s16*)t)[n] == x) return; ((s16*)t)[n] = x; %s }\n'%(tst,od)+h,'int x = (((v->m_36 * g_01538b14_.m_44 >> 12) * g_01538b14_.m_48[v->m_32].b >> 12) * (v->m_42 * v->m_40 >> 7)) >> 12; %s if (k) fn_00aa6e64(&v->m_60, 8, x); else st(&v->m_60, 8, x);'%lk2))
A('00a9db64','Vo* v, int k','P2Voi',O,'void',1500)
