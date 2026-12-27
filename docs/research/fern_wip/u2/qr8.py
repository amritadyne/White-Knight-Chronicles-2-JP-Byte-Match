exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
CY='struct Cb { u32 m_0, m_4; u32 p; };\n'
# 45b80
for ub in ('union S8 { int v; struct { u16 a, b; }; };','struct S8 { u16 a, b; };'):
 for pd in ('int','u32'):
  h=ub+' struct Rs { char z[52]; %s m_52; };\n'%pd+CY
  K='*(%s*)s'%pd
  for guard in ('if (d->m_52 == %s) return; d->m_52 = %s; '%(K,K),'%s k = %s; if (d->m_52 == k) return; d->m_52 = k; '%(pd,K)):
   for wr in ('q[0] = 0x80308; q[1] = A; q[2] = B;','q[2] = B; q[0] = 0x80308; q[1] = A;','q[2] = B; q[1] = A; q[0] = 0x80308;','q[1] = A; q[2] = B; q[0] = 0x80308;'):
    for pp in ('u32* q = (u32*)c->p; %s c->p = (u32)(q + 3);','u32* q = (u32*)c->p; c->p = (u32)(q + 3); %s','u32* q = (u32*)c->p; c->p += 12; %s'):
     for ab in (('','(s->a | 512)','s->b'),('u32 a = s->a | 512; u32 b = s->b; ','a','b'),('u32 b = s->b; u32 a = s->a | 512; ','a','b'),('u32 a = s->a, b = s->b; ','(a | 512)','b')):
      O.append((h,guard+ab[0]+pp%wr.replace('A',ab[1]).replace('B',ab[2])))
A('00b45b80','Rs* d, Cb* c, S8* s','P2RsP2CbP2S8',O,'void',400)
O=[]
for ty in ('u8',):
  bdy=' '.join('q[%d] = v[%d];'%(i,i) for i in range(8))
  h='struct Dx { char z[64]; u64 m_64; };\nstatic inline void cp(%s* q, const %s* v) { %s }\n'%(ty,ty,bdy)+CY
  for wr in itertools.permutations(('q[0] = 0x4031c;','q[1] = a;','r[0] = 0x4037c;','r[1] = b;')):
   for pp in ('u32* q = (u32*)c->p; u32* r = q + 2; %s c->p = (u32)(r + 2);','u32* q = (u32*)c->p; u32* r = q + 2; c->p = (u32)(r + 2); %s'):
    for ab in ('u32 a = ((u32*)v)[0]; u32 b = ((u32*)v)[1]; ','u32 b = ((u32*)v)[1]; u32 a = ((u32*)v)[0]; '):
     O.append((h,'u64 u; cp((%s*)&u, (const %s*)v); if (d->m_64 == u) return; d->m_64 = u; '%(ty,ty)+ab+pp%' '.join(wr)))
A('00b45d0c','Dx* d, Cb* c, const void* v','P2DxP2CbPKv',O,'void',900)
