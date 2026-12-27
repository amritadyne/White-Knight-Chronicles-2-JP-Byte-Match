exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
def sb(r,a,b): return ' '.join('float %s%s = %s - %s;'%(r,'xyz'[i],a[i],b[i]) for i in range(3))
def cr(r,a,b): 
  a=[a+k for k in 'xyz'];b=[b+k for k in 'xyz']
  return ' '.join('float %s%s = %s * %s - %s * %s;'%(r,'xyz'[i],a[(i+1)%3],b[(i+2)%3],a[(i+2)%3],b[(i+1)%3]) for i in range(3))
def dt(a,b): return ' + '.join('%s%s * %s%s'%(a,k,b,k) for k in 'xyz')
AR=lambda n:['%s[%d]'%(n,i) for i in range(4)]
P,A,B,C,Oo=[AR(x) for x in 'pABCo']
pre='''static inline void vs(float* o, float x, float y, float z, float w) { o[0] = x; o[1] = y; o[2] = z; o[3] = w; }
struct V4 { float x, y, z, w; V4() {} V4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} }; struct V3 { float x, y, z; };
static inline V3 gg(const float* a, const float* b) { V3 r = { a[0] - b[0], a[1] - b[1], a[2] - b[2] }; return r; }
'''
R='if (d1 >= 0.0f && d2 >= 0.0f && d3 >= 0.0f) return 1; if (d1 <= 0.0f && d2 <= 0.0f && d3 <= 0.0f) return 1; return 0;'
ds='float d1 = %s, d2 = %s, d3 = %s;'%(dt('n','i'),dt('n','j'),dt('n','k'))
s1=' '.join([sb('u',B,A),sb('v',C,A),cr('n','u','v'),sb('d',P,A)])
s1b=' '.join([sb('d',P,A),sb('u',B,A),sb('v',C,A),cr('n','u','v')])
s3=' '.join([cr('i','a','b'),cr('j','b','c'),cr('k','c','a')])

G1='(d1 >= 0.0f && d2 >= 0.0f && d3 >= 0.0f)'; L1='(d1 <= 0.0f && d2 <= 0.0f && d3 <= 0.0f)'
e=['w->x','w->y','w->z']
s2=' '.join([sb('a',A,e),sb('b',B,e),sb('c',C,e)])
QT='float q = (%s) / (%s); float t = -q;'%(dt('d','n'),dt('n','n'))
for sg in (0,1):
 for ot in ('V4* w = (V4*)o; o[0] = p[0] + nx * t; o[1] = p[1] + ny * t; o[2] = p[2] + nz * t; o[3] = 1.0f;','V4* w = (V4*)o; o[0] = nx * t + p[0]; o[1] = ny * t + p[1]; o[2] = nz * t + p[2]; o[3] = 1.0f;'):
  for R in ('return %s || %s;'%(G1,L1),'if (%s || %s) return 1; return 0;'%(G1,L1),'if (%s || %s) return 1; else return 0;'%(G1,L1),'int r = 0; if (%s || %s) r = 1; return r;'%(G1,L1),'if (!%s && !%s) return 0; return 1;'%(G1,L1),'if (%s) return 1; else if (%s) return 1; else return 0;'%(G1,L1),'if (%s) return 1; return %s;'%(G1,L1),'return %s ? 1 : %s;'%(G1,L1),'if (%s) return 1; return %s ? 1 : 0;'%(G1,L1),'return (%s || %s) ? 1 : 0;'%(G1,L1),'bool r = %s; if (!r) r = %s; return r;'%(G1,L1),'if (d1 >= 0.0f) if (d2 >= 0.0f) if (d3 >= 0.0f) return 1; if (d1 <= 0.0f) if (d2 <= 0.0f) if (d3 <= 0.0f) return 1; return 0;'):
   O.append((pre,' '.join([(s1b if sg else s1),QT if 1 else 'float t = (%s) / (%s); t = -t;'%(dt('d','n'),dt('n','n')),ot,s2,s3,ds,R])))
for rt in ('int','bool'): G('00a81c58','const float* p, const float* A, const float* B, const float* C, float* o','PKfS0_S0_S0_Pf',O,rt,w=1600)
