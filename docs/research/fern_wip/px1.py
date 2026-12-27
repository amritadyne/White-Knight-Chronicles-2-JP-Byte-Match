import pp4,itertools,sys,re
from pp4 import *
s0=open(S+'/keep/bat_00ad1df4.cpp').read(); s0=re.sub(r'\n// as.*','',s0)
s0=s0.replace('s8 n;','@n;').replace('int fl; @n','@l; @n')
i=s0.index('h->sz = 0;') if 'h->sz = 0;' in s0 else -1
print(re.search(r'if \(h != 0\) \{.*?Bf b|if \(h\) \{.*?Bf b',s0)[0][:400]); print(re.search(r'struct V \{.*?\};',s0)[0])
m=re.search(r'((?:h->(?:sz|z2|pos|n|fl|t) = \w+; |h->v\.\w+\([^;]*\); |\{ u32 A[^}]*\} )+)',s0); print(m[0])
F.clear();L=[]
St=re.findall(r'\{ [^}]*\}|h->[^;]*;',m[0]); print(St)
for nt in ('volatile int n','volatile u32 n','int n','u32 n'):
  for lt in ('u32 fl','volatile u32 fl'):
    s1=s0.replace('@n',nt).replace('@l',lt)
    for p in itertools.permutations(St):
        k=[x for x in p if ' = 0;' in x and '->n' not in x and '{' not in x]
        if k!=[x for x in St if ' = 0;' in x and '->n' not in x and '{' not in x]: continue
        L.append(s1.replace(m[0],' '.join(p)+' '))
import random; random.seed(2); random.shuffle(L); print(len(L)); add(a,L[:2400]); run(1500)
