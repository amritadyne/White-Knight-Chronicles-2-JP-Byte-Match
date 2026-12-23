import o4h; from o4h import *
OLD=dict(C); C.clear()
C['00e03978']=[(l+k,s.replace('d[n++] = x;',r)) for l,s in OLD['00e03978'][:2] for k,r in (('a','T* p = d + n; n++; *p = x;'),('b','int k = n; n = k + 1; d[k] = x;'),('c','T& r = d[n++]; r = x;'),('d','d[n] = x; n = n + 1;'))]
C['00e03978']+=[(l+k,s.replace('t->a.push2(e); t->c = 1;',r).replace('t->a.push(e); t->c = 1;',r)) for l,s in OLD['00e03978'][:2] for k,r in (('x','H2<E*>& a = t->a; a.push2(e); t->c = 1;'),('y','H2<E*>& a = t->a; a.push3(e); t->c = 1;'),('z','t->a.push3(e); t->c = 1;'))]
C['00f9de28']=[(l+k,s.replace('if (a->d[i] != v)','if (a->d[i] == v)').replace('if (c < k) { int m = c * 2; fn_010571c4(this, k < m ? m : k, 4); }',r)) for l,s in OLD['00f9de28'][:1] for k,r in (('a','if (k > c) { int m = k; if (k < c * 2) m = c * 2; fn_010571c4(this, m, 4); }'),('b','if (k > c) { int m = c * 2; fn_010571c4(this, k > m ? k : m, 4); }'))]
C['00fcdf68']=[(l+k,s.replace('stub_00fce0c8(void*, int, int)','stub_00fce0c8(void*, %s, %s)'%(k,k))) for l,s in OLD['00fcdf68'] for k in ('u32','void*')]
C['00fcdf68']=[(l,s.replace('int* d;','void** d;').replace('int* o = ','void** o = ').replace('(int*)fn','(void**)fn').replace('int* v','void** v').replace('int* w','void** w').replace('!= -1','!= (void*)-1') if 'void*, void*, void*' in s else s.replace('int* d;','u32* d;').replace('int* o = ','u32* o = ').replace('(int*)fn','(u32*)fn').replace('int* v','u32* v').replace('int* w','u32* w').replace('!= -1','!= 0xffffffff')) for l,s in C['00fcdf68']]
C['00dea528']=[(l+k,s.replace('while (h->k > 22)',r).replace('u16 k;',q)) for l,s in OLD['00dea528'] for k,r,q in (('a','while ((int)h->k > 22)','u16 k;'),('b','while (h->g() > 22)','u16 k; int g() const { return k; }'),('c','while (h->k - 22 > 0)','u16 k;'))]
AB='struct Bx { vf mn, mx; };\nstruct T { int z[6]; Ar<vf> a; int y[6]; float r; };\nextern "C" void fn_00c8dfb4(void*, void*, vf*);\n'
F('00dd4f08',VV+'struct Vc { vf q; void set(float a, float b, float c) { union { vf v; float f[4]; int w[4]; } u; %s u.w[3] = 0; q = u.v; } };\n'%'u.f[0] = a; u.f[1] = b; u.f[2] = c;'+AB.replace('vf mn, mx','Vc mn, mx'),'void @(T* t, void* m, float tol, Bx* o)',*[f'{i} Ar<vf>& l = t->a; for (int i = 0; i < l.n; i++) {{ vf v; fn_00c8dfb4(&v, m, &l[i]); o->mn.q = __builtin_altivec_vminfp(o->mn.q, v); o->mx.q = __builtin_altivec_vmaxfp(o->mx.q, v); }} union {{ vf v; float f[4]; }} r; r.f[0] = t->r + tol; vf s = (vf)__builtin_altivec_vspltw((__vector int)r.v, 0); o->mn.q = __builtin_altivec_vsubfp(o->mn.q, s); o->mx.q = __builtin_altivec_vaddfp(o->mx.q, s);' for i in ('float k = 3.40282e+38f; o->mn.set(k, k, k); o->mx.set(-k, -k, -k);','Vc& a = o->mn; Vc& b = o->mx; a.set(3.40282e+38f, 3.40282e+38f, 3.40282e+38f); b.set(-3.40282e+38f, -3.40282e+38f, -3.40282e+38f);')])
for a in ('00cf40f0','00cf4258'):
  s=OLD[a][0][1]
  C[a]=[]
  for k,d in (('p','static void addAll(T* t, X* x)'),('q','static void addAll(T& t, X& x)')):
    C[a].append((k,s.replace('void addAll(X* x)',d).replace('add(a.d[i], 0); }','%sadd(a.d[i], 0); }'%('t->' if k=='p' else 't.')).replace('x->all(a)','x->all(a)' if k=='p' else 'x.all(a)').replace('addAll(x);','addAll(this, x);' if k=='p' else 'addAll(*this, *x);')))
  C[a].append(('r',s.replace('X* x) { if (x) addAll(x); }','X* x) { T* t = this; if (x) t->addAll(x); }')))
  C[a].append(('s',s.replace('M() : u(0) {}','M() : u(0), s() {}').replace('struct T : M {','struct M2 : M { virtual ~M2(); };\nstruct T : M {')))
  C[a].append(('t',s.replace('void addAll(X* x) {','void addAll(X* x) { T* t = this;').replace('add(a.d[i], 0); }','t->add(a.d[i], 0); }')))
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,1,40)
    except Exception as e: print(a,'EXC',str(e)[:200])
