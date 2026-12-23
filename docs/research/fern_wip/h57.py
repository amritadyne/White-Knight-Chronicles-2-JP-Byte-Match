import h56; from h33 import *
G='''static inline T3 up(const vm_mat4& m) { T3 t; t.c0 = xyz(m.c0); t.c1 = xyz(m.c1); t.c2 = xyz(m.c2); t.c3 = xyz(m.c3); return t; }
static inline V3 xr(const vm_vec4& v) { return V3(v.m); }
static inline T3 ur(const vm_mat4& m) { T3 t; t.c0 = xr(m.c0); t.c1 = xr(m.c1); t.c2 = xr(m.c2); t.c3 = xr(m.c3); return t; }
struct NG { char p[96]; vm_mat4 w; inline const vm_mat4& g() const { return w; } inline vm_mat4 h() const { return w; } };
static inline vm_mat4 oi(const vm_mat4& m) { return mt(inv(up(m))); }
static inline vm_mat4 oj(const vm_mat4& m) { return mt(inv(ur(m))); }
'''
T={}
for bn,b in {'a':'return oi(n->w);','b':'return oj(n->w);','c':'return oi(n->g());','d':'return oi(n->h());','e':'vm_mat4 m = n->w; return oi(m);','f':'vm_mat4 m = n->g(); return oi(m);','g':'vm_mat4 m = n->g(); return oj(m);','h':'const vm_mat4& r = n->w; vm_mat4 m = r; return oi(m);','i':'const vm_mat4* r = &n->w; vm_mat4 m = *r; return oi(m);','j':'vm_mat4 m = n->w; T3 t = up(m); t = inv(t); return mt(t);','k':'return mt(inv(ur(n->g())));'}.items():
    T[bn]=h56.H+'}\n'+h56.PM+h56.REC+h56.NEG+h56.CLS+G+'extern "C" {\nvm_mat4 fn_00b65280(NG* n) { '+b+' }\n}\n'
if __name__=='__main__':
    go(0xb65280,T,12); from h33 import *
    open('build/try/ke/b7.cpp','w').write(T['g'])
