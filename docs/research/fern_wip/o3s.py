import o3r; from o3r import *
OLD=dict(C); C.clear()
for a in ('00fdc588','00fdc838'):
  for k in (1,2,3,4):
    C.setdefault(a,[]).append((str(k),OLD[a][0][1].replace('virtual void iv(); };\nstruct T','virtual void iv(); '+''.join(f'virtual void w{i}(); ' for i in range(k))+'};\nstruct T')))
for a in ('00e88f18','00e89040'):
  C[a]=[]
  for l,s in OLD[a]:
    for i,(x,y) in enumerate((('vu* e = p + n;','vu* e = (vu*)((char*)p + n * 16);'),('vu* e = p + n;','vu* e = (vu*)(n * 16 + (u32)p);'),('int n, vu* x)','u32 n, vu* x)'),('vu* e = p + n;','vu* q = p; vu* e = q + n;'),('vu* e = p + n;','vu* e = &p[n];'))):
      C[a].append((l+str(i),s.replace(x,y)))
    C[a].append((l+'z',s.replace(' vu* e = p + n;','').replace('{ vu v = *x;','{ vu* e = p + n; vu v = *x;')))
F('00b786d4','struct E { u8 k; u8 z[7]; };\nstruct T { int z; u8 n; u8 y[30]; E e[1]; };\n','int @(T* t, KK k)',*[f'{p} for ({q} i = 0; i < n; i++) {{ if ({c}) return 1; }} return 0;' for p in ('u32 n = t->n;','int n = t->n;') for q in ('u32','int') for c in ('t->e[i].k == (u8)k','(u8)k == t->e[i].k','t->e[i].k == k')])
C['00b786d4']=[(l+r+t,s.replace('KK',t).replace('int fn_',r+' fn_')) for l,s in C['00b786d4'] for t in ('u8','int','u32') for r in ('int','bool')]
F('00f7c360',VV+'struct T { int z; s16* p; };\nstruct M { vf v[3]; };\n','void @(T* t, M* m, int i, vf* o)',*[f'vf r = (vf)(1.0f, 1.0f, 1.0f, 1.0f); {b}' for b in ('for (; i != -1; i = t->p[i]) r = vec_madd(r, m[i].v[2], (vf)(0.0f, 0.0f, 0.0f, 0.0f)); *o = r;','if (i != -1) { s16* p = t->p; do { r = vec_madd(r, m[i].v[2], (vf)(0.0f, 0.0f, 0.0f, 0.0f)); i = p[i]; } while (i != -1); } *o = r;','*o = r; while (i != -1) { r = vec_madd(r, m[i].v[2], (vf)(0.0f, 0.0f, 0.0f, 0.0f)); i = t->p[i]; } *o = r;')])
C['00f7c360']+=[(l+'g',s.replace('(vf)(1.0f, 1.0f, 1.0f, 1.0f)','G').replace('extern "C" void','extern const vf G;\nextern "C" void')) for l,s in C['00f7c360']]
C['00f7c360']+=[(l+'p',s.replace('= G;','= *G;').replace('const vf G','const vf* const G')) for l,s in C['00f7c360'] if 'g' in l]
F('00d8ad88',VV+'struct T { vf z[2]; vf s; };\nextern double tab[];\n','void @(T* t, u16* s, int n, vf* o)',*[f'for (int i = 0; i < n; i++) {{ {b} }}' for b in ('u32 k = *s++; union { vf v; u32 w[4]; } u; u.v = vec_madd(t->s, *(vf*)&tab[k], (vf)(0.0f, 0.0f, 0.0f, 0.0f)); u.w[3] = k | 0x3f000000; *o++ = u.v;','u32 k = *s; union { vf v; u32 w[4]; } u; u.v = vec_madd(t->s, *(vf*)((char*)tab + k * 8), (vf)(0.0f, 0.0f, 0.0f, 0.0f)); u.w[3] = k | 0x3f000000; o[i] = u.v; s++;','u32 k = *s++; union { vf v; u32 w[4]; } u; u.v = vec_madd(t->s, *(vf*)&tab[k], (vf)(0.0f, 0.0f, 0.0f, 0.0f)); u.w[3] = k | 0x3f000000; o[i] = u.v;','u32 k = *s++; union { vf v; u32 w[4]; } u; vf r = vec_madd(t->s, *(vf*)&tab[k], (vf)(0.0f, 0.0f, 0.0f, 0.0f)); *o = r; u.v = r; u.w[3] = k | 0x3f000000; *o = u.v; o++;')])
F('00d8e648',VV+'struct T { int z[16]; float* d; };\nstruct M { float f[12]; };\n','void @(T* t, u16* s, int n, float* q)',*[f'for (int i = 0; i < n; i++) {{ {k} float* p = {p}; {w} }}' for k in ('u32 k = *s++;','int k = *s; s++;') for p in ('&((M*)t->d)[(int)k >> 2].f[k & 3]','t->d + ((int)k >> 2) * 12 + (k & 3)') for w in ('q[0] = p[0]; q[1] = p[4]; q[2] = p[8]; union { vf v; u32 w[4]; } u; u.v = *(vf*)q; u.w[3] = k | 0x3f000000; *(vf*)q = u.v; q += 4;',)])
F('00f5c6a8',VV+'struct D { vf* d; };\n','void @(float* s, int st, int n, int k, int o, D* d)',*[f'{p} for (int i = 0; i < n; i++) {{ union {{ vf v; float f[4]; int w[4]; }} u; u.f[0] = *s; u.w[1] = 0; u.w[2] = 0; u.w[3] = 0; {b} }}' for p in ('s += o + k * st;','s = s + (o + k * st);','s = &s[o + k * st];','float* q = s + (o + k * st); s = q;') for b in ('d->d[i] = u.v; s += st;','s += st; d->d[i] = u.v;')])
F('00f579c0',VV+'struct E { vf a, b; };\nstruct R { int z[2]; int o; int n; E* d; E& at(int j) { return d[(j + o) % n]; } };\nstruct T { int z[4]; R** r; };\n','void @(T* t, int, int i, E* o)','R* r = t->r[i]; int n = r->n; for (int j = 0; j < n; j++) o[j] = r->at(j);','R* r = t->r[i]; int n = r->n; for (int j = 0; j < n; j++) { *o++ = r->at(j); }','R* r = t->r[i]; int n = r->n; for (int j = 0; j < n; j++) { E& q = o[j]; E& e = r->at(j); q.a = e.a; q.b = e.b; }','R* r = t->r[i]; int n = r->n; for (int j = 0; j < n; j++) { E& e = r->at(j); vf a = e.a; vf b = e.b; o[j].a = a; o[j].b = b; }')
F('00fe57f8','struct E { int z[4]; float d; int y[15]; };\nstruct T { int z[14]; int cap; int n; };\nstruct CC { E* p; };\n','E* @(T* t, E* a, CC* c, float d, float* o)',*[f'if (t->cap > t->n) {{ t->n++; {x} *o = -1.0f; return a; }} E* b = a; for (int i = 1; i < t->n; i++) {{ {y} }} if (d < b->d) {{ *o = b->d; return b; }} return 0;' for x in ('a = c->p; c->p++;','a = c->p; c->p += 1;') for y in ('if (a[i].d > b->d) b = &a[i];','E* e = a + i; if (e->d > b->d) b = e;')],'if (t->cap > t->n) { t->n++; a = c->p; c->p++; *o = -1.0f; return a; } E* b = a; int n = t->n; a++; for (int i = 1; i < n; i++, a++) { if (a->d > b->d) b = a; } if (d < b->d) { *o = b->d; return b; } return 0;')
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,1,30)
    except Exception as e: print(a,'EXC',str(e)[:200])
