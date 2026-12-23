import o3w; from o3w import *
OLD=dict(C); C.clear()
F('00f771f0','struct P { int z[4]; int n; };\nstruct T { P* p; int z[6]; Ar<int> a; u8 b0, b1; };\nstruct HB { u8 b; HB(bool x) : b(x) {} HB(const HB& o) : b(o.b) {} };\n','HB @(T* t)',*[f'int n = t->p->n; for (int i = 0; i < n; i++) {f} if (t->b1) for (int i = 0; i < n; i++) if (t->a[i] & 1) return false; if (t->b0) for (int i = 0; i < n; i++) if (t->a[i] & 2) return false; return true;' for f in ('if ((t->a[i] & 1) && (t->a[i] & 2)) return false;','{ int x = t->a[i]; bool l = x & 1; bool h = x & 2; if (l && h) return false; }','{ bool h = t->a[i] & 2; bool l = t->a[i] & 1; if (l && h) return false; }','{ int h = t->a[i] & 2; int l = t->a[i] & 1; if (l && h) return false; }')])
for a in ('00c93628','00c93460','00c93828'):
  C[a]=[]
  for l,s in OLD[a]:
    if a=='00c93828': s=s.replace('int z[2]; };\nstruct Cl','int z[4]; };\nstruct Cl')
    s=s.replace('int num() { int r = n; Cl* c = pa; while','int num() { Cl* c = pa; int r = n; while').replace('int num() { int r = n; for (Cl* c = pa; c;','int num() { Cl* c = pa; int r = n; for (; c;')
    C[a].append((l,s))
F('00c8e768','struct ND { ND* nx; };\nstruct FL { ND* h; int n; ND* get() { ND* r = h; if (r) { n--; h = r->nx; } return r; } };\nstruct SY { '+vt(3,'void go(ND**, int, int, void*)')+'};\nstruct T { int z; SY* s; int y[8]; FL f[17]; int sz[17]; void fl(int i, void* x) { BODY } };\n','void @(T* t, int i, void* x)','t->fl(i, x);')
S0=C['00c8e768'][0][1]
C['00c8e768']=[(str(i),S0.replace('BODY',b)) for i,b in enumerate([f'{q} {lp}' for q in ('int m = sz[i]; FL& f_ = f[i]; int n = f_.n;','FL& f_ = f[i]; int m = sz[i]; int n = f_.n;','FL& f_ = f[i]; int n = f_.n; int m = sz[i];') for lp in ('while (n > 0) { ND* b[4]; int k = n < 4 ? n : 4; for (int j = 0; j < k; j++) b[j] = f_.get(); s->go(b, k, m, x); n -= k; }','ND* b[4]; while (n > 0) { int k = n > 4 ? 4 : n; for (int j = 0; j < k; j++) b[j] = f_.get(); n -= k; s->go(b, k, m, x); }')])]
for a in ('00ca6ac0','00ca69a0'):
  C[a]=[]
  for l,s in OLD[a]:
    for i,p in enumerate(('m->put(1, p, 24);',)):
      for j,q in enumerate(('FLs& g = f[i]; if (f[i].n < lim) { g.n++; *(void**)p = g.head; g.head = p; } else fn_00c8e590(this, i, p, c);','if (f[i].n < lim) { FLs& g = f[i]; g.n++; *(void**)p = g.head; g.head = p; } else fn_00c8e590(this, i, p, c);','if (f[i].n < lim) { FLs* g = &f[i]; void* h = g->head; g->n = g->n + 1; *(void**)p = h; g->head = p; } else fn_00c8e590(this, i, p, c);','if (f[i].n < lim) { FLs* g = &f[i]; void* h = g->head; g->n++; *(void**)p = h; g->head = p; } else fn_00c8e590(this, i, p, c);')):
        t=s.replace('FLs& f = m->f[1]; if (f.n < m->lim) { f.n++; *(void**)p = f.head; f.head = p; } else fn_00c8e590(m, 1, p, 24);',p).replace('FLs f[16]; };','FLs f[16]; void put(int i, void* p, int c); };').replace('struct Ob {','inline void Mem::put(int i, void* p, int c) { %s }\nstruct Ob {'%q)
        C[a].append((l+str(j),t))
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,1,40)
    except Exception as e: print(a,'EXC',str(e)[:200])
