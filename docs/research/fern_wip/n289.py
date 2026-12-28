import os; S=os.environ['S']; from kp import *
s=open(S+'/n286.py').read(); exec(s[:s.index('\nM=[')])
U='fn_00b975e8(2);'; K='fn_00b97664(2);'; N='--g_cnt_X'
BB=[f'{K} if ({N} != 0) {{ {U} return; }} {U} {A}',f'{K} if ({N} != 0) {{ {U} }} else {{ {U} {A} }}',f'{K} if ({N} == 0) {{ {U} {A} }} else {U}',f'{K} if ({N}) goto e; {U} {A} return; e: {U}',f'{K} if ({N} == 0) goto f; {U} return; f: {U} {A}',
f'{K} if ({N} == 0) goto f; {U} goto e; f: {U} {A} e:;',f'{{ Lk_X k(2); if ({N} == 0) goto f; }} return; f: {A}',f'{{ Lk_X k(2); if ({N} == 0) goto f; return; }} f: {A}',f'{{ Lk_X k(2); if ({N} != 0) return; }} {A}',
f'{{ Lk_X k(2); if ({N} != 0) return; else goto f; }} f: {A}',f'{K} bool l = {N} == 0; {U} if (l) {{ {A} }}',f'{K} int l = {N}; {U} if (l == 0) {{ {A} }}',
f'if (z_X()) return; {A}',f'if (z_X()) {{ {A} }}',f'switch (z_X()) {{ case true: {A} }}',f'bool l; {{ Lk_X k(2); switch ({N}) {{ case 0: l = true; break; default: l = false; }} }} if (l) {{ {A} }}',
f'bool l; {{ Lk_X k(2); l = {N} == 0 ? true : false; }} if (l) {{ {A} }}',f'bool l; {{ Lk_X k(2); l = {N} != 0 ? false : true; }} if (l) {{ {A} }}',f'bool l; {{ Lk_X k(2); l = {N} != 0 ? false : true; }} if (!l) return; {A}']
Z=['static inline bool z_X() { %s }\n'%z for z in (f'{K} if ({N} != 0) {{ {U} return true; }} {U} return false;',f'{K} if ({N} == 0) {{ {U} return true; }} {U} return false;',f'{K} bool l = {N} == 0; {U} return l;',f'Lk_X k(2); return {N} == 0;')]
J=[]
FA=['bool fail() const { return (rdstate() & 6) != 0; }','int fail() const { return rdstate() & 6; }']
FL=[F.replace('Is_X::fail()','(Is_X::rdstate() & 6) != 0').replace('!(','(').replace('6) != 0','6) == 0'),F.replace('!Is_X::fail()','!(Is_X::rdstate() & 6)'),'if ((Is_X::rdstate() & 6) == 0) { if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); } return *this;',
'if (Is_X::rdstate() & 6) return *this; if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); return *this;',F]; FQ=range(5)
for b in range(len(BB)):
 for f in FQ:
  for z in range(4 if 'z_X' in BB[b] else 1):
    J.append(((hd.replace(F,FL[f])+Z[z]+'W_X::~W_X() { '+BB[b]+' }\n').replace('_X','_00bb3d74'),(b,f,z)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R if x[0]<90]); open(S+'/w5.cpp','w').write(J[R[0][2]][0])
