exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H='struct V4 { float x, y, z, w; }; struct Mt { V4 r[4]; }; extern "C" { extern int g_01534c10_[]; float fn_00a778a0(float, float); float fn_00a78b30(float); }\n'
O=[]
for x in ('const V4 *b = &m->r[1], *c = &m->r[2], *d = &m->r[3]; float x = v->x * m->r[0].x + v->y * b->x + v->z * c->x + d->x; float z = v->x * m->r[0].z + v->y * b->z + v->z * c->z + d->z;','const V4 *a0 = &m->r[0], *b = &m->r[1], *c = &m->r[2], *d = &m->r[3]; float x = a0->x * v->x + b->x * v->y + c->x * v->z + d->x; float z = a0->z * v->x + b->z * v->y + c->z * v->z + d->z;','const V4 *a0 = &m->r[0], *b = &m->r[1], *c = &m->r[2], *d = &m->r[3]; float x = v->x * a0->x + v->y * b->x + v->z * c->x + d->x; float z = v->x * a0->z + v->y * b->z + v->z * c->z + d->z;'):
 for a in ('float a; if (g_01534c10_[0]) a = fn_00a778a0(x, z) * 0.15915494f; else a = fn_00a778a0(x, -z) * 0.15915494f;','float a; if (g_01534c10_[0] == 0) a = fn_00a778a0(x, -z) * 0.15915494f; else a = fn_00a778a0(x, z) * 0.15915494f;'):
  for b in ('if (o) { if (r > 0.0f) { float d = x * x + z * z; if (r * r > d) { *o = __builtin_sqrtf(d) / r; return a; } } *o = 1.0f; } return a;','if (o) { float d; if (r <= 0.0f || r * r <= (d = x * x + z * z)) *o = 1.0f; else *o = __builtin_sqrtf(d) / r; } return a;','if (o) { float d; if (r <= 0.0f || !(r * r > (d = x * x + z * z))) *o = 1.0f; else *o = __builtin_sqrtf(d) / r; } return a;'):
   O.append(x+a+b)
G('00a816dc','const Mt* m, const V4* v, float r, float* o','PK2MtPK2V4fPf',O,'float',w=900)
H='struct V4 { float x, y, z, w; };\n'
CP='static inline void cp(V4* d, const V4* s) { d->x = s->x; d->y = s->y; d->z = s->z; d->w = s->w; }\n'
EQ='static inline bool eq(const V4* a, const V4* b) { return a->x == b->x && a->y == b->y && a->z == b->z; }\n'
O=[]
for q in ('if (a->x == b->x && a->y == b->y && a->z == b->z) { cp(o, a); return; } ','if (eq(a, b)) { cp(o, a); return; } '):
 for d in ('float dx = b->x - a->x, dy = b->y - a->y, dz = b->z - a->z; float t = ((p->x - a->x) * dx + (p->y - a->y) * dy + (p->z - a->z) * dz) / (dx * dx + dy * dy + dz * dz); ',):
  for e in ('if (t < 0.0f) { cp(o, a); return; } if (t > 1.0f) { cp(o, b); return; } o->x = a->x + dx * t; o->y = a->y + dy * t; o->z = a->z + dz * t; o->w = 1.0f;','if (t < 0.0f) cp(o, a); else if (t > 1.0f) cp(o, b); else { o->x = dx * t + a->x; o->y = dy * t + a->y; o->z = dz * t + a->z; o->w = 1.0f; }'):
   x=q+d+e
   O.append((H+CP+EQ,x))
   y=x.replace('a->y','*ay').replace('a->z','*az').replace('b->y','*by').replace('b->z','*bz').replace('cp(o, a)','c3(o, a, ay, az)').replace('cp(o, b)','c3(o, b, by, bz)')
   O.append((H+CP+EQ+'static inline void c3(V4* d, const V4* s, const float* y, const float* z) { d->x = s->x; d->y = *y; d->z = *z; d->w = s->w; }\n','const float *ay = &a->y, *az = &a->z, *by = &b->y, *bz = &b->z; '+y))
G('00a81860','const V4* p, const V4* a, const V4* b, V4* o','PK2V4S1_S1_PS_',O,w=900)
H='struct Pm { u8 b[6]; }; struct Pt { char z[56]; Pm m_56[16]; u32 m_152, m_156; }; struct Ev { int a, m_4, m_8, m_12; };\n'
O=[]
for k in ('case 0: p->m_152 |= 1 << c; if (v == 127) v = -128; break; case 1: p->m_156 |= 1 << c; if (v == 127) v = -128; break; case 5: if (v < 0) v = 0; else if (v > 3) v = 3; break;','case 0: p->m_152 |= 1 << c; if (v == 127) v = -128; break; case 1: p->m_156 |= 1 << c; if (v == 127) v = -128; break; case 5: v = v < 0 ? 0 : v > 3 ? 3 : v; break;','case 5: { int q = 0; if (v > -1) { q = v; if (v > 3) q = 3; } v = q; break; } case 0: p->m_152 |= 1 << c; if (v == 127) v = -128; break; case 1: p->m_156 |= 1 << c; if (v == 127) v = -128; break;'):
 for st in ('p->m_56[c].b[k] = v;','((u8*)p + 56)[c * 6 + k] = v;'):
  O.append('int c = e->m_4; int k = e->m_8; int v = e->m_12; switch (k) { %s } %s'%(k,st))
G('00a835bc','Pt* p, const Ev* e','P2PtPK2Ev',O,w=900)
