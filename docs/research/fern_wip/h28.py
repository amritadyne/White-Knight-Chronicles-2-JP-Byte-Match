import itertools,re
from h18 import *
def E3(a,T):
    r=compile_texts(T,{k:P.flags_at(a) for k in T}); out=[]
    for k,q in r.items():
        if isinstance(q,str) or q is None: out.append((9e9,k,(q or '')[-160:])); continue
        ob=Object(q)
        for n,sec,st,sz in ob.functions():
            if n==f'.fn_{a:08x}':
                s=R_.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); out.append((0 if s[2] else s[0],k,sz))
    return sorted(out)
if __name__=='__main__':
    x=open('build/try/ke/e10.cpp').read()
    A1=re.search(r"    v13 = .*\n.*f_80 = v12;\n",x).group(); A2=x[x.index('    v82 = '):x.index('    FIELD(vec, (&a0->f_50), 32)')]
    R1=x[x.index('    v31 = '):x.index('    v38 = ')]
    P3=list(itertools.permutations(range(3))); L=['f_60','f_70','f_80']
    def cp(a,vs,o1,o2): return ' '.join(f'{vs[i]} = ((const hk_mat3*){a})->col({i}).v;' for i in o1)+' '+' '.join(f'(&l)->{L[i]} = {vs[i]};' for i in o2)+'\n'
    T={}
    ns={'n0':R1,'n1':'v32 = vec_madd(v1, vec_splat(hk_rsqrt(v14), 0), (vector float){0, 0, 0, 0});\n v31 = vec_madd(v0, vec_splat(hk_rsqrt(v12), 0), (vector float){0, 0, 0, 0});\n (&l)->f_30 = v31; (&l)->f_40 = v32;\n','n2':'v31 = vec_madd(v0, vec_splat(hk_rsqrt(v12), 0), (vector float){0, 0, 0, 0});\n (&l)->f_30 = v31; v32 = vec_madd(v1, vec_splat(hk_rsqrt(v14), 0), (vector float){0, 0, 0, 0});\n (&l)->f_40 = v32;\n',
    'n3':R1.replace('(&l)->f_30 = v31;\n    (&l)->f_40 = v32;','(&l)->f_40 = v32;\n    (&l)->f_30 = v31;')}
    for n,o1,o2 in itertools.product(ns,P3,P3):
        T[f'{n}{o1}{o2}']=x.replace(A1,cp('a1',['v13','v11','v12'],o1,o2)).replace(A2,cp('a2',['v82','v84','v83'],o1,o2)).replace(R1,ns[n])
    T={}
    def pr(a,vs,o,u): return ' '.join((f'(&l)->{L[i]} = ((const hk_mat3*){a})->col({i}).v;' if u else f'{vs[i]} = ((const hk_mat3*){a})->col({i}).v; (&l)->{L[i]} = {vs[i]};') for i in o)+'\n'
    for n,o1,o2,u in itertools.product(ns,P3,P3,(0,1,2)):
        y=x.replace(A1,pr('a1',['v13','v11','v12'],o1,u)).replace(A2,pr('a2',['v82','v84','v83'],o2,u)).replace(R1,ns[n])
        if u: y=y.replace('hk_rot_inv(v13,','hk_rot_inv((&l)->f_60,').replace('hk_rot_inv(v82,','hk_rot_inv((&l)->f_60,')
        if u==2: y=y.replace(', v38);',', (&l)->f_50);')
        T[f'{n}{o1}{o2}{u}']=y
    r=E3(0xe609b4,T)
    for z in r[:6]: print(z)
    open('build/try/ke/e13.cpp','w').write(T[r[0][1]])
