import w6; from w6 import *
b=dict(F['00b1b0e4'])['1n']; F.clear()
s1=S2['1']; assert s1 in b
I0={'0':(' : f16(i) {}',' : f16(i) {}'),'1':(' : f16(i) {}',' { f16 = i; }')}
SX={'1':s1,'0':ST,'2':'void set(const Vx& x, const Vx& y) { a.st(x.q); b.st(y.q); }','3':'void set(const Vx& x, const Vx& y) { a.st(x.q); __builtin_altivec_stvx(%sy.q, 16, (void*)this); }'%VI,'4':'void set(const Vx& x, const Vx& y) { a = x; __builtin_altivec_stvx(%sy.q, 16, (void*)this); }'%VI,'5':'void set(Vx x, Vx y) { a = x; b = y; }','6':'void set(const Vx& x, const Vx& y) { b = y; a = x; }'}
for ik,(p,q) in I0.items():
  assert p in b
  for sk,sv in SX.items():
    t=b.replace(p,q).replace(s1,sv)
    A_('00b1b0e4',ik+sk,t)
    A_('00b1b0e4',ik+sk+'k',t.replace('Bd() { a.z2(); b.z2(); }','Bd() { Qd k = {0, 0, 0, 0}; __builtin_altivec_stvx(%sk, 0, (void*)this); __builtin_altivec_stvx(%sk, 16, (void*)this); }'%(VI,VI)))
    A_('00b1b0e4',ik+sk+'m',t.replace('Bd() { a.z2(); b.z2(); }','Bd() { a.z2(); b.q = a.q; }'))
    A_('00b1b0e4',ik+sk+'h',t.replace('Ob(u32 i)','Ob()').replace('new Ob(i);','new Ob; o->f16 = i;').replace(q,' {}' ))
if __name__=='__main__': main()
