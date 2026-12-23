import o4l; from o4l import *
OL=dict(C); C.clear()
for a,k in (('00d140f0','1'),('00d151c8','1'),('00d13748','0')):
  C[a]=[]
  for l,s in OL[a]:
    C[a].append((l+'x',s.replace('struct T : RO {','struct X : RO { virtual ~X() {} };\nstruct T : X {')))
    C[a].append((l+'n',s.replace('struct B0 { virtual ~B0() {} };\nstruct RO : B0 {','struct RO {').replace('struct T : RO {','struct X : RO { virtual ~X() {} };\nstruct T : X {')))
for a in ('00f29e60','00f2a1d0'):
  C[a]=[(l+k,s.replace('T::~T() {','T::~T() { Hk<E>& x = a; Hk<void*>& y = b;' if k=='r' else 'T::~T() { Hk<E>& x = a;').replace('i < a.n; i++) a[','i < x.n; i++) x[').replace('a.n','x.n').replace('a[i]','x[i]').replace('b.n','y.n' if k=='r' else 'b.n').replace('b[i]','y[i]' if k=='r' else 'b[i]')) for l,s in OL[a] for k in 'rs']
C['00f56fa8']=[(l+'f',s.replace('X*, O*','X&, O&').replace('X* x, O* o','X& x, O& o').replace('o->','o.')) for l,s in OL['00f56fa8']]+[(l+'g',s.replace('X*, O*','int, O&').replace('X* x, O* o','int x, O& o').replace('o->','o.')) for l,s in OL['00f56fa8']]
C['00b1a730']=[(l+'f',s.replace('extern "C" void fn_00b14080(void*, I*, void**);\n',ni('void','stub_00b14080','void*, I*, void**')).replace('fn_00b14080','stub_00b14080')) for l,s in OL['00b1a730']]
C['00af79bc']=[(l,s.replace('u64 go(int)','u64 go(u32)').replace('X*, int, Q*','X*, u32, Q*').replace('int id;','u32 id;').replace('X* b, int c','X* b, u32 c').replace('int* t; };\nstruct Y','u32* t; };\nstruct Y').replace('extern char* K1;\nextern char* K2;','extern char stub_K1[];\nextern char stub_K2[];').replace('(K1, K2)','(stub_K1, stub_K2)').replace('if (m & t->m) return stub','if (!(m & t->m)) return stub').replace('if (!(m & t->m)) return 0;','if (m & t->m) return 0;')) for l,s in OL['00af79bc']]
F('00f81ba0','struct T { '+vt(9,'int n()')+'int z[2]; float d; int y; int m; int w[5]; float* p; };\n','void @(T* t, float f, s16* id, u32 c, float* o)',*[f'{h} u32 m = (u32)f; float b; if (m <= k) {{ k = m; f -= (float)m; b = 1.0f - f; }} else {{ f = 1.0f; b = 0.0f; }} for (u32 i = 0; i < c; i++) {{ int j = {g}; if (j >= 0 && j < t->m) {{ *o++ = {e}; }} }}' for h in ('int n = t->n() - 1; f = f / t->d * (float)(u32)n; u32 k = n - 1;','u32 k = t->n() - 1; f = f / t->d * (float)k; k--;') for g in ('id[i]','*id++') for e in ('b * t->p[k * t->m + j] + f * t->p[k * t->m + t->m + j]','t->p[k * t->m + j] * b + t->p[k * t->m + (j + t->m)] * f','b * (&t->p[k * t->m])[j] + f * (&t->p[k * t->m])[j + t->m]')])
C['00f8b6d0']=[(l+k,s.replace('t->d = (ND**)fn_00bb31f0((t->n + 1) * 4);',r)) for l,s in OL['00f8b6d0'] for k,r in (('m','int m = t->n + 1; t->d = (ND**)fn_00bb31f0(m * 4);'),('n','t->d = new ND*[t->n + 1];'))]
C['00f01548']=OL['00f01548'][:1]+[(l+'t',s.replace('O* o = a[i];','O* o = a[i]; Ar<E*>& q = o->a;').replace('o->a.n','q.n').replace('o->a[j]','q[j]')) for l,s in OL['00f01548'][:1]]
C['00f01548']+=[(l+'l',s.replace('for (int k = 0; k < 2; k++) { Ar<O*>& a = k == 0 ? x->a : x->b;','Ar<O*>* p = &x->a; for (int k = 0; k < 2; k++, p = &x->b) { Ar<O*>& a = *p;')) for l,s in OL['00f01548'][:1]]
for a in ('00f2dde8','00de7af0','00df4a30'): C[a]=OL[a]
C['00f40450']=C40
C['00f2dde8']=C['00f2dde8']+[(l+'r',s.replace('return OK; } return BAD;','} else return BAD; return OK;')) for l,s in OL['00f2dde8']]
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,46)
    except Exception as e: print(a,'EXC',str(e)[:200])
