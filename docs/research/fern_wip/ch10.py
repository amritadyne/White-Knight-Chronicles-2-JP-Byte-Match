import ch9; from ch9 import *
o9=dict(C); C.clear()
m=[s for l,s in o9['00b6eca4'] if l=='r22u'][0]
for x,g in (('00b6eca4','0b3f0'),('00b6ee28','0b3f0'),('00b6efac','0af38'),('00b6f130','0af38'),('00b6f2b4','0b2a4'),('00b6f438','0b2a4')): C[x]=[('a',m.replace('00b0b3f0','00b'+g).replace('// as ._ZN1TC1EP2SrP1Y 00b6eca4','// as ._ZN1TC1EP2SrP1Y '+x))]
for x in ('00b5159c','00b55028'):
    r=[]
    for k in ('r2','r4'):
        t=[s for l,s in o9['00b5159c'] if l==k+'0'][0]; h=t[:t.index('T::T(')]
        for ty in ('int','u32'):
            for ctor in ('{ a.rs(n); ',', a(n) { '):
              for j,l in enumerate(('for (u32 i = 0; i < (u32)n; i++) a[i] = s[i];','for (int i = 0; i != (int)n; i++) a[i] = s[i];','a.cp(s);','S8* d = a.p; for (u32 i = 0; i < (u32)n; i++) d[i] = s[i];','for (u32 i = 0; i < (u32)n; i++) { S8& e = a[i]; const S8& f = s[i]; e.a = f.a; e.b = f.b; e.c = f.c; e.d = f.d; }')):
                q=h.replace('Pn(u32 m) : p(0), n(0) {','Pn(u32 m) : p(0), n(0) { rs(m); } Pn(int, u32 m) : p(0), n(0) {').replace('void al(','void cp(const T* s) { for (u32 i = 0; i < n; i++) p[i] = s[i]; } void al(').replace('int n)','%s n)'%ty)
                r.append((k+ty+ctor[:2]+str(j),q+'T::T(Rx* p, int, int v, const S8* s, %s n) : L1(p, v) '%ty+ctor+l+' }\n// as ._ZN1TC1EP2RxiiPK2S8%s %s\n'%(ty[0].replace('u','j'),x)))
    C[x]=r
if __name__=='__main__':
    run({k:v for k,v in C.items() if '00b6' in k})
    for a in ('00b5159c','00b55028'): go(a,C[a],6,60)
