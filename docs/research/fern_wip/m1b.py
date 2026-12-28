from k3 import *
print('-----')
# struct by value + close; union copies
fs=[]
A={'a':'w.a = v.a;','b':'w.b = v.b;','c':'w.c = v.c;'}
for vs,cp_,call,rs in itertools.product(('u32 a, b, c;','union { struct { u32 a, b, c; }; };','union { u32 a; void* pa; }; u32 b, c;','u32 a; union { u32 b; void* pb; }; u32 c;','u32 a, b; union { u32 c; void* pc; };','union { u32 a; void* pa; }; union { u32 b; void* pb; }; union { u32 c; void* pc; };'),
  ('','V(const V& o) { a = o.a; b = o.b; c = o.c; }','V(const V& o) : b(o.b), c(o.c) { a = o.a; }','V(const V& o) { b = o.b; a = o.a; c = o.c; }','V(const V& o) { c = o.c; b = o.b; a = o.a; }'),
  ('fn_0002b8ec(v, p, 0);','V w = v; fn_0002b8ec(w, p, 0);','V w(v); fn_0002b8ec(V(w), p, 0);','V w; w = v; fn_0002b8ec(w, p, 0);','k(v, p);','k2(v, p);'),('if (*fd > 0) { fn_01057b68(*fd); *fd = 0; }','int n = *fd; if (n > 0) { fn_01057b68(n); *fd = 0; }')):
    if ' : b' in cp_ and 'union' in vs: continue
    fs.append('extern "C" long fn_01057b68(long);\nstruct V { %s V() {} %s };\nextern "C" void fn_0002b8ec(V v, void* p, int z);\nstatic inline void k(V v, void* p) { fn_0002b8ec(v, p, 0); }\nstatic inline void k2(const V& v, void* p) { fn_0002b8ec(v, p, 0); }\nextern "C" void @(void* p, V v, int* fd) throw()\n{\n    %s\n    %s\n}\n'%(vs,cp_,rs,call))
    if not cp_: fs[-1]=fs[-1].replace('V() {} ','')
r=G('00be792c',fs,D=24); print(r[3][-560:])
