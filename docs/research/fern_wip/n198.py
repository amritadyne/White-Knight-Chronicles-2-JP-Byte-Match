import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00d820e0'; s=open('src/game/hklock_00d95c70.cpp').read().replace('00d95c70',a); i=s.index('struct P_'+a); H=s[:i]; J=[]
A=lambda s:s.replace('_X','_'+a)
for rt,rv in (('hkB_X','r'),('u32','r'),('int','r & 1'),('bool','r')):
 for rd_ in ('bool r = false;','u32 r = 0;','int r = 0;','hkB_X r = false;'):
  for st in ('if (fn_00da39f8((i << (32 - t->bits)) | q, s, f, &k[j++]) == 1) r = 1;','r |= fn_00da39f8((i << (32 - t->bits)) | q, s, f, &k[j++]) == 1;'):
   for pp in ('Hk_X<P_X>& p = t->p;',''):
    b='%s int o = 0; for (int i = 0; i < p.n; i++) { p[i].o = o; o += p[i].n; } Hk_X<u16>& k = t->k; k.ss(o); u32 f = m != 5; %s int j = 0; for (int i = 0; i < p.n; i++) for (int q = 0; q < p[i].n; q++) { %s } t->m = m; t->b = 1; return %s;'%(pp,rd_,st,rv)
    if not pp: b=b.replace('p.n','t->p.n').replace('p[i]','t->p[i]')
    J.append((A(H+'struct hkB_X { char v; hkB_X() {} hkB_X(bool b) : v(b) {} operator bool() const { return v != 0; } }; struct P_X { int z[5]; int n; int y[13]; int o; int w[4]; }; struct T_X { int z[5]; u8 b; int y[38]; int bits; Hk_X<P_X> p; int w[2]; Hk_X<u16> k; u8 m; };\nextern "C" int fn_00da39f8(u32, void*, u32, u16*);\n%s f_X(T_X* t, void* s, int m) { %s }\n'%(rt,b)),(rt,rd_,st[:5],pp)))
sy='_Z10f_%sP11T_%sPvi'%(a,a); sy=sy.replace('P11T_','P10T_')
R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:5])
a='00dc2bb0'; s=open('src/game/hkpMultiSphereAgent_closest.cpp').read().replace('fn_00dc2958','fn_'+a); J=[]
s=s.replace('virtual void linearCast(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpCdPointCollector&, hkpCdPointCollector*);','virtual void w24(); virtual void linearCast(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpCdPointCollector&);').replace('e->agent->getClosestPoints','e->agent->linearCast')
o=re.search(r'    setTransformedPos\(ms[^\n]*\n',s)[0]
AD='static inline void rot(vector float& o, const hkTransform& m, const hkVector4& p) { vector float x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); vector float zero = (vector float){0.0f, 0.0f, 0.0f, 0.0f}; x = vec_madd(x, m.col(0).v, zero); y = vec_madd(y, m.col(1).v, x); z = vec_madd(z, m.col(2).v, y); o = z; }\n'
s=s.replace('extern "C" void fn_',AD+'extern "C" void fn_',1)
SR=('ms.transform.t','a.motion->transform.t'),('ms.swept.c0','a.motion->swept.c0'),('ms.swept.c1','a.motion->swept.c1')
for pm in itertools.permutations(range(3)):
  for k in (0,1):
    n='    vector float d; rot(d, ms.transform, p); '
    if k==0: n+=' '.join('%s.v = vec_add(%s.v, d);'%SR[q] for q in pm)
    else: n+=' '.join('vector float t%d = vec_add(%s.v, d);'%(q,SR[q][1]) for q in pm)+' '+' '.join('%s.v = t%d;'%(SR[q][0],q) for q in pm)
    J.append((s.replace(o,n+'\n'),(pm,k)))
sy='fn_'+a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:8])
