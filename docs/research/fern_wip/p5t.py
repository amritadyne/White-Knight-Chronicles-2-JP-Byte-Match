import p5s; from p5s import *
PS=dict(C); C.clear()
for a in ('00c5fbc8','00c7ae30','00c81a78'):
  s=PS[a][0][1].replace('if (d[i]) { fn_00b2decc(d[i]); d[i] = 0; }','T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; }')
  C[a]=[('a',s.replace('n = 0; d = 0; cap = 0;','d = 0; cap = 0; n = 0;')),('b',s.replace('n = 0; d = 0; cap = 0;','cap = 0; n = 0; d = 0;'))]
for a in ('00ef7218','00ef7810'):
  s=PS[a][0][1].replace('struct L1 { virtual ~L1() {} };','struct L1 { virtual ~L1() {} '+' '.join(f'virtual void a{i}();' for i in range(5))+' };').replace('struct RO { virtual ~RO() {}','struct RO { virtual ~RO() {} '+' '.join(f'virtual void b{i}();' for i in range(6)))
  C[a]=[('a',s),('b',s.replace('struct RO {','struct B0 { virtual ~B0() {} };\nstruct RO : B0 {').replace('virtual ~RO() {} ','')),('c',s.replace('struct RO {','struct B0 { virtual ~B0() {} };\nstruct RO : B0 {'))]
s=PS['00f48ea8'][1][1]
s=s.replace('struct Hk { char* d; int n; int cap; char& op','template <class T> struct Hk { T* d; int n; int cap; T& op').replace('c2 : m, 1)','c2 : m, sizeof(T))').replace('Hk a, b;','Hk<int> a; Hk<char> b;').replace('y[108]; Hk a','y[108]; Hk<char> a').replace('Hk& a','Hk<char>& a').replace('Hk& b','Hk<char>& b')
C['00f48ea8']=[('a',s),('b',s.replace('s->a.ss(a.n);','Hk<int>& c = s->a; c.ss(a.n);'))]
import itertools
s=PS['00b5ed70'][1][1]
o=['n->a = fn_00b63da8(z);','n->b = bb;','n->c = cc;']
C['00b5ed70']=[(''.join(map(str,p)),s.replace(' '.join(o),' '.join(o[i] for i in p))) for p in itertools.permutations(range(3))]
C['00b5ed70']+=[('y'+''.join(map(str,p)),s.replace(' '.join(o),'void* w = fn_00b63da8(z); '+' '.join(o[i].replace('fn_00b63da8(z)','w') for i in p))) for p in itertools.permutations(range(3))]
s=PS['00d17860'][0][1]
C['00d17860']=[('a',s.replace('if (fn_00cb8954(m, d) <= m->n &&','int q = fn_00cb8954(m, d); if (q <= m->n &&')),('b',s.replace('ok','ok').replace('fn_00cb8954(m, d) <= m->n','!lt(m, fn_00cb8954(m, d))').replace('struct E {','static inline bool lt(M* m, int q) { return q > m->n; }\nstruct E {')),('c',s.replace('if (fn_00cb8954(m, d) <= m->n && fn_00cb88d8(m, d, 0)) {','if (fn_00cb8954(m, d) > m->n) goto x; if (fn_00cb88d8(m, d, 0)) {').replace('FR(e.a); }','x: FR(e.a); }'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in ('00c5fbc8','00c7ae30','00c81a78') else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,50)
    except Exception as e: print(a,'EXC',str(e)[:200])
