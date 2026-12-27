from nb import *
A=re.search(r'static inline void sw\(.*\nvoid f.*\n',src('00b590c4')[1].replace('00b590c4','$').replace('_$','$'))[0]
E=[]
for ka in ['u32','int','u8']:
  for ks in ['u8','u32']:
    for fin in ['t->h[k] = Op$(0);']:
      B='static inline void sw(Q$* q, %s k, void* p) { if (p) { D$* d = fn_00b63400(p); Sm$ s(fn_00b7798c(d->a & 159), (d->a & 32) ? 1 : 2, d); fn_00b7b0e8(q, k, &s); } else fn_00b7b0e8(q, k, 0); }\nvoid f$(T$* t, %s k, void* p) { Q$* q = t->q; sw(q, k, p); fn_00b8313c(q->p + 104); %s }\n'%(ks,ka,fin)
      E.append([(A,B),('_Z10f$P10T$Pv','_Z10f$P10T$%sPv'%{'u32':'j','int':'i','u8':'h'}[ka])])
N('00b585a0','00b590c4',E,show=1500)
