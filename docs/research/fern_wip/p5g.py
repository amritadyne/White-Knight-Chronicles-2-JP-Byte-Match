import p5f; from p5f import *
PF=dict(C); C.clear()
for a in ('00dd5870','00dd5e40'):
  C[a]=[(l,s.replace('virtual ~stub_B0() { fn_00d84788(this); }','virtual ~stub_B0();')) for l,s in PF[a][1:2]]
for a in ('00e418e8','00e0bed8'):
  C[a]=[(l,s.replace(HK1,'extern "C" void fn_00c86620(void*, int);\ntemplate <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } void push(const T& t) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n] = t; n++; } };\n')) for l,s in PF[a]]
C['00b1154c']=[(l,s.replace('void fn_00b112d0(','void stub_00b112d0(')) for l,s in PF['00b1154c']]
s=PE['00d15508'][0][1]
C['00d15508']=[('b',s.replace('fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((T*)p)->size, 5);','RO* q = (RO*)p; fn_00c8f930(tls_00bdd1b0_0.f_0, q, q->size, 5);')),('c',s.replace('Hk<E>& x = a; ','').replace('x.n','a.n').replace('x[i]','a[i]')),('d',s.replace('if (p && bp) fn','if (bp && p) fn'))]
C['00d83850']=[]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,44)
    except Exception as e: print(a,'EXC',str(e)[:200])
