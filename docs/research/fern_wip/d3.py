import d2; from d2 import *
z2=z1; F.clear()
SB={'0':'b.q = @;','1':'__builtin_altivec_stvx(%s@, 16, (void*)this);'%VI,'2':'__builtin_altivec_stvx(%s@, 0, (void*)&b);'%VI,'3':'*(Qd*)((u32)this + 16) = @;','4':'((Qd*)this)[1] = @;','5':'__builtin_altivec_stvx(%s@, 0, (char*)this + 16);'%VI,'6':'__builtin_altivec_stvx(%s@, 0, (void*)((u32)this + 16));'%VI}
SA={'0':'a.q = @;','1':'__builtin_altivec_stvx(%s@, 0, (void*)this);'%VI,'2':'*(Qd*)this = @;'}
LD={'yx':('Qd q = y.q; Qd p = x.q; ','q','p'),'xy':('Qd p = x.q; Qd q = y.q; ','q','p'),'n':('','y.q','x.q'),'L':('Qd q = (Qd)__builtin_altivec_lvx(0, (void*)&y); Qd p = (Qd)__builtin_altivec_lvx(0, (void*)&x); ','q','p')}
for a,b in SB.items():
 for c,d in SA.items():
  for l,(pre,q,p) in LD.items():
   A_('00b1b0e4',a+c+l,z2.replace(cur,'void set(const Vx& x, const Vx& y) { %s%s %s }'%(pre,b.replace('@',q),d.replace('@',p))))
   A_('00b1b0e4',a+c+l+'R',z2.replace(cur,'void set(const Vx& x, const Vx& y) { %s%s %s }'%(pre,d.replace('@',p),b.replace('@',q))))
if __name__=='__main__': main()
