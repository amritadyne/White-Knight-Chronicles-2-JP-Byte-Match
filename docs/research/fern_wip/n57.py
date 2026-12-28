exec(open(__import__('os').environ['S']+'/n55.py').read().split('for ty in (')[0])
M=(('a_',16),('b_',16),('c_',16),('d_',16),('e_',4),('g_',1))
old=s[s.index('a_ = (void*)fn_0002'):s.index('if (!a_) { self')]
for h,ds in (('long long h = (u32)this;','((void (*)(long long))((void**)*(void**)self)[3])(h)'),('','self->destroy()')):
  for w in ('if','while'):
    for m in range(64):
      for ini in (0,1):
        t=' '.join('%s = %s;'%(v,'AL(c, %d)'%z if m>>i&1 else 'fn_0002b9a0(K(c->tag), c->n * %d, 0)'%z) for i,(v,z) in enumerate(M))+' '
        x=s.replace(old,t).replace('P* self = this;','P* self = this; '+h).replace('self->destroy()',ds).replace('while (he()',w+' (he()')
        if ini: x=x.replace('a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0)','a = (Rec*)al2(c, 112)')
        J.append((x,(h[:6],w,m,ini)))
R=sorted(ThreadPool(4).map(g,list(enumerate(J)))); print(*R[:6],sep='\n')
print([r for r in R if r[1][1]=='if'][:4])
open(S+'/bdg.cpp','w').write(J[[r for r in R if r[1][1]=='if'][0][2]][0])
