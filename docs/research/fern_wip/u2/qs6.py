exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
WW=['u32* q = p; p = q + 2; q[1] = b; q[0] = a;','u32* q = p; p = q + 2; q[0] = a; q[1] = b;','p[0] = a; p[1] = b; p += 2;','p[1] = b; p[0] = a; p += 2;','u32* q = p; q[0] = a; q[1] = b; p = q + 2;','u32* q = p; q[1] = b; q[0] = a; p = q + 2;']
CPS=['u8* q = (u8*)a; const u8* v = (const u8*)b; '+' '.join('q[%d] = v[%d];'%(i,i) for i in range(8)),
 'u8* q = (u8*)a; const u8* v = (const u8*)b; '+' '.join('{ u8 t%d = v[%d]; q[%d] = t%d; }'%(i,i,i,i) for i in range(8)),
 'char* q = (char*)a; const char* v = (const char*)b; '+' '.join('q[%d] = v[%d];'%(i,i) for i in range(8)),
 'struct C8 { char c[8]; }; *(C8*)a = *(const C8*)b;','struct C8 { u8 a, b, c, d, e, f, g, h; }; C8* q = (C8*)a; const C8* v = (const C8*)b; '+' '.join('q->%s = v->%s;'%(k,k) for k in 'abcdefgh'),
 'struct C4 { u8 a, b, c, d; void set(const C4& v) { a = v.a; b = v.b; c = v.c; d = v.d; } }; C4* q = (C4*)a; const C4* v = (const C4*)b; q[0].set(v[0]); q[1].set(v[1]);']
for w in WW:
 for ci,cb in enumerate(CPS):
  h='union B8 { u64 v; struct { u32 x, y; }; u8 b[8]; }; struct Dx { char z[64]; B8 m_64; };\nstruct Cb { u32 m_0, m_4; u32* p; void w(u32 a, u32 b) { %s } };\nstatic inline void cv(void* a, const void* b) { %s }\n'%(w,cb)
  for cy in ('B8 u; cv(&u, v);','u64 u; cv(&u, v);','B8 u; B8* k = &u; cv(k, v);'):
   un='u.v' if 'B8 u' in cy else 'u'
   for x in ('u32 x = v->x, y = v->y; c->w(0x4031c, x); c->w(0x4037c, y);','u32 y = v->y; c->w(0x4031c, v->x); c->w(0x4037c, y);','c->w(0x4031c, v->x); c->w(0x4037c, v->y);'):
    O.append((h,cy+' if (d->m_64.v == %s) return; d->m_64.v = %s; '%(un,un)+x))
    if 'k =' in cy: O.append((h,cy+' if (d->m_64.v == k->v) return; d->m_64.v = k->v; '+x))
A('00b45d0c','Dx* d, Cb* c, B8* v','P2DxP2CbP2B8',O,'void',900)
