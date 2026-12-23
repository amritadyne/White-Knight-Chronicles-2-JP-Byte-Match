from hdr import *
G={'g1':'static inline vm_mat4 cp(const vm_mat4& m) { vm_mat4 r = m; return vm_mat4(r); }\n','g2':'static inline vm_mat4 cp(const vm_mat4& m) { return vm_mat4(m.c0, m.c1, m.c2, m.c3); }\n','g3':'static inline vm_mat4 cp(const vm_mat4& m) { vm_mat4 r = m; return r; }\n','g4':'static inline const vm_mat4 cp(vm_mat4 m) { return m; }\n'}
S1={0x9c870:'struct P { char p[160]; vm_mat4 m; }; struct T { char p[36]; P* f; };\nvm_mat4 fn_0009c870(T* t) { return cp(t->f->m); }',
0xb69b78:'struct P { char p[96]; vm_mat4 m; }; struct T { char p[16]; P* f_10; char q[12]; vm_mat4 a; vm_mat4 b; };\nvoid fn_00b69b78(T* t) { t->b = t->f_10 ? t->f_10->m * t->a : cp(t->a); }',
0xb69b79:'',
0x5367b4:'extern "C" vm_mat4* stub_005366c4(int);\nvm_mat4* fn_005367b4(int a, vm_mat4* o) { vm_mat4* r = stub_005366c4(a); *o = cp(*r); return r; }'}
del S1[0xb69b79]
for g,x in G.items(): print('#',g); run({'':[]},{a:x+b for a,b in S1.items()})
S2={0x5367b4:['extern "C" const vm_mat4& stub_005366c4(int);\nvoid fn_005367b4(int a, vm_mat4& o) { o = stub_005366c4(a); }','extern "C" const vm_mat4& stub_005366c4(int);\nvoid fn_005367b4(int a, vm_mat4& o) { o = cp(stub_005366c4(a)); }',
'extern "C" const vm_mat4& stub_005366c4(int);\nvm_mat4 fn_005367b4(vm_mat4& o, int a) { return cp(stub_005366c4(a)); }'],
0xb69b78:['struct P { char p[96]; vm_mat4 m; }; struct T { char p[16]; P* f_10; char q[12]; vm_mat4 a; vm_mat4 b; };\n'+x for x in ('void fn_00b69b78(T* t) { t->b = cp(t->f_10 ? t->f_10->m * t->a : t->a); }','static inline vm_mat4 g(T* t) { if (t->f_10) return t->f_10->m * t->a; return cp(t->a); }\nvoid fn_00b69b78(T* t) { t->b = cp(g(t)); }')]}
for a,bs in S2.items():
    for i,b in enumerate(bs):
        for g in ('g1','g2'): print(g,i,end=' ');run({'':[]},{a:G[g]+b})
