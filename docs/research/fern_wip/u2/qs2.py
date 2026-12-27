exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
for vq in ('','volatile '):
 for cq in ('u32*','volatile u32*'):
  CP='struct Cb { u32 m_0, m_4; %s p; };\n'%cq
  for fty in ('u32','int','volatile int'):
   ub='union S8 { struct { %su16 a, b; }; u32 v; }; struct Rs { char z[52]; %s m_52; };\n'%(vq,fty)
   for ab in (('','(s->a | 512)','s->b'),('u32 a = s->a | 512; u32 b = s->b; ','a','b'),('u32 b = s->b; u32 a = s->a | 512; ','a','b'),('u32 a = s->a, b = s->b; ','(a | 512)','b')):
    for pp in ('CQ q = c->p; c->p = q + 3; %s','CQ q = c->p; %s c->p = q + 3;'):
     for wr in itertools.permutations(('q[0] = 0x80308;','q[1] = A;','q[2] = B;')):
      for sq in (0,1):
       pr=pp.replace('CQ',cq if not sq else 'u32*' ).replace('= c->p;','= (u32*)c->p;' if sq else '= c->p;')
       body=(ab[0]+pr) if 1 else ''
       O.append((ub+CP,'if (d->m_52 == s->v) return; d->m_52 = s->v; '+body%' '.join(wr).replace('A',ab[1]).replace('B',ab[2])))
A('00b45b80','Rs* d, Cb* c, S8* s','P2RsP2CbP2S8',O,'void',400)
