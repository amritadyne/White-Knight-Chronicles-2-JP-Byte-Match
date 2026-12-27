s0=open(__import__('os').environ['S']+'/u2/rk3.py').read()
exec(s0[:s0.index("try2('00b30ee8'")])
W=[]
for v in V[8:]:
  v=v.replace('struct G { void* s; u32 m_4; void* m_8; u32 q; u64 th; u32 port; u32 m_28; };','struct Ar { void* m_8; u32 q; u64 th; u32 port; u32 m_28; }; struct G { void* s; u32 m_4; Ar a; };').replace('g_01550c28_.m_8','g_01550c28_.a.m_8').replace('g_01550c28_.q','g_01550c28_.a.q').replace('g_01550c28_.th','g_01550c28_.a.th').replace('g_01550c28_.port','g_01550c28_.a.port').replace('&g_01550c28_.a.m_8, prio','&g_01550c28_.a, prio')
  W.append(v)
  # local pointer, all through it / partly
  body=v[v.index('int f(int prio)'):]; pre=v[:v.index('int f(int prio)')]
  for al in (0,1,2,3):
    b=body
    if al==0: b=b.replace('g_01550c28_.a.','p->').replace('&g_01550c28_.a','p').replace('{','{ Ar* p = &g_01550c28_.a;',1)
    if al==1: b=b.replace('&g_01550c28_.a, prio','p, prio').replace('&g_01550c28_.a.th','&p->th').replace('{','{ Ar* p = &g_01550c28_.a;',1)
    if al==2: b=b.replace('&g_01550c28_.a, prio','p, prio').replace('&g_01550c28_.a.th','&p->th').replace('{','{ Ar* p = &g_01550c28_.a;',1).replace('g_01550c28_.a.m_8 = ','p->m_8 = ')
    if al==3: 
      W.append(pre+'static inline '+b.replace('int f(int prio)','int ini(Ar* p, int prio)').replace('g_01550c28_.a.','p->').replace('&g_01550c28_.a','p').split('\n//')[0]+'\nint f(int prio) { return ini(&g_01550c28_.a, prio); }\n// as ._Z1fi 00b30ee8\n'); continue
    W.append(pre+b)
    W.append(pre+b.replace('u8 port = 1;','').replace('{','{ u8 port = 1;',1))
W=[w for w in W]
try2('00b30ee8',W,900)
