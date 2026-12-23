import o4d; from o4d import *
OLD=dict(C); OB=dict(o4c.C); C.clear()
B=['if (e->f & 1) { fn_00c922e8(e); } else { e->go(); u8& f = e->fl(); f = f | 1; fn_00c922e8(e); }','if (e->f & 1) { fn_00c922e8(e); continue; } e->go(); u8& f = e->fl(); f = f | 1; fn_00c922e8(e);','bool q = e->f & 1; if (!q) { e->go(); u8& f = e->fl(); f = f | 1; } fn_00c922e8(e);','if (!e->is()) { e->go(); u8& f = e->fl(); f = f | 1; } fn_00c922e8(e);','if ((e->f & 1) == 0) { e->go(); u8& f = e->fl(); f = f | 1; } fn_00c922e8(e);','if (__builtin_expect(!(e->f & 1), 0)) { e->go(); u8& f = e->fl(); f = f | 1; } fn_00c922e8(e);','if ((e->f & 1) != 1) { e->go(); u8& f = e->fl(); f = f | 1; } fn_00c922e8(e);']
for a in ('00f40210','00f405b8'):
  s=OLD[a][0][1]; b0='if (!(e->f & 1)) { e->go(); u8& f = e->fl(); f = f | 1; } fn_00c922e8(e);'
  s=s.replace('u8& fl()','bool is() const { return f & 1; } u8& fl()')
  C[a]=[(str(i),s.replace(b0,b)) for i,b in enumerate(B)]
  C[a]+=[('L'+str(i),s.replace(b0,B[0]).replace('int n = b.n; for (int i = 0; i < n; i++)',l)) for i,l in enumerate(('for (int i = 0, n = b.n; i != n; i++)','int n = b.n; int i = 0; while (i < n)'.replace('while (i < n)','for (; i < n; ++i)')))]
for a in ('00ca6ac0','00ca69a0'):
  C[a]=[(l,s) for l,s in o4b.OLD[a]]
F('00b39404',TR+'extern "C" { __attribute__((noinline)) void stub_0105af08(void*, int); __attribute__((noinline)) void stub_0105af28(void*); __attribute__((noinline)) void stub_0105b228(void*); }\nstruct Mx { int a[6]; u8 ok; void lk() { if (!ok) TRAP(); else stub_0105af08(this, 0); } void un() { if (!ok) TRAP(); else stub_0105af28(this); } };\nstruct Cv { u8 ok; int c[2]; void sg() { if (!ok) TRAP(); stub_0105b228(c); } };\nstruct T { u8 b; int x, y, w; int z[83]; int k; int z2[1054]; Mx m; int z3; Cv c; int cnt; int z4[11]; int c2; };\n','void @(T* t)',*[f'if (t->b) TRAP(); {u} int k = u->k; u->b = 1; {q} t->m.lk(); if ((1 << k) - 1 == u->cnt) {{ u->cnt = 0; u->c2 = 0; }} t->c.sg(); t->m.un();' for u in ('T* u = t;','T* u = (T*)(void*)t;') for q in ('u->y = 0; u->x = 0; u->w = 0;','u->x = 0; u->y = 0; u->w = 0;')])
VH2=VH.replace('int off;','u32 off;')
for a,b in (('00b5dd18','switch (*q) { case 7: m |= 2; break; case 5: m |= 1; break; case 9: m |= 4; break; case 11: m |= 8; break; }'),('00b5de60','u16 k = *q - 13; if (k <= 10) m |= 1 << k;')):
  F(a,VH.replace('int n; int off','u32 n; int off'),'u32 @(Hd* h, L* l)',*[f'u32 r = 0; u32 n = l->n; int bs = h->base; {e} for (int i = 0; i < (int)n; i++, e++) {{ Ob* o = 0; if (e->ix < h->cnt) {ob} u32 m = 0; {p} u16* q = (u16*)((char*)p + 32 + p->off * 16); for (u32 j = 0; j < p->n; j++, q += 2) {{ {b} }} r |= m; }} return r;'.replace('i < (int)n','i != n' if v else 'i < n').replace('int i','u32 i' if not v else 'int i') for v in (0,) for e in ('E* e = (E*)(bs + ((int)h + l->off));','E* e = (E*)((u32)h + l->off + bs);','E* e = (E*)((char*)((u32)h + l->off) + bs);') for ob in ('o = (Ob*)(*(int*)(e->ix * 8 + (u32)h + h->tab + bs) + (u32)h + bs);','o = (Ob*)((u32)h + *(int*)(e->ix * 8 + (u32)h + h->tab + bs) + bs);') for p in ('M* p = (M*)((u32)o + o->o + o->o56);','M* p = (M*)((char*)o + o->o + o->o56);')])
s=OLD['00df3980'][0][1]
C['00df3980']=[(str(i),s.replace('o->rs(t->a.n + t->b.n); int k = 0; Au& a = t->a;',x)) for i,x in enumerate(('int m = t->a.n; m += t->b.n; o->rs(m); int k = 0; Au& a = t->a;','o->rs(t->b.n + t->a.n); int k = 0; Au& a = t->a;','int n1 = t->a.n; int n2 = t->b.n; o->rs(n1 + n2); int k = 0; Au& a = t->a;'))]
C['00df3980']+=[('i'+l,s.replace('int k = 0; Au& a = t->a; for (int i = 0; i < a.n; i++) o->d[k++] = a.d[i].p;','int k = 0; Au& a = t->a; for (; k < a.n; k++) o->d[k] = a.d[k].p;')) for l,s in C['00df3980']]+[('j'+l,s.replace('int k = 0; Au& a = t->a; for (int i = 0; i < a.n; i++) o->d[k++] = a.d[i].p;','int k = 0; Au& a = t->a; for (; k < a.n; k++) o->d[k] = a.d[k].p;').replace('o->d[k++] = b.d[i];','o->d[i + k] = b.d[i];')) for l,s in C['00df3980']]
C['00d83a18']=[(l,s.replace('fn_00c90708(tls_00bdd1b0_0.f_0,','fn_00c90708((void*)tls_00bdd1b0_0.f_0,').replace('fn_00c8fe78(tls_00bdd1b0_0.f_0','fn_00c8fe78((void*)tls_00bdd1b0_0.f_0')) for l,s in OLD['00d83a18']]
for a in ('00de02b8','00de10f8'):
  s=OLD[a][0][1]
  C[a]=[('b',s.replace('x = x_; y = y_;','y = y_; x = x_;')),('c',s.replace('b(0) { a = o; x = x_; y = y_; }','b(0) { a = o; float p = x_; float q = y_; x = p; y = q; }')),('d',s.replace('float x, y;','struct XY { float x, y; } xy;').replace('x = x_; y = y_;','xy.x = x_; xy.y = y_;'))]
C['00b2aa10']=[(l+k,s.replace('u8 e; };',r)) for l,s in OLD['00b2aa10'] for k,r in (('b','bool e; };'),)]
s=OLD['00cb9530'][0][1]
C['00cb9530']=[('a',s.replace('if (o[i].k != (u64)-1) fn_00cb97f4(t, o[i].k, o[i].v);','{ if (o[i].k == (u64)-1) continue; fn_00cb97f4(t, o[i].k, o[i].v); }')),('b',s.replace('if (o[i].k != (u64)-1)','if ((s64)o[i].k != -1)')),('c',s.replace('for (int i = 0; i < c; i++) if (o[i].k != (u64)-1) fn_00cb97f4(t, o[i].k, o[i].v);','E* e = o; for (int i = 0; i < c; i++, e++) if (e->k != (u64)-1) fn_00cb97f4(t, e->k, e->v);'))]
C['00ca6630']=[]
for l,s in OLD['00ca6630']:
  C['00ca6630']+=[(l+'a',s.replace('if (p < 0) return BAD; if','R r = BAD; if (p >= 0) { if').replace('t->p = p; return OK; }','t->p = p; r = OK; } return r; }')),(l+'b',s.replace('if (p > t->b->n)','if (__builtin_expect(p > t->b->n, 0))')),(l+'c',s.replace('if (p > t->b->n)','if (t->b->n < p)')),(l+'d',s.replace('t->p = p; return OK;','t->p = p; return (R)0;').replace('if (p > t->b->n) {','if (p <= t->b->n) ; else {'))]
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,1,30)
    except Exception as e: print(a,'EXC',str(e)[:200])
