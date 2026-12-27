from alt import *
import itertools
s=src('00a7be34'); m=re.search(r'\{ if \(k >= 0.*\}',s)[0]
LOG=re.search(r'if \(g_0141b690_\[0\] & 1\).*?k\);',m)[0]
V=[]
for form in range(4):
 for nw in ('m = on ? old | m : old & ~m; if (m == old) return 1; e->m_51 = m;','if (on) m = old | m; else m = old & ~m; if (m == old) return 1; e->m_51 = m;','int nw = on ? m | old : old & ~m; if (nw == old) return 1; e->m_51 = nw;'):
  for ab in (0,1,2):
   cl='if (e->m_140) fn_00bc80a0(e->m_140, 0, e->m_8->m_28); '
   c2='fn_00bc80a0(e->m_144, 0, e->m_8->m_32); '
   if ab==0: a='int a = 8; int c = 8; if (!on) { %s if (e->m_144) { %s a = 24; c = 24; } }'%(cl,c2); x=('c','a')
   elif ab==1: a='int a; int c; if (!on) { %s a = 24; c = 24; if (e->m_144) { %s } else { a = 8; c = 8; } } else { a = 8; c = 8; }'%(cl,c2); x=('c','a')
   else: a='int a = 8; if (!on) { %s if (e->m_144) { a = 24; %s } }'%(cl,c2); x=('a','a')
   body='En* e = &g_01534ab0_.m_64[k]; int old = e->m_51; %s %s stub_00a92520(); e->m_48 |= %s; g_01534ab0_.m_76 |= %s; stub_00a91634(); return 1;'%(nw,a,x[0],x[1])
   if form==0: b='{ if (k < 0 || k > g_01534ab0_.m_68 - 1) { %s return 0; } %s }'%(LOG,body)
   elif form==1: b='{ if (k >= 0 && k <= g_01534ab0_.m_68 - 1) { %s } %s return 0; }'%(body,LOG)
   elif form==2: b='{ if (k < 0 || k > g_01534ab0_.m_68 - 1) goto er; { %s } er: %s return 0; }'%(body,LOG)
   else: b='{ En* e = get(k); if (!e) return 0; %s }'%body.replace('En* e = &g_01534ab0_.m_64[k];','')
   t=s.replace(m,b)
   if form==3: t=t.replace('int f(','static inline En* get(int k) { if (k >= 0 && k <= g_01534ab0_.m_68 - 1) return &g_01534ab0_.m_64[k]; %s return 0; }\nint f('%LOG)
   V.append(t)
V+=[x.replace('extern int g_0143156c_[]','extern void* g_0143156c_[]').replace('fn_00aa5d44(int,','fn_00aa5d44(void*,') for x in V]
r,D=bat.score('00a7be34',V,fl=['-O2']); print(r)
run('00a7be34',V,900)
s=src('00a7fe54')
q=open(S+'/keep/hz_00a7fe54.cpp').read()
b=q[q.index('int f('):]; w=b.replace('{ if','{ Gg* g = &g_01534ab0_; if',1); w=re.sub(r'g_01534ab0_\.','g->',w).replace('fn_00bc80a0(&g_01534ab0_, 0, sizeof(g_01534ab0_))','fn_00bc80a0(g, 0, sizeof(*g))')
w=w.replace('sizeof(g->','sizeof(g->')
d=re.sub(r'extern Gg g_01534ab0_;','Gg g_01534ab0_ = {0};',q)
e=q.replace('&g_01534ab0_.m_4;','(void*)((char*)&g_01534ab0_ + 4);')
run('00a7fe54',[q[:q.index('int f(')]+w,d,e,q.replace('g_01534ab0_.m_8 = &g_01534ab0_.m_4;','g_01534ab0_.m_8 = g_01534ab0_.m_4;'),q.replace('void* m_4; void* m_8;','struct Ln { void* a; void* b; } m_4;').replace('g_01534ab0_.m_4 = &g_01534ab0_.m_4; g_01534ab0_.m_8 = &g_01534ab0_.m_4;','g_01534ab0_.m_4.a = g_01534ab0_.m_4.b = &g_01534ab0_.m_4;')],400)
