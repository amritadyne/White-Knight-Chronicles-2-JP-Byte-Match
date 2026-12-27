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
for S1 in (s1,s1b):
 for t in ('float q = (%s) / (%s); float t = -q;'%(dt('d','n'),dt('n','n')),'float t = (%s) / (%s); t = -t;'%(dt('d','n'),dt('n','n'))):
  for ot in ('o[0] = p[0] + nx * t; o[1] = p[1] + ny * t; o[2] = p[2] + nz * t; o[3] = 1.0f;','o[0] = nx * t + p[0]; o[1] = ny * t + p[1]; o[2] = nz * t + p[2]; o[3] = 1.0f;','o[0] = p[0] + nx * t; o[1] = p[1] + ny * t; float z = p[2] + nz * t; o[3] = 1.0f; o[2] = z;','V4* w = (V4*)o; w->x = p[0] + nx * t; w->y = p[1] + ny * t; w->z = p[2] + nz * t; w->w = 1.0f;','V4* w = (V4*)o; w->x = nx * t + p[0]; w->y = ny * t + p[1]; w->z = nz * t + p[2]; w->w = 1.0f;'):
   for od in ('o','w','os'):
    if od=='w' and 'V4*' not in ot: continue
    e={'o':Oo,'w':['w->x','w->y','w->z'],'os':['((V4*)o)->x','((V4*)o)->y','((V4*)o)->z']}[od]
    for ty in ('const float*',):
     for order in (0,1):
      s2=' '.join([sb('a',A,e),sb('b',B,e),sb('c',C,e)])
      if order: s2=' '.join('float %s%s = %s - %s;'%(x,'xyz'[i],y[i],e[i]) for i in range(3) for x,y in (('a',A),('b',B),('c',C)))
      O.append((pre,' '.join([S1,t,ot,s2,s3,ds,R])))
G('00a81c58','const float* p, const float* A, const float* B, const float* C, float* o','PKfS0_S0_S0_Pf',O,'int',w=2600)
