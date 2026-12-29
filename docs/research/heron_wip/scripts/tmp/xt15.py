exec(open('/tmp/claude-0/xt14.py').read().split("best([('swap'")[0])
o='if (i == u->k20928)'
s3=s.replace('int k20928; };','int k20928; int cur() const { return k20928; } bool is(int i) const { return i == k20928; } bool is2(int i) const { return k20928 == i; } };')
best([(f,s3.replace(o,f)) for f in ['if (u->cur() == i)','if (i == u->cur())','if (u->is(i))','if (u->is2(i))','if (!(i != u->k20928))','if ((int)j == u->k20928)','if ((u32)i == u->k20928)','if (j == u->k20928)','if (i == (int)u->k20928)']]+[('vol',s.replace('int k20928; }','volatile int k20928; }')),('vol2',s.replace('int k20928; }','volatile int k20928; }').replace(o,'if (u->k20928 == i)')),('u',s.replace('int k20928; }','u32 k20928; }')),('u2',s.replace('int k20928; }','u32 k20928; }').replace(o,'if (u->k20928 == i)'))])
i=s.index('E2* q = &e->q; u32 id'); j=s.index('X* x',i); st=['E2* q = &e->q;','u32 id = e->k4;','b = 0;']
L=[]
for p in itertools.permutations(st):
  for tail in ('X* x = fn_003f4904(k, q->k28);','int n = q->k28; X* x = fn_003f4904(k, n);','X* x = fn_003f4904(k, e->q.k28);'):
    L.append((' '.join(p)+tail,s[:i]+' '.join(p)+' '+tail+s[s.index(';',j)+1:]))
n='int n = q->k28;'
for p in itertools.permutations(st+[n]):
    if p.index(n)>p.index(st[0]): L.append((' '.join(p),s[:i]+' '.join(p)+' X* x = fn_003f4904(k, n);'+s[s.index(';',j)+1:]))
best(L)
open('build/heron/uk/0010f794.cpp','w').write(s)
