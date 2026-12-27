exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
H0='struct V3 { float x, y, z; }; struct V4 { float x, y, z, w; };\n'
SB=['static inline V3 sb(const V3& a, const V3& b) { V3 r; r.x = a.x - b.x; r.y = a.y - b.y; r.z = a.z - b.z; return r; }\n','static inline void sb(V3* r, const V3* a, const V3* b) { r->x = a->x - b->x; r->y = a->y - b->y; r->z = a->z - b->z; }\n']
CR='static inline void cr(V3* r, const V3* a, const V3* b) { r->x = a->y * b->z - a->z * b->y; r->y = a->z * b->x - a->x * b->z; r->z = a->x * b->y - a->y * b->x; }\nstatic inline float dt(const V3* a, const V3* b) { return a->x * b->x + a->y * b->y + a->z * b->z; }\n'
for t in ('-dt(&d, &n) / dt(&n, &n)','-(dt(&d, &n) / dt(&n, &n))','-(dt(&n, &d) / dt(&n, &n))'):
 for od in ('o->x = p->x + n.x * t; o->y = p->y + n.y * t; o->z = p->z + n.z * t; o->w = 1.0f;','o->x = n.x * t + p->x; o->y = n.y * t + p->y; o->z = n.z * t + p->z; o->w = 1.0f;'):
  for ds in ('float d1 = dt(&n, &x1), d2 = dt(&n, &x2), d3 = dt(&n, &x3);',):
   for oo in ('(const V3*)o',):
    for r in ('if (d1 >= 0.0f && d2 >= 0.0f && d3 >= 0.0f) return 1; if (d1 <= 0.0f && d2 <= 0.0f && d3 <= 0.0f) return 1; return 0;','return (d1 >= 0.0f && d2 >= 0.0f && d3 >= 0.0f) || (d1 <= 0.0f && d2 <= 0.0f && d3 <= 0.0f);','if ((d1 >= 0.0f && d2 >= 0.0f && d3 >= 0.0f) || (d1 <= 0.0f && d2 <= 0.0f && d3 <= 0.0f)) return 1; return 0;'):
     for c2 in ('cr(&x1, &a1, &b1); cr(&x2, &b1, &c1); cr(&x3, &c1, &a1);',):
      for s1 in ('sb(&u, b, a); sb(&v, c, a); cr(&n, &u, &v); sb(&d, p, a);','sb(&d, p, a); sb(&u, b, a); sb(&v, c, a); cr(&n, &u, &v);'):
       for s2 in ('sb(&a1, a, O); sb(&b1, b, O); sb(&c1, c, O);','sb(&a1, a, O); sb(&b1, b, O); cr(&x1, &a1, &b1); d1 = dt(&n, &x1); sb(&b1, b, O); sb(&c1, c, O); cr(&x2, &b1, &c1); d2 = dt(&n, &x2); sb(&c1, c, O); sb(&a1, a, O); cr(&x3, &c1, &a1); d3 = dt(&n, &x3);'):
        X='V3 u, v, n, d, a1, b1, c1, x1, x2, x3; '
        b=X+s1+' float t = '+t+'; '+od+' '+s2.replace('O',oo)+' '+(c2+' '+ds if 'cr(' not in s2 else '')+' '+r
        if 'cr(' in s2: b=b.replace('float t','float d1, d2, d3; float t',1)
        O.append((H0+SB[1]+CR,b))
for rt in ('int','bool'):
 G('00a81c58','const V3* p, const V3* a, const V3* b, const V3* c, V4* o','PK2V3S1_S1_S1_P2V4',O,rt,w=1300)
