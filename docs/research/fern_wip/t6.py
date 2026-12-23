import t5; from t5 import *
b=dict(F['00b19ab0'])['zb'].replace('virtual Ek kd();','virtual u32 kd();'); F.clear()
K='Rx* w = fn_00b172ac(t, r); if (w) fn_00c6ed08(&o->a40, Op(w));'; assert K in b
add('a',b.replace(K,'Rx* w = fn_00b172ac(t, r); Op q(w); if (w) fn_00c6ed08(&o->a40, q);'))
add('b',b.replace(K,'Rx* w = fn_00b172ac(t, r); Op q(w); if (!w) continue; fn_00c6ed08(&o->a40, q);'))
if __name__=='__main__': main()
