from hdr import *
P0='struct P { char p[96]; vm_mat4 m; inline const vm_mat4& w() const { return m; } }; struct T { char p[16]; P* f_10; char q[12]; vm_mat4 a; vm_mat4 b; };\n'
L=['vm_mat4& fn_00b69b78(T* t) { return t->b = t->f_10 ? t->f_10->m * t->a : t->a; }',
'void fn_00b69b78(T* t) { t->b = t->f_10 ? t->f_10->w() * t->a : t->a; }',
'void fn_00b69b78(T* t) { vm_mat4 r(t->f_10 ? t->f_10->m * t->a : t->a); t->b = r; }',
'void fn_00b69b78(T* t) { vm_mat4 r = t->f_10 ? t->f_10->m * t->a : t->a; vm_mat4 s = r; t->b = s; }',
'static inline void set(T* t, const vm_mat4& m) { t->b = m; }\nvoid fn_00b69b78(T* t) { set(t, t->f_10 ? t->f_10->m * t->a : t->a); }',
'static inline void set(T* t, vm_mat4 m) { t->b = m; }\nvoid fn_00b69b78(T* t) { set(t, t->f_10 ? t->f_10->m * t->a : t->a); }',
'static inline vm_mat4 g(T* t) { return t->a; }\nvoid fn_00b69b78(T* t) { t->b = t->f_10 ? t->f_10->m * g(t) : g(t); }',
'static inline const vm_mat4& g(T* t) { return t->a; }\nvoid fn_00b69b78(T* t) { t->b = t->f_10 ? t->f_10->m * g(t) : g(t); }',
'void fn_00b69b78(T* t) { t->b = t->f_10 ? vm_mat4(t->f_10->m * t->a) : vm_mat4(t->a); }',
'void fn_00b69b78(T* t) { vm_mat4 a = t->a; t->b = t->f_10 ? t->f_10->m * a : a; }',
'static inline vm_mat4 g(T* t) { vm_mat4 r; if (t->f_10) r = t->f_10->m * t->a; else r = t->a; return r; }\nvoid fn_00b69b78(T* t) { t->b = g(t); }',
'static inline vm_mat4 g(T* t) { vm_mat4 r = t->a; if (t->f_10) return t->f_10->m * r; return r; }\nvoid fn_00b69b78(T* t) { t->b = g(t); }',
'void fn_00b69b78(T* t) { if (t->f_10) { t->b = t->f_10->m * t->a; } else { vm_mat4 r = t->a; t->b = r; } }',
'void fn_00b69b78(T* t) { if (t->f_10) { vm_mat4 r = t->f_10->m * t->a; t->b = r; return; } vm_mat4 r = t->a; t->b = r; }']
for i,b in enumerate(L): print(i,end=' '); run({'base':[]},{0xb69b78:P0+b})
