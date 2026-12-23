from h69 import *
b=open('build/try/ke/0031ac30.cpp').read(); T={}
for i,c in enumerate(['if (k++ == n) return (T*)e;','if (n == k++) return (T*)e;','if (k == n) return (T*)e; k++;','if (n == k) return (T*)e; k++;','int j = k++; if (j == n) return (T*)e;','++k; if (k - 1 == n) return (T*)e;']):
  for p in range(7):
    for q,sg in enumerate(['int id, int n','int id, s32 n','int id, const int n','const int& id, const int& n']):
      t=b.replace('if (k++ == n) return (T*)e;',c).replace('find(int id, int n)','find('+sg+')').replace('struct A {',' '.join(f'extern int pad_{z};' for z in range(p))+'\nstruct A {')
      T[f'{i}{p}{q}']=t
sv(0x31ac30,T,4)
