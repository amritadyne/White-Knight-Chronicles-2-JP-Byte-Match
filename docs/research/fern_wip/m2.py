from k3 import *
print('-----')
fs=[]
T1=['struct T { int h; ~T() { @ } };','struct T { int h; void close() { @ } ~T() { close(); } };','struct T { int h; ~T() throw() { @ } };','struct Tb { int h; ~Tb() { @ } };\nstruct T : Tb { ~T() { } };','struct Tb { int h; ~Tb() { @ } };\nstruct T { Tb b; };','struct T { int h; int o() const { return h > 0; } ~T() { if (o()) { fn_01057b68(h); h = 0; } } };','struct T { int h; void close() { fn_01057b68(h); h = 0; } bool o() const { return h > 0; } ~T() { if (o()) close(); } };','struct T { int h; int get() const { return h; } ~T() { if (get() > 0) { fn_01057b68(get()); h = 0; } } };']
CL=['if (h > 0) { fn_01057b68(h); h = 0; }','if (h > 0) { int k = h; fn_01057b68(k); h = 0; }','union { u32 u; int* p; } x; x.p = &h; int* q = (int*)x.u; if (*q > 0) { fn_01057b68(*q); *q = 0; }','int k = h; if (k > 0) { fn_01057b68(k); h = 0; }','if (h <= 0) return; fn_01057b68(h); h = 0;','if (h > 0) { fn_01057b68(h); } else return; h = 0;']
CA=['p->~T(); fn_0002b8ec(k, q, 0);','p->~T(); Fr(k, q);','p->~T(); Fv(k, q);','De(p); Fv(k, q);','De(p); Fr(k, q);','De(p); K w = k; Fr(w, q);','if (p) p->~T(); fn_0002b8ec(k, q, 0);','const K& w = k; p->~T(); fn_0002b8ec(w, q, 0);']
for t,c,a,kk in itertools.product(T1,CL,CA,('struct K { u32 a, b, c; };','struct K { u32 a, b, c; K(int); K() {} };','struct K { u32 a; void* b; u32 c; };')):
    if '@' not in t and c!=CL[0]: continue
    fs.append('extern "C" long fn_01057b68(long);\n%s\nextern "C" void fn_0002b8ec(K, void*, u32);\nstatic inline void Fr(const K& k, void* p) { fn_0002b8ec(k, p, 0); }\nstatic inline void Fv(K k, void* p) { fn_0002b8ec(k, p, 0); }\n%s\ntemplate <class T> inline void De(T* p) { p->~T(); }\nextern "C" void @(void* q, K k, T* p) throw() { %s }\n'%(kk,t.replace('@',c),a))
r=G('00be792c',fs,D=24); print(r[3][-600:])
