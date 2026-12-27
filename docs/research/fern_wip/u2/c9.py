exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
V='struct V3 { float x, y, z; };\nextern "C" float sqrtf(float);\n'
D=['static inline float ds(const V3* a, const V3* b) { float x = a->x - b->x, y = a->y - b->y, z = a->z - b->z; return __builtin_sqrtf(x * x + y * y + z * z); }\n','static inline float ds(const V3* a, const V3* b) { return __builtin_sqrtf((a->x - b->x) * (a->x - b->x) + (a->y - b->y) * (a->y - b->y) + (a->z - b->z) * (a->z - b->z)); }\n','static inline float ds(const V3* a, const V3* b) { V3 d; d.x = a->x - b->x; d.y = a->y - b->y; d.z = a->z - b->z; return __builtin_sqrtf(d.x * d.x + d.y * d.y + d.z * d.z); }\n']
for d in D:
 for mx in ('3.402823466e+38f','__FLT_MAX__'):
  for b in ('V3 a, b; a.x = p->x + q->x; a.y = p->y + q->y; a.z = p->z + q->z; b.x = r->x + s->x; b.y = r->y + s->y; b.z = r->z + s->z; ','V3 a = { p->x + q->x, p->y + q->y, p->z + q->z }; V3 b = { r->x + s->x, r->y + s->y, r->z + s->z }; '):
   for e in ('float d0 = ds(p, r); float d1 = ds(&a, &b); return c / (c + d1 - d0);','float d1 = ds(&a, &b); float d0 = ds(p, r); return c / (c + d1 - d0);','return c / (c + ds(&a, &b) - ds(p, r));'):
    for z in ('if (c == 0.0f) return %s; '%mx,):
     O.append((V+d,z+b+e)); O.append((V+d,z+e.replace('ds(p, r)','@').split(';')[0]+';' if 0 else 'if (c == 0.0f) return %s; float d0 = ds(p, r); '%mx+b+'float d1 = ds(&a, &b); return c / (c + d1 - d0);'))
for sg,m in (('float c, const V3* p, const V3* q, const V3* r, const V3* s','fPK2V3S1_S1_S1_'),('const V3* p, const V3* q, const V3* r, const V3* s, float c','PK2V3S1_S1_S1_f')):
 G('00a825d8',sg,m,O,'float',w=900)
O=[]
W='struct Rc { char m_0[4]; s8 m_4; char z[67]; }; struct Pr { s16 a[8]; u16 m_16, m_18; s16 m_20, m_22, m_24; }; struct Gv { int z0[2]; Rc* m_8; int m_12; char z1[440]; Pr* m_456; }; extern "C" { extern Gv g_01534ce0_; } struct Ot { int m_0; float m_4[8]; float m_36, m_40, m_44, m_48, m_52; };\n'
for lo in ('if (a < 0) a = 0;','a = a < 0 ? 0 : a;'):
 for hi in ('int e = g_01534ce0_.m_12 - 1; if (e > b) e = b;','int e = g_01534ce0_.m_12 - 1 > b ? b : g_01534ce0_.m_12 - 1;','int e = mn(g_01534ce0_.m_12 - 1, b);'):
  for nn in ('int n = 0; if (a <= e) n = e - a + 1; ','int n = a <= e ? e - a + 1 : 0; ','if (a > e) return 0; int n = e - a + 1; ','int n = 0; if (a <= e) { n = e - a + 1; '):
   for lp in ('for (int i = 0; i < n; i++, o++) { const Rc* r = &g_01534ce0_.m_8[a + i]; const Pr* p = &g_01534ce0_.m_456[a + i]; B }','for (int i = 0; i < n; i++) { const Rc* r = &g_01534ce0_.m_8[a + i]; const Pr* p = &g_01534ce0_.m_456[a + i]; Ot* o = &q[i]; B }'):
    for z0 in ('for (int j = 0; j < 8; j++) o->m_4[j] = 0; o->m_36 = 0; o->m_40 = 0;','for (int j = 0; j < 8; j++) ((int*)o->m_4)[j] = 0; *(int*)&o->m_36 = 0; *(int*)&o->m_40 = 0;'):
     for od in ('o->m_40 = p->m_16 / 32768.0f; o->m_36 = p->m_18 / 32768.0f;','o->m_36 = p->m_18 / 32768.0f; o->m_40 = p->m_16 / 32768.0f;'):
      B='o->m_0 = r->m_4; if (r->m_4 & 2) { for (int j = 0; j < 8; j++) o->m_4[j] = p->a[j] / 4096.0f; '+od+' } else { '+z0+' } o->m_44 = p->m_20 / 4096.0f; o->m_48 = p->m_22 / 4096.0f; o->m_52 = p->m_24 / 4096.0f;'
      O.append((W+'static inline int mn(int a, int b) { return a > b ? b : a; }\n',lo+' '+hi+' '+nn+('Ot* o = q; ' if 'o++' in lp else '')+lp.replace('B }',B+' }')+(' }' if nn.endswith('{ n = e - a + 1; ') else '')+' return n;'))
G('00a88e18','int a, int b, Ot* q','iiP2Ot',O,'int',w=1600)
