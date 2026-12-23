import d4; from d4 import *
F.clear()
VF='(Qd)__builtin_altivec_lvx'
LD2={'a':'Qd q = (Qd)__builtin_altivec_lvx(0, (void*)&y); Qd p = (Qd)__builtin_altivec_lvx(0, (void*)&x); ','b':'Qd p = (Qd)__builtin_altivec_lvx(0, (void*)&x); Qd q = (Qd)__builtin_altivec_lvx(0, (void*)&y); ','c':'volatile const Vx* yy = &y; Qd q = *(const volatile Qd*)&y; Qd p = *(const volatile Qd*)&x; ','d':'Qd q; q = y.q; __asm__ ("" : "+v"(q)); Qd p = x.q; ','e':'register Qd q = y.q; register Qd p = x.q; __asm__ ("" : "+v"(q), "+v"(p)); '}
for l,pre in LD2.items():
 for a,b in SB.items():
  for c,d in SA.items():
   for o in (0,1):
    if o and a not in '04': continue
    st=[b.replace('@','q'),d.replace('@','p')]
    if o: st.reverse()
    A_('00b1b0e4',l+a+c+str(o),z2.replace(cur,'void set(const Vx& x, const Vx& y) { %s%s }'%(pre,' '.join(st))))
if __name__=='__main__': main()
