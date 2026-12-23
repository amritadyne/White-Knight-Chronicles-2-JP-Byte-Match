from h33 import *
ST='''extern "C" { static __attribute__((noinline)) vm_vec4 stub_000bc0e0(vf4 v) { vm_vec4 r; __asm__ volatile ("" : "=v"(r.m) : "v"(v)); return r; }
static __attribute__((noinline)) void stub_000bc164(A* a, vf4 v) { __asm__ volatile ("" : : "r"(a), "v"(v)); }
'''
T={}
SG={'p':('void F(A* a, const vm_vec4* p, const vm_vec4* q, vf4 u, vf4 v)','*p','*q'),'r':('void F(A* a, const vm_vec4& p, const vm_vec4& q, vf4 u, vf4 v)','p','q')}
for (sn,(sg,p,q)),(kn,k),st in itertools.product(SG.items(),{'m':'(vf4)vec_sl(vec_splat_u32(-1), vec_splat_u32(-1))','z':'VF4(-0.0f)','0':'VF4(0.0f)'}.items(),('m','v')):
  for i,b in enumerate(['a->p = P; a->q = Q; a->n = stub_000bc0e0(u);','a->p = P; a->q = Q; a->n = stub_000bc0e0(u);','a->p = P; a->q = Q; vm_vec4 n = stub_000bc0e0(u); a->n = n;']):
    for j,c in enumerate(['a->x.m = vec_madd(a->n.m, a->n.m, KK); a->y.m = vec_splat(dot3(a->q.m, a->q.m), 0);','vf4 w = a->q.m; a->x.m = vec_madd(a->n.m, a->n.m, KK); a->y.m = vec_splat(dot3(w, w), 0);']):
      A='struct A { vm_vec4 p, q, n, r[5], x, y; };\n' if st=='v' else 'struct V4 { vf4 m; };\nstruct A { V4 p, q, n, r[5], x, y; };\n'
      t=H+'}\n'+A+ST+sg.replace('F(','fn_000bcd60(')+' { '+b.replace('P;',p+';').replace('(P)','('+p+')').replace('Q;',q+';')+' '+c.replace('KK',k)+' stub_000bc164(a, v); }\n}\n'
      if st=='m': t=t.replace('vm_vec4','V4')
      T[f'{sn}{kn}{st}{i}{j}']=t
go(0xbcd60,T,6); R=sorted(E3(0xbcd60,T)); open('build/try/ke/bc.cpp','w').write(T[R[0][1]])
