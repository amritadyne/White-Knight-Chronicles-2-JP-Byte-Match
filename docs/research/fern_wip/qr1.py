import re,bat
from pk8 import desc
from fx import *
from rj import rand
from itertools import permutations,product
s=re.sub(r'\n// as.*','',open(S+'/keep/g1df4.cpp').read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
i=s.index('struct V {'); j=s.index('extern V nv',i)
s=s[:i]+'struct V { void* a; void* b; void* c; s64 d; @E e; void set(const V* p) { @P } V& operator=(const V& o) { const V* p = &o; @P return *this; } }; '+s[j:]
b=s.rindex('Fh* f(T* t'); H=s[:b]; B=s[b:]; print(B); 
B=B.replace('Fh* h = 0;','Fh* h = 0;',1)
m=re.search(r'h->sz = 0;.*?h->t = t; ',B); print(m[0]); B=B.replace(m[0],'@I '); 
B=B.replace('Bf b; ','@b ',1)
B=re.sub(r'if \(\+\+t->cnt > t->mx\) t->mx = t->cnt;','@M',B)
Z=['@h->sz = 0; @h->z2 = 0; @h->pos = 0; ','@h->z2 = 0; @h->pos = 0; @h->sz = 0; ','@h->pos = 0; @h->sz = 0; @h->z2 = 0; ','@h->z2 = @h->pos = @h->sz = 0; ','@h->sz = @h->pos = @h->z2 = 0; ','@h->sz = @h->z2 = @h->pos = 0; ']
I=[]
for z in Z:
  for p in permutations([z,'@h->n = 0;','@v','@h->fl = fl;','@h->t = t;']):
    for v in ('h->v.set(&nv);','h->v = nv;','h2->v.set(&nv);'):
      for h in ('h','h2'): I.append(' '.join(p).replace('@v',v).replace('@h',h))
P=[' '.join('%s = p->%s;'%(x,x) for x in p) for p in permutations('abcde')]+['const V& o = *p; '+' '.join('%s = o.%s;'%(x,x) for x in p) for p in permutations('abcde')]
H=H.replace('struct SG','struct Fh_tw : Fh {}; struct SG',1)
o=dict(E=['void*','u32','int'],P=P,I=I,b=['Fh_tw* h2 = (Fh_tw*)h; Bf b;'],M=['if (++t->cnt > t->mx) t->mx = t->cnt;','mxs(&t->mx, ++t->cnt);','t->cnt++; if (t->mx < t->cnt) t->mx = t->cnt;','u32 c = ++t->cnt; if (t->mx < c) t->mx = c;'])
B=B.replace('@I @b','@b @I'); 
def g(c): return re.sub(r'@([EPIbM])',lambda m:c[m[1]],H+B)
if __name__=='__main__':
    import bat; open('build/try/qq.cpp','w').write(bat.PRE+g({k:v[0] for k,v in o.items()})+'\n// as ._Z1f 00ad1df4\n')
    desc('00ad1df4',o,g,95)
