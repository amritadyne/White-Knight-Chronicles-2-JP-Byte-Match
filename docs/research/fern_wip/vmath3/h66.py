from h33 import *
T={}
for i,b in enumerate(['a->n = stub_000bc0e0(a->p, p);','V n = stub_000bc0e0(a->p, p); a->n = n;','vm_vec4 n = stub_000bc0e0(a->p, p); a->n = n;']):
  for kn,k in {'m':'(vf4)(vu4)vec_sl(vec_splat_u32(-1), vec_splat_u32(-1))','z':'VF4(-0.0f)'}.items():
   for j,c in enumerate(['a->x = vm_vec4(vec_madd(a->n.m, a->n.m, KK)); a->y = vm_vec4(vec_splat(dot3(a->q.m, a->q.m), 0));','vm_vec4 q = a->q; a->x.m = vec_madd(a->n.m, a->n.m, KK); a->y.m = vec_splat(dot3(q.m, q.m), 0);']):
    T[f'{i}{kn}{j}']=H.replace('extern "C" {','extern "C" {')+'}\nstruct A { vm_vec4 p, q, n, r[5], x, y; };\nextern "C" { static __attribute__((noinline)) vm_vec4 stub_000bc0e0(const vm_vec4& v, const vm_vec4* w) { vm_vec4 r; __asm__ volatile ("" : "=v"(r.m) : "r"(&v), "r"(w)); return r; }\nstatic __attribute__((noinline)) void stub_000bc164(A* a, vf4 v) { __asm__ volatile ("" : : "r"(a), "v"(v)); }\nvoid fn_000bcd60(A* a, const vm_vec4* p, const vm_vec4* q, vf4 u, vf4 v) { a->p = *p; a->q = *q; '.replace('typedef','')+b.replace('V n','vm_vec4 n')+' '+c.replace('KK',k)+' stub_000bc164(a, v); }\n}\n'
go(0xbcd60,T,4); R=sorted(E3(0xbcd60,T)); open('build/try/ke/bc.cpp','w').write(T[R[0][1]])
t=open('build/try/ke/w.cpp').read(); hd=t[:t.index('int fn_0001f63c')]
T={}
for ty in ('E*','void*'):
  hh=hd.replace('static void*','static E*').replace('{ void* r;','{ E* r;').replace('extern "C" {','struct E { char p[48]; vf4 v; char q[20]; float f; };\nextern "C" {',1)
  for i,b in enumerate(['E* e = stub_000197e4(a, b); if (!e) { e = stub_0001983c(a, b); if (!e) return 0; } e->f = f; e->v = v; return 1;','E* e = stub_000197e4(a, b); if (!e) e = stub_0001983c(a, b); if (!e) return 0; e->f = f; e->v = v; return 1;','E* e = stub_000197e4(a, b); if (!e) e = stub_0001983c(a, b); if (e) { e->f = f; e->v = v; return 1; } return 0;','E* e; if ((e = stub_000197e4(a, b)) || (e = stub_0001983c(a, b))) { e->f = f; e->v = v; return 1; } return 0;']):
    for r in ('int','bool'):
      T[f'{ty[0]}{i}{r}']=hh+f'{r} fn_0001f63c(int a, int b, vf4 v, float f) {{ {b} }}\n}}\n'.replace('vf4','vector float')
      T[f'{ty[0]}{i}{r}']=T[f'{ty[0]}{i}{r}'].replace('vf4','vector float')
go(0x1f63c,T,5)
