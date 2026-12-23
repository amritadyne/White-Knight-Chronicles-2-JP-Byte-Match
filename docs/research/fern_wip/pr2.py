import fam,itertools
def rd(a): return open(f'build/try/ke/{a:08x}.cpp').read()
def al(a,old,news):
    s=rd(a); assert old in s,old; T={'0':s}
    for i,n in enumerate(news): T[f'{i}:{n[:60]}']=s.replace(old,n)
    fam.sv(a,T,2)
P=itertools.permutations
al(0x33858,'r->c = s; r->b = u; r->a = t;',[' '.join(p) for q in (('r->c = t;','r->b = u;','r->a = s;'),('r->c = s;','r->b = u;','r->a = t;')) for p in P(q)])
al(0x495dd4,'M->cur = 0; M->n = n; fn',['M->n = n; M->cur = 0; fn','*(u32*)&M->n = n; M->cur = 0; fn','M_* m = M; m->n = n; m->cur = 0; fn','It24* l = M->list; M->n = n; M->cur = 0; fn'])
al(0x4309ac,'int x = fn_00041b4c(a++); int y = fn_00041b4c(a); M_* m = M; P* p = &m->v[m->cur]; p->q.i = m->pool + x;',['int x = fn_00041b4c(a++) * 4; int y = fn_00041b4c(a); M_* m = M; P* p = &m->v[m->cur]; p->q.i = m->pool + x;','u32 x = fn_00041b4c(a++) * 4; int y = fn_00041b4c(a); M_* m = M; int q = m->pool + x; P* p = &m->v[m->cur]; p->q.i = q;','int x = fn_00041b4c(a++) * 4; int y = fn_00041b4c(a); M_* m = M; P& p_ = m->v[m->cur]; P* p = &p_; p->q.i = x + m->pool;'])
al(0x522c6c,'float c[3]; V4 v; for (int i = 0; i < 3; i++) c[i] = fn_00041b4c(a++) / 255.0f;',[x+y+z for x in ('float c[3]; V4 v; ','V4 v; float c[3]; ') for y in ('for (int i = 0; i < 3; i++) ','for (u32 i = 0; i < 3; i++) ','for (int i = 0; i < 3; ++i) ') for z in ('c[i] = fn_00041b4c(&a[i]) / 255.0f;','{ int k = fn_00041b4c(a++); c[i] = k / 255.0f; }','{ c[i] = fn_00041b4c(a) / 255.0f; a++; }','c[i] = (float)fn_00041b4c(a++) / 255.0f;','c[i] = fn_00041b4c(a + i) / 255.0f;')]+['float c[3]; V4 v; float* p = c; for (int i = 0; i < 3; i++) *p++ = fn_00041b4c(a++) / 255.0f;','float c[3]; V4 v; int i = 0; do { c[i] = fn_00041b4c(a++) / 255.0f; i++; } while (i < 3);'])
