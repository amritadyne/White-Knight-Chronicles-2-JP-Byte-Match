import t2,itertools; from t2 import *
b=dict(F['00b19ab0'])['03011']; F.clear()
A0='Ar() : cap(0), n(0), d(0) {}'
b2=b.replace('Ar<Op> a16; Ar<Op> a28; Ar<Op> a40; Ar<Op> a52; Ar<Op> a64; Ar<Op> a76;','Ar<int> a16; Ar<Bf> a28; Ar<Op> a40; Ar<Kt<12> > a52; Ar<Kt<20> > a64; Ar<float> a76;'); assert b2!=b
b3=b.replace('Ar<Op> a16; Ar<Op> a28;','Ar<int> a16; Ar<Bf> a28;')
for n,x in (('m',b2),('n',b3),('o',b)):
  for p in itertools.permutations(('cap','n','d')):
    k=n+''.join(q[0] for q in p)
    add(k,x.replace(A0,'Ar() { %s }'%' '.join(q+' = 0;' for q in p)))
  add(n+'V',x.replace('T* d; '+A0,'void* d; '+A0).replace('d[i]','((T*)d)[i]'))
  add(n+'U',x.replace(A0,'Ar() { memz(); } void memz() { cap = n = 0; d = 0; }'))
  add(n+'W',x.replace(A0,'Ar() { cap = n = 0; d = 0; }'))
  add(n+'X',x.replace('u32 cap; u32 n; T* d; '+A0,'u32 cap; u32 n; u32 d_; Ar() : cap(0), n(0), d_(0) {}').replace('if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; }','d_ = 0;').replace('return d[i];','return ((T*)d_)[i];'))
if __name__=='__main__': main()
