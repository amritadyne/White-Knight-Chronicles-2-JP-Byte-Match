import e3; from e3 import *
import r1
z=o['aca14']; F.clear()
SS=r1.SS; AA=r1.AA
import re
bf=re.search(r'struct Bf \{.*',z).group(0)
s0='void set(char* q, u32 m) { clr(); p = q; n = m; } void clr() { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); }'
a0='void asg(const char* s) { u32 m; char* q = dup(s, m); if (q) set(q, m); }'
print(s0 in bf, a0 in bf, len(SS), len(AA))
for i,s in enumerate(SS):
  for j,a in enumerate(AA): 
    if (i,j)!=(6,3): A_('00b1e78c','s%d_%d'%(i,j),z.replace(s0,s).replace(a0,a))
E0='o->b.asg(m->d->v[i]->nm);'
for k,v in {'x':'const char* z = m->d->v[i]->nm; o->b.asg(z);','y':'D1* d = m->d->v[i]; o->b.asg(d->nm);','z':'D1** d = m->d->v; o->b.asg(d[i]->nm);','w':'D2* d = m->d; o->b.asg(d->v[i]->nm);','u':'o->snm(m->d->v[i]->nm);'}.items(): A_('00b1e78c',k,z.replace(E0,v).replace('struct B0 : A0 {','struct B0 : A0 { void snm(const char* s) { b.asg(s); }'))
for k,v in {'q':'fn_00b0bad0(m, o);','r':'Ob* oo = o; fn_00b0bad0(m, oo);'}.items(): A_('00b1e78c',k,z.replace('fn_00b0bad0(m, o);',v))
A_('00b1e78c','p',z.replace('void f(void* t, Rd* r, Mz* m, u32 i)','void f(void* t, Rd* r, Mz* m, int i)').replace('P2Mzj','P2Mzi'))
A_('00b1e78c','o',z.replace('void f(void* t, Rd* r, Mz* m, u32 i) {','void f(void* t, Rd* r, Mz& m_, u32 i) { Mz* m = &m_;').replace('P2Mzj','R2Mzj'))
if __name__=='__main__': main()
