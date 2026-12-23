import h63; from h33 import *
T={}
SC={'g':'vm_vec4 x = mulf(o.c0, vec_splat(s.m, 0)), y = mulf(o.c1, vec_splat(s.m, 1)), w = mulf(o.c2, vec_splat(s.m, 2)); o.c0 = x; o.c1 = y; o.c2 = w;',
'h':'sc3(o, s);','k':'o = app(o, s);','p':'vm_vec4* c = &o.c0; vm_vec4 x = mulf(c[0], vec_splat(s.m, 0)), y = mulf(c[1], vec_splat(s.m, 1)), w = mulf(c[2], vec_splat(s.m, 2)); c[0] = x; c[1] = y; c[2] = w;',
'u':'up(o, sm(up3(o), s));'}
X='''struct M4 { vm_vec4 c0, c1, c2; };
static inline M4 sm(const M4& m, V3 s) { M4 r; r.c0 = mulf(m.c0, vec_splat(s.m, 0)); r.c1 = mulf(m.c1, vec_splat(s.m, 1)); r.c2 = mulf(m.c2, vec_splat(s.m, 2)); return r; }
static inline M4 up3(const vm_mat4& m) { M4 r; r.c0 = m.c0; r.c1 = m.c1; r.c2 = m.c2; return r; }
static inline void up(vm_mat4& m, const M4& r) { m.c0 = r.c0; m.c1 = r.c1; m.c2 = r.c2; }
static inline void sc3(vm_mat4& m, V3 s) { vf4 x = vec_splat(s.m, 0), y = vec_splat(s.m, 1), z = vec_splat(s.m, 2); vf4 a = vec_madd(m.c0.m, x, VF4(0.0f)); vf4 b = vec_madd(m.c1.m, y, VF4(0.0f)); vf4 c = vec_madd(m.c2.m, z, VF4(0.0f)); m.c0.m = a; m.c1.m = b; m.c2.m = c; }
'''
ST='''extern "C" { static __attribute__((noinline)) V3 stub_000ba014(const SV& v) { V3 r; __asm__ volatile ("" : "=v"(r.m) : "r"(&v)); return r; }
static __attribute__((noinline)) Q stub_000ba088(const SV& v) { Q r; __asm__ volatile ("" : "=v"(r.m) : "r"(&v)); return r; } }
'''
for sn,st in {'f':None,'s':ST}.items():
  for (qn,q),(kn,k),(dn,d),(rn,r) in itertools.product(h63.Q.items(),SC.items(),{'c':h63.D,'n':h63.h62.D2}.items(),{'r':('vm_mat4& F(vm_mat4& o, const TR* a)','return o;'),'p':('vm_mat4* F(vm_mat4& o, const TR* a)','return &o;'),'v':('vm_mat4 F(const TR* a)','return o;')}.items()):
    b=q+(' vm_mat4 o; ' if rn=='v' else ' ')+'o = m4(M3(QQ), t); V3 s = cv(a->s); '.replace('QQ','q' if qn=='2' else 'q.m')+k+' '+r[1]
    if st: d=d.replace('V3 fn_000ba014(const SV& v);\nQ fn_000ba088(const SV& v);\n',st); c=h63.C.replace('fn_','stub_'); b=b.replace('fn_','stub_')
    else: d=d.replace('V3 fn_','extern "C" V3 fn_').replace('\nQ fn_','\nextern "C" Q fn_'); c=h63.C
    T[sn+qn+kn+dn+rn]=H+'}\n'+h63.PM+d+c+X+'extern "C" {\n'+r[0].replace('F(','fn_000bb134(')+' { '+b+' }\n}\n'
if __name__=='__main__':
    go(0xbb134,T,10); R=sorted(E3(0xbb134,T)); open('build/try/ke/bb.cpp','w').write(T[R[0][1]])
