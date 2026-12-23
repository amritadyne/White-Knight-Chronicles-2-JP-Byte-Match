from h36 import *
HD_=open('include/wkc2_vmath.h').read(); i=HD_.index('static inline vf4 sqrtf4('); j=HD_.index('\n}\n',i)+3; old=HD_[i:j]
Hx='#include "wkc2.h"\nextern "C" {\n'+HD_
last=re.search(r'    return (vec_sel\(.*\));\n\}',old).group(1); print(last)
V={'0':old}
m=re.fullmatch(r'vec_sel\((\w+), (.*), (.*?)\)',last); print(m and m.groups())
if m:
    y=m[1]
    V['ip']=old.replace(f'return {last};',f'{y} = {last}; return {y};')
    V['r']=old.replace(f'return {last};',f'vf4 r_ = {last}; return r_;')
    V['ptr']=old.replace(f'return {last};',f'vf4* p_ = &{y}; *p_ = {last}; return {y};')
    V['or']=old.replace(f'return {last};',f'return vec_or(vec_andc({y}, (vf4)({m[3]})), vec_and({m[2]}, (vf4)({m[3]})));')
T={}
for vn,v in V.items():
  for dn,d in D.items():
    T[vn+dn]=Hx.replace(old,v)+d+'struct A { char p[224]; hk_col p0; hk_col p1; char q[56]; float x; float y; };\nvoid fn_0053d610(A* a) { float f = ln(vec_sub(a->p1.v, a->p0.v)); a->x = f; a->y = f * 0.3333333432674408f; }\n}\n'
print('=='); go(0x53d610,T,8)
