import pickle,os,re
from h18 import *
r=pickle.load(open(os.environ['S']+'/vl.pkl1','rb')); a=0xe896cc; y=r[a,'1_lib'][1]; y=y if 'wkc2_vmath' in y else y.replace('extern "C" {','extern "C" {\n#include "wkc2_vmath.h"',1)
i=y.index('void fn_00e896cc('); 
def E3(a,T):
    r=compile_texts(T,{k:P.flags_at(a) for k in T}); out=[]
    for k,q in r.items():
        if isinstance(q,str) or q is None: out.append((9e9,k,(q or '')[-160:])); continue
        ob=Object(q)
        for n,sec,st,sz in ob.functions():
            if n==f'.fn_{a:08x}':
                s=R_.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); out.append((0 if s[2] else s[0],k,sz))
    return sorted(out)
T={'base':y}
T['a1col']=y.replace('a1->f_0)','((hk_col*)a1)->v)')
T['a1vec']=y.replace('a1->f_0)','*(vf4*)a1)')
T['a1int']=y.replace('a1->f_0)','(vf4)*(vector signed int*)a1)')
T['a1un']=y.replace('void fn_','union UU { vf4 v; float f[4]; };\nvoid fn_').replace('a1->f_0)','((UU*)a1)->v)')
T['a1ld']=y.replace('a1->f_0)','vec_ld(0, (float*)a1))')
T['a1ldv']=y.replace('a1->f_0)','vec_ld(0, (vf4*)a1))')
T['a2st']=re.sub(r'a2->f_0 = (.*);',r'vec_st(\1, 0, (vf4*)a2);',y)
T['neg']=y.replace('vec_sub((vector float){0, 0, 0, 0}, a1->f_0)','hk_neg(a1->f_0)').replace('void fn_','static inline vf4 hk_neg(vf4 v) { return vec_sub((vector float){0, 0, 0, 0}, v); }\nvoid fn_')
T['negr']=y.replace('vec_sub((vector float){0, 0, 0, 0}, a1->f_0)','hk_neg((hk_col*)a1)').replace('void fn_','static inline vf4 hk_neg(hk_col* v) { vf4 z = (vector float){0, 0, 0, 0}; return vec_sub(z, v->v); }\nvoid fn_')
T['setneg']=re.sub(r'l.f_0 = vec_sub\(\(vector float\)\{0, 0, 0, 0\}, a1->f_0\)','sn((hk_col*)&l.f_0, *(hk_col*)a1)',y).replace('void fn_','static inline void sn(hk_col* o, const hk_col& a) { o->v = vec_sub((vector float){0, 0, 0, 0}, a.v); }\nvoid fn_')
T['zero']=re.sub(r'l.f_0 = .*;','{ vf4 z = (vector float){0, 0, 0, 0}; vf4 q = a1->f_0; l.f_0 = vec_sub(z, q); }',y)
T['xor']=re.sub(r'l.f_0 = .*;','l.f_0 = vec_sub(vec_xor(a1->f_0, a1->f_0), a1->f_0);',y)
T['u8vec']=y.replace('    u8 f_40;\n    char pad_41[15];','    vec f_40;').replace('    u8 f_70;\n    char pad_71[15];','    vec f_70;').replace('((vec*)(&a0->f_40))[0]','a0->f_40').replace('((vec*)(&a0->f_70))[0]','a0->f_70')
T['this']=T['u8vec'].replace('unk_00e896cc_a2* a2','hk_col& a2').replace('a2->f_0','a2.v')
T['all']=T['this'].replace('unk_00e896cc_a1* a1','const hk_col& a1').replace('a1->f_0','a1.v')
T['ptrint']=y.replace('unk_00e896cc_a2* a2','u32 a2').replace('a2->f_0','*(vec*)a2')
T['ptrint1']=y.replace('unk_00e896cc_a1* a1','u32 a1').replace('a1->f_0','*(vec*)a1')
T['vol']=y.replace('l.f_0 = vec_sub','*(volatile vec*)&l.f_0 = vec_sub')
for z in E3(a,T): print(z)
for k in ('base','setneg'): open(f'build/try/ke/n_{k}.cpp','w').write(T[k])
