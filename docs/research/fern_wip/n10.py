from nb import *
exec(open(S+'/n9.py').read().split("E=[]")[0].split('from nb import *')[1])
E=[]
for ka,m in [('u32','j'),('int','i')]:
  for ks in ['u8','const u8']:
    for body in ['Q$* q = t->q; sw(q, k, p); fn_00b8313c(q->p + 104); t->h[k] = Op$(0);','Q$* const q = t->q; const u32 i = k; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[i] = Op$(0);','sw(t->q, k, p); fn_00b8313c(t->q->p + 104); t->h[k] = Op$(0);','const u8 kk = k; Q$* q = t->q; sw(q, kk, p); fn_00b8313c(q->p + 104); t->h[k] = Op$(0);','Q$* q = t->q; sw(q, k, p); fn_00b8313c(q->p + 104); Op$ o(0); t->h[k] = o;','Q$* q = t->q; if (p) { D$* d = fn_00b63400(p); Sm$ s(fn_00b7798c(d->a & 159), (d->a & 32) ? 1 : 2, d); fn_00b7b0e8(q, k, &s); } else fn_00b7b0e8(q, k, 0); fn_00b8313c(q->p + 104); t->h[k] = Op$(0);']:
      B='static inline void sw(Q$* q, %s k, void* p) { if (p) { D$* d = fn_00b63400(p); Sm$ s(fn_00b7798c(d->a & 159), (d->a & 32) ? 1 : 2, d); fn_00b7b0e8(q, k, &s); } else fn_00b7b0e8(q, k, 0); }\nvoid f$(T$* t, %s k, void* p) { %s }\n'%(ks,ka,body)
      E.append([(A,B),('_Z10f$P10T$Pv','_Z10f$P10T$%sPv'%m)])
N('00b585a0','00b590c4',E,show=700)
