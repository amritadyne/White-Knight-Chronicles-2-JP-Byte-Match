import re
from h21 import *
i=x.index('void fn_00e609b4('); h,b=x[:i],x[i:]
def v(tag,y): print(tag,end=' '); E2(h+y,[fl])
v('base',b)
v('int0',b.replace('unk_00e609b4_a0* a0,','int a0_,').replace('{\n','{\n unk_00e609b4_a0* a0 = (unk_00e609b4_a0*)a0_;\n',1))
v('u32all',re.sub(r'(unk_00e609b4_a\d\*) (a\d)([,)])',r'u32 \2_\3',b).replace('{\n','{\n '+' '.join(f'unk_00e609b4_a{k}* a{k} = (unk_00e609b4_a{k}*)a{k}_;' for k in range(5))+'\n',1))
v('ld',b.replace('v0 = a3->f_0','v0 = vec_ld(0, (float*)a3)').replace('v1 = a4->f_0','v1 = vec_ld(0, (float*)a4)'))
v('st',re.sub(r'\(\(vec\*\)\(&a0->f_50\)\)\[0\] = (.*);',r'vec_st(\1, 0, (float*)&a0->f_50);',b))
v('stall',re.sub(r'FIELD\(vec, \(&a0->f_(\d+)\), (\d+)\) = (.*);',r'vec_st(\3, \2, (float*)&a0->f_\1);',re.sub(r'\(\(vec\*\)\(&a0->f_(\d+)\)\)\[0\] = (.*);',r'vec_st(\2, 0, (float*)&a0->f_\1);',b)))
v('col',re.sub(r'FIELD\(vec, \(&a0->f_(\d+)\), (\d+)\) = ',lambda m:f'(&((hk_mat3*)&a0->f_{m[1]})->c0)[{int(m[2])//16}].v = ',b))
v('ret',b.replace('void fn','void* fn').rstrip()[:-1].rstrip()[:-1]+' return &a0->f_50; }\n}\n')
