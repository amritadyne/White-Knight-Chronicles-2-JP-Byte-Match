from hdr import *
G='static inline vm_mat4 c1(const vm_mat4& m) { vm_mat4 r = m; return vm_mat4(r); }\nstatic inline vm_mat4 c2(const vm_mat4& m) { return vm_mat4(m.c0, m.c1, m.c2, m.c3); }\nstatic inline vm_mat4 c3(const vm_mat4& m) { return m; }\nextern "C" vm_mat4& stub_005366c4(int);\nextern "C" vm_mat4* stubp_005366c4(int);\n'
import itertools
L=[]
for rt,rv in (('vm_mat4&','t'),('vm_mat4*','&t'),('int','(int)&t'),('const vm_mat4&','t')):
    for ty,ac in (('vm_mat4&','o'),('vm_mat4*','*o')):
        for e in ('t','c1(t)','c3(t)','c2(t)','c1(c1(t))'):
            L.append(f'{rt} fn_005367b4(int a, {ty} o) {{ vm_mat4& t = stub_005366c4(a); {ac} = {e}; return {rv}; }}')
for i,b in enumerate(L): print(i,end=' ');run({'':[]},{0x5367b4:G+b})
