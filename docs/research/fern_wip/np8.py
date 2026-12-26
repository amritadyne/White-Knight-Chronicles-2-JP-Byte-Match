import np7; from np7 import *
F.clear()
V=['{ vector unsigned int z = {0, 0, 0, 0}; vector unsigned int* p = (vector unsigned int*)t; p[0] = z; p[1] = z; p[2] = z; p[3] = z; p[4] = z; p[5] = z; p[6] = z; p[7] = z; } ',VZ[1],VZ[2].replace('vec_splat_u32(0)','{0, 0, 0, 0}'),VZ[3].replace(' vec_xor(z, z)','(vector unsigned char)vec_splat_u8(0); z = vec_xor(z, z)').replace('z=(','z = ('),'{ vector unsigned char z = (vector unsigned char){0}; for (int i = 0; i < 128; i += 16) vec_st(z, i, (unsigned char*)t); } ']
NL=['for (IT i = 0; i < c; i++) { if (i == c - 1) t->d[i] = LAST; else t->d[i] = 127; } ','for (IT i = 0; i < c; i++) { if (i + 1 == c) t->d[i] = LAST; else t->d[i] = 127; } ','for (IT i = 0; i < c; i++) { if (i != c - 1) t->d[i] = 127; else t->d[i] = LAST; } ']
LA=['((u64)(u32)t->d & ~7ULL) | 3']
SY2=SY.replace('u32 mx, cv, eq; u8 port;','DECL').replace('ma.f = 0;','ma.k = 0; ma.f = 0;').replace('ca.f = 0;','ca.f = 0; ca.k = 0;')
for v in V:
 for nl in NL:
  for it in ('int','u32'):
   for ct in ('int','u32'):
    for inl in (0,1):
     for dc in ('u32 mx, eq, cv; u8 port;',):
      if it!=ct and inl==0: continue
      l=nl.replace('IT',it).replace('LAST',LA[0])
      if inl: pre='static inline void li(R* t, %s c) { %s }\n'%(ct,l+v+HL[0]); mid='li(t, n + 1); '
      else: pre=''; mid='{ %s c = n + 1; %s } '%(ct,l)+v+HL[0]
      C('00b76218','P1RjP2Sp',H+pre+'int f(R* t, u32 n, Sp* s) { %s%s%s%s }'%(CK,SY2.replace('DECL',dc),mid,FN[0]))
if __name__=='__main__': par('00b76218',F['00b76218'],120)
