from hdr import *
P0='struct P { char p[160]; vm_mat4 m; }; struct T { char p[36]; P* f; };\n'
L=['vm_mat4 fn_0009c870(T* t) { return t->f->m; }','vm_mat4 fn_0009c870(T* t) { vm_mat4 r; r = t->f->m; return r; }','vm_mat4 fn_0009c870(T* t) { const vm_mat4& m = t->f->m; return vm_mat4(m.c0, m.c1, m.c2, m.c3); }',
'vm_mat4 fn_0009c870(T* t) { vm_mat4 r = t->f->m; return vm_mat4(r); }',
'vm_mat4 fn_0009c870(T* t) { vm_mat4 r; r.c0 = t->f->m.c0; r.c1 = t->f->m.c1; r.c2 = t->f->m.c2; r.c3 = t->f->m.c3; return r; }',
'static inline const vm_mat4& g(P* t) { return t->m; }\nvm_mat4 fn_0009c870(T* t) { return g(t->f); }','static inline vm_mat4 g(P* t) { return t->m; }\nvm_mat4 fn_0009c870(T* t) { return g(t->f); }']
il='    inline vm_mat4(const vm_mat4& o) : c0(o.c0), c1(o.c1), c2(o.c2), c3(o.c3) {}\n'
H={'base':[],'il':[(A,il)],'noA':[(A,'')],'noC':[(C,'')],'noCD':[(C,''),(D,'')],'noABCD':[(A,''),(B,''),(C,''),(D,'')],'noACD':[(A,''),(C,''),(D,'')],'noBCD':[(B,''),(C,''),(D,'')],'ilC':[(A,il),(C,'')]}
for i,b in enumerate(L):
    print('#',i); run(H,{0x9c870:P0+b})
