import t8; from t8 import *
a={k:v for k,v in F['00b19ab0']}; F.clear()
for k in ('a5','c5'):
  c=a[k]; assert K2 in c
  add(k+'0',c.replace(K2,'fn_00c6ed08(&o->a40, Op(fn_00b172ac(t, r)));'))
  add(k+'1',c.replace(K2,'Op w(fn_00b172ac(t, r)); fn_00c6ed08(&o->a40, w);'))
if __name__=='__main__': main()
