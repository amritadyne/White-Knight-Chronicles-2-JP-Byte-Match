
from h33 import *
from h43 import P as PP
P=PP.replace('WW','vsplat(w)')
SIG='''static inline vm_mat4 trp(const vm_mat4& m) { vf4 a = vec_mergeh(m.c0.m, m.c2.m); vf4 b = vec_mergeh(m.c1.m, m.c3.m); vf4 c = vec_mergel(m.c0.m, m.c2.m); vf4 d = vec_mergel(m.c1.m, m.c3.m); return vm_mat4(vm_vec4(vec_mergeh(a, b)), vm_vec4(vec_mergel(a, b)), vm_vec4(vec_mergeh(c, d)), vm_vec4(vec_mergel(c, d))); }
'''
T={}
# q in v12?, a1: +16 t, +32 s ; other vector params in f-regs
for i,(sg,pre) in enumerate([('vm_mat4* o, N2* n, vf4 u0, vf4 u1, vf4 u2, vf4 u3, vf4 u4, vf4 u5, vf4 u6, vf4 u7, vf4 u8, vf4 u9, vf4 u10','vf4 q = u10;'),('vm_mat4* o, N2* n','vf4 q = n->q;')]):
    for bn,b in {'a':'V3 s = n->s; V3 t = n->t; vm_mat4 m = app(m4(M3(q), t), s); *o = trp(m);','b':'V3 t = n->t; V3 s = n->s; vm_mat4 m = app(m4(M3(q), t), s); *o = trp(m);','c':'V3 s = n->s; V3 t = n->t; *o = trp(app(m4(M3(q), t), s));','d':'vm_mat4 m = app(m4(M3(q), n->t), n->s); *o = trp(m);'}.items():
        T[f'{i}{bn}']=H+'}\n'+P+SIG+'struct N2 { vf4 q; V3 t; V3 s; };\nextern "C" {\nvoid fn_00c7e11c('+sg+') { '+pre+' '+b+' }\n}\n'
if __name__=='__main__':
    go(0xc7e11c,T,8); open('build/try/ke/c7.cpp','w').write(T['1a'])
    from common import *; import struct
    o=Original();F=load_functions(); M={int(l[:8],16) for l in open('/home/user/land/build/check.log') if ' MATCH ' in l}
    R=[]
    for a,n in F.items():
        if a in M: continue
        w=struct.unpack('>%dI'%(n//4),o.read(a,n//4*4)); V=[x for x in w if x>>26==4]
        s12=sum(1 for x in V if x&63==44 and x>>6&31==12); s4=sum(1 for x in V if x&63==44 and x>>6&31==4 and (x>>16&31)!=(x>>11&31))
        if s12 and s4: R.append((n,'%08x'%a,s12,s4))
    R.sort(); print(len(R)); print(*['%s/%d:%d,%d'%(a,n,x,y) for n,a,x,y in R[:70]])
