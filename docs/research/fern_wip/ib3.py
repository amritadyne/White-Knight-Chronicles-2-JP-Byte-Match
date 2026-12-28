from ib1 import *
b=open(S+'/hp/ib2.cpp').read(); b=rp(('arf(m_24.d, m_24.n, 16)','{ Ar<Ci>& L = m_24; arf(L.d, L.n, 16); }'),('static inline V4 mul_(','''static inline void mu2(hkV& d, const V4 a, const V4 b) { const V4 z = {0,0,0,0}; d.q = vec_madd(a, b, z); } static inline void mu3(hkV& d, const hkV& a, const hkV& b) { const V4 z = {0,0,0,0}; d.q = vec_madd(a.q, b.q, z); }
static inline V4 mu4(V4 a, V4 b) { V4 z; z = vec_xor(z, z); return vec_madd(a, b, z); } static inline V4 mu5(V4 a, V4 b) { return vec_madd(a, b, (V4){0,0,0,0}); }
static inline V4 mul_('''))(b)
A1='m_64.q = mul_(g_h, vec_add(a.a.q, a.b.q));'; A2='m_48.q = mul_(g_h, vec_sub(a.b.q, a.a.q));'; assert A1 in b and A2 in b
def V(d,op,x,y):
  e='vec_%s(%s, %s)'%(op,x,y); e2='vec_%s(%s, %s)'%(op,y,x) if op=='add' else e
  r=[]
  for q in dict.fromkeys((e,e2)):
    r+=['%s.q = %s(%s, %s);'%(d,f,p,o) for f in ('mul_','mu4','mu5') for p,o in (('g_h',q),(q,'g_h'))]
    r+=['%s.q = %s; %s.q = mul_(g_h, %s.q);'%(d,q,d,d),'{ hkV h; h.q = g_h; const V4 s = %s; %s.q = mul_(h.q, s); }'%(q,d),'{ hkV s; s.q = %s; hkV h; h.q = g_h; s.q = mul_(h.q, s.q); %s = s; }'%(q,d),'{ hkV s; s.q = %s; hkV h; h.q = g_h; %s.q = mul_(h.q, s.q); }'%(q,d),'{ hkV s; s.q = %s; s.q = mul_(g_h, s.q); %s = s; }'%(q,d),'mu2(%s, g_h, %s);'%(d,q),'{ hkV s; s.q = %s; mu3(%s, *(const hkV*)&g_h, s); }'%(q,d),'{ hkV s; s.q = %s; mu3(%s, s, *(const hkV*)&g_h); }'%(q,d),'{ hkV h; h.q = g_h; h.q = mul_(h.q, %s); %s = h; }'%(q,d),'{ V4 h = g_h; %s.q = mul_(h, %s); }'%(d,q)]
  return r
s=cds('00d87da8',b,[('a',A1,V('m_64','add','a.a.q','a.b.q')),('b',A2,V('m_48','sub','a.b.q','a.a.q')),('c','Cl(int a, int b)',['Cl(int a, void* b)','Cl(int a, unsigned long b)','Cl(int a, bool b)','Cl(int a, hkBool b)']),('d',': Cl(9, 0)',[': Cl(9, 0), m_24()'])],secs=90)
show(s); raw(s,n=0,m=30)
