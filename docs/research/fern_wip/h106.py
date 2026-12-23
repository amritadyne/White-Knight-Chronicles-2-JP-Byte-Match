from h69 import *
b=open('build/try/ke/00452024.cpp').read(); T={}
old='M->state = 22; M->n = n; M->k = 0;'
assert old in b
S3=['M->state = 22;','M->n = n;','M->k = 0;']
import itertools
for i,p in enumerate(itertools.permutations(range(3))):
  for m in ('M->','m->'):
   for z,(kt) in enumerate(['int k;','u32 k;','float k;','void* k;']):
    for w in (0,1):
     s=' '.join(S3[q].replace('M->',m) for q in p)
     if m=='m->': s='N* m = M; '+s
     if w: s=s.replace('M->n = n; M->k = 0;','M->k = 0; M->n = n;') if 0 else s.replace(S3[0].replace('M->',m),'').strip()+' '+'M->state = 22;' if p[0]==0 else 'M->state = 22; '+s.replace(S3[0].replace('M->',m),'')
     T[f'{i}{m[0]}{z}{w}']=b.replace(old,s).replace('int k; inline','%s inline'%kt)
sv(0x452024,T,5)
