import d5; from d5 import *
F.clear()
SB2={'a':'__builtin_altivec_stvx(%s@, (int)(u32)this, (void*)16);'%VI,'b':'{ int z = 16; __builtin_altivec_stvx(%s@, (int)(u32)this, (void*)z); }'%VI,'1':SB['1']}
LD3=dict(LD2); LD3['n']=''; LD3['f']='Qd q = y.q; Qd p = x.q; '; LD3['g']='Qd p = x.q; Qd q = y.q; '; LD3['h']='Vx q0(y); Vx p0(x); Qd q = q0.q; Qd p = p0.q; '
for l,pre in LD3.items():
 for a,b in SB2.items():
  for c,d in SA.items():
   for o in (0,1):
    st=[b.replace('@','y.q' if l=='n' else 'q'),d.replace('@','x.q' if l=='n' else 'p')]
    if o: st.reverse()
    A_('00b1b0e4',l+a+c+str(o),z2.replace(cur,'void set(const Vx& x, const Vx& y) { %s%s }'%(pre,' '.join(st))))
if __name__=='__main__': main()
