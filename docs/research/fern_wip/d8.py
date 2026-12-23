import d7; from d7 import *
F.clear()
IN='static inline void vst(Qd v, void* b, int o) { __builtin_altivec_stvx(%sv, (int)(u32)b, (void*)o); }\nstatic inline void vst0(Qd v, void* b, int o) { __builtin_altivec_stvx(%sv, o, b); }\nstatic inline Qd vld(const void* b, int o) { return (Qd)__builtin_altivec_lvx((int)(u32)b, (void*)o); }\nstatic inline Qd vl0(const void* b, int o) { return (Qd)__builtin_altivec_lvx(o, (void*)b); }\n'%(VI,VI)
B={}
for ln,ld in {'q':'Qd q = y.q; Qd p = x.q;','l':'Qd q = vld(&y, 0); Qd p = vld(&x, 0);','k':'Qd q = vl0(&y, 0); Qd p = vl0(&x, 0);','L':'Qd p = vld(&x, 0); Qd q = vld(&y, 0);','Q':'Qd p = x.q; Qd q = y.q;','m':'Qd q = y.q; Qd p = vl0(&x, 0);','M':'Qd q = vl0(&y, 0); Qd p = x.q;'}.items():
  for sn,st in {'1':'vst(q, this, 16); vst(p, this, 0);','2':'vst(q, this, 16); vst0(p, this, 0);','3':'vst(q, this, 16); a.q = p;','4':'vst0(p, this, 0); vst(q, this, 16);','5':'a.q = p; vst(q, this, 16);','6':'vst(p, this, 0); vst(q, this, 16);'}.items():
    B[ln+sn]='void set(const Vx& x, const Vx& y) { %s %s }'%(ld,st)
for k,v in B.items(): A_('00b1b0e4',k,z2.replace(cur,v).replace('struct Bd {',IN+'struct Bd {'))
if __name__=='__main__': main()
