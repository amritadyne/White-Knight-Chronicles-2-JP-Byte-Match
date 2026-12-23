from h33 import *
q=open('build/try/ke/q6.cpp').read().split('\n')
QM='extern vu4 g_masks[16];\n#define Z VF4(0.0f)\n'+'\n'.join(l for l in q if l.startswith('static inline')).replace('void set(','void hk_quat_mat(')+'\n'
if __name__=='__main__':
    T={}
    T['a']=H+QM+'void fn_00c8ba00(hk_col* o, const hk_mat3& m);\nvoid fn_00c8963c(hk_mat3& o) { hk_col t; fn_00c8ba00(&t, o); hk_quat_mat(o, t); }\n}\n'
    T['b']=T['a'].replace('hk_mat3& o) { hk_col','hk_mat3* o) { hk_col').replace('&t, o)','&t, *o)').replace('mat(o, t)','mat(*o, t)')
    T['c']=T['b'].replace('&t, *o','&t, o').replace('const hk_mat3& m);','hk_mat3* m);')
    T['d']=T['a'].replace('void fn_00c8ba00(hk_col* o, const hk_mat3& m);','struct QT { hk_col v; void f(const hk_mat3&); };\nvoid fn_00c8ba00(hk_col& o, const hk_mat3& m);').replace('&t, o','t, o')
    go(0xc8963c,T,4); open('build/try/ke/63c.cpp','w').write(T['a'])
    from common import *; import struct
    o=Original();F=load_functions(); M={int(l[:8],16) for l in open('/home/user/land/build/check.log') if ' MATCH ' in l}
    toc=set()
    R=[]
    for a,n in F.items():
        if n<150 or a in M: continue
        w=struct.unpack('>%dI'%(n//4),o.read(a,n//4*4))
        s=sum(1 for x in w if x>>26==4 and x&63==42); nm=sum(1 for x in w if x>>26==4 and x&63==47); p=sum(1 for x in w if x>>26==4 and x&63==43)
        if s>=6 and nm>=3 and p>=4 and s%6==0: R.append((n,'%08x'%a,s//6))
    R.sort(); print(len(R)); print(*['%s/%d×%d'%(a,n,s) for n,a,s in R])
