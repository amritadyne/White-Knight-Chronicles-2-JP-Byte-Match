import pc2
from pc2 import *
B=F['00ac9870'][15]; F.clear()
a='00ac9870'; print(B[-700:])
F[a]=[B]
for r in ('int','u32','void*','s64','bool'): F[a].append(B.replace('virtual void v5(I*)',f'virtual {r} v5(I*)'))
F[a].append(B.replace('virtual void v5(I*)','virtual void v5(I&)').replace('v5(&i)','v5(i)'))
F[a].append(B.replace('v5(I*)','v5(const I*)'))
F[a].append(B.replace('void f(T* t) {','void T::go() { T* t = this;').replace('virtual void v5(I*)','void go(); virtual void v5(I*)').replace('_Z1fP1T','_ZN1T2goEv'))
F[a].append(B.replace('u64 y[3];','u32 y[6];'))
F[a].append(B.replace('S* s; u64 y[3];','S* s; u64 y[2];'))
F[a].append(B.replace('S* s; u64 y[3];','volatile S* s; u64 y[3];'))
F[a].append(B.replace('struct S {','struct S { char dm[0];'))
F[a].append(B.replace('struct T { ','struct T0 { int z; };\nstruct T { '))
F[a]+=[x.replace('I i = {0};','I i; __builtin_memset(&i, 0, sizeof(i));') for x in F[a][:3]]
F[a]+=[x.replace('fn_00c5eb48(t); S s','S s; fn_00c5eb48(t); s') for x in F[a][:1]]
if __name__=='__main__': run(1500)
