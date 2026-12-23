import o3e; from o3e import *
from o3i import vt
C.clear()
F('00f3fc20','struct V { '+vt(6,'void go(float)')+'int y[2]; u8 f; u8 g[7]; float t; float add(float d) { return d + t; } void up(float d) { t = d + t; } };\nstruct T { int z[11]; Ar<V*> a; };\n','void @(T* t, float d)','Ar<V*>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { V* v = a[i]; if (v->f & 1) continue; float q = d; q += v->t; v->t = q; v->go(d); }','Ar<V*>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { V* v = a[i]; if (v->f & 1) continue; v->t = v->t + d; v->go(d); }','Ar<V*>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { V* v = a[i]; if (v->f & 1) continue; float q = v->t; v->t = q + d; v->go(d); }','Ar<V*>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { V* v = a[i]; if (v->f & 1) continue; float q = v->t; q = d + q; v->t = q; v->go(d); }','Ar<V*>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { V* v = a[i]; if (v->f & 1) continue; float& q = v->t; q = d + q; v->go(d); }')
F('00dd5068','struct E { int z[3]; int k; };\nstruct T { int z[5]; u8 d; int y[3]; Ar<E> a; int w[4]; u8 m; };\nextern "C" void fn_00da39f8(u32, void*, u32, int*);\nextern "C" void fn_00da39f8b(u32, u32, u32, u32);\n','void @(T* t, char* x, int m)','Ar<E>& a = t->a; t->m = m; u32 f = m != 5; for (int i = 0; i < a.n; i++) fn_00da39f8(i, x, f, &a[i].k); t->d = 1;','t->m = m; Ar<E>& a = t->a; bool f = m != 5; for (int i = 0; i < a.n; i++) fn_00da39f8(i, x, f, &a[i].k); t->d = 1;','Ar<E>& a = t->a; t->m = m; u32 f = m != 5; for (u32 i = 0; (int)i < a.n; i++) fn_00da39f8(i, x, f, &a[i].k); t->d = 1;')
B=[]
for q in ('M** q = t->m; u32 n = t->n; int* c = t->c;','u32 n = t->n; M** q = t->m; T* u = t;'):
 for l1 in ('for (u32 i = 0; i < n; i++, q++) { M* m = *q;','for (u32 i = 0; i < n; i++) { M* m = q[i];','for (u32 i = 0; i != n; i++) { M* m = t->m[i];'):
  for ct in ('t->c[s] = t->c[s] + 1;','int& r = t->c[s]; r++;','int* r = &t->c[s]; ++*r;','t->inc(s);'):
   B.append(f'{q} {l1} u32 k = m->n; for (u32 j = 0; j < k; j++) {{ I* x = m->a[j]; if (x->id == IDD) {{ u32 s = x->s; if (s <= LIM) {{ {ct} }} }} }} }}')
I2='struct I { int z[3]; int id; int y[9]; u32 s; };\nstruct M { int z[5]; int n; I** a; };\n'
F('00b238c8',I2+'struct T { int z[7]; int n; M** m; int y; int c[8]; void inc(u32 i) { c[i]++; } };\n','void @(T* t)',*[b.replace('IDD','10').replace('LIM','2') for b in B])
F('00b69ab8','typedef __vector float vf;\nstruct O { '+vt(8,'void go()')+'};\nstruct AA { int cap; int n; O** a; O** b() { return a; } O** e() { return a + n; } };\nstruct M4 { vf v[4]; M4& operator=(const M4& o) { vf a = o.v[0], b = o.v[1], c = o.v[2], d = o.v[3]; v[0] = a; v[1] = b; v[2] = c; v[3] = d; return *this; } M4(const M4& o) { v[0] = o.v[0]; v[1] = o.v[1]; v[2] = o.v[2]; v[3] = o.v[3]; } M4(){} };\nstruct T { int z[24]; M4 a; M4 b; AA l; void go(); void cp() { b = a; } };\nstruct T2 { int z[24]; vf a[4]; vf b[4]; AA l; };\n','void @(T* t)',*[f'AA* l = &t->l; {c} O** e = l->e(); for (O** p = l->b(); e != p; p++) (*p)->go();' for c in ('t->cp();','M4 x(t->a); t->b = x;','T2* u = (T2*)t; vf a = u->a[0], b = u->a[1], c = u->a[2], d = u->a[3]; u->b[0] = a; u->b[3] = d; u->b[1] = b; u->b[2] = c;','M4 x = t->a; t->b.v[0] = x.v[0]; t->b.v[1] = x.v[1]; t->b.v[2] = x.v[2]; t->b.v[3] = x.v[3];','vf a = t->a.v[0], b = t->a.v[1], c = t->a.v[2], d = t->a.v[3]; t->b.v[3] = d; t->b.v[2] = c; t->b.v[1] = b; t->b.v[0] = a;')])
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a.startswith('00b') else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    go(a,it,1,24)
