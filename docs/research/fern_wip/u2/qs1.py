exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
CP='struct Cb { u32 m_0, m_4; u32* p; };\n'
O=[]
for ub in ('struct S8 { u16 a, b; };','union S8 { struct { u16 a, b; }; u32 v; };','union S8 { struct { u16 a, b; }; char c[4]; u32 v; };'):
 for cp in ('d->m_52 = *s;','__builtin_memcpy(&d->m_52, s, 4);','*(volatile int*)&d->m_52 = *(int*)s;','*(int* __attribute__((may_alias))*)&d->m_52 = 0;','d->m_52 = *s; __asm__ volatile ("");'):
  if '= 0' in cp: continue
  for pp in ('u32* q = c->p; %s c->p = q + 3;','u32* q = c->p; c->p = q + 3; %s'):
   for cm in ('*(int*)&d->m_52 == *(int*)s','*(u32*)&d->m_52 == *(u32*)s','!__builtin_memcmp(&d->m_52, s, 4)'):
    for wr in itertools.permutations(('q[0] = 0x80308;','q[1] = s->a | 512;','q[2] = s->b;')):
     O.append((ub+' struct Rs { char z[52]; S8 m_52; };\n'+CP,'if (%s) return; %s '%(cm,cp)+pp%' '.join(wr)))
A('00b45b80','Rs* d, Cb* c, S8* s','P2RsP2CbP2S8',O,'void',400)
