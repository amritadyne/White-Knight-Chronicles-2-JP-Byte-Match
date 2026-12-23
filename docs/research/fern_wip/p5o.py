import p5n; from p5n import *
PN=dict(C); C.clear()
s=PN['00c8e590'][1][1]
C['00c8e590']=[('a',s.replace('while (n > h) {','if (n > h) do {').replace('n -= q; }','n -= q; } while (h < n);')),('b',s.replace('while (n > h) {','if (n > h) do {').replace('n -= q; }','n -= q; } while (n > h);')),('c',s.replace('while (n > h) {','if (n > h) do {').replace('n -= q; }','n -= q; } while (h < n);').replace('a3(b, q','a3(&b[0], q')),('d',s.replace('while (n > h)','while (h - n < 0)')),('e',s.replace('while (n > h) {','if (n > h) do {').replace('n -= q; }','n -= q; } while (h < n);').replace('Sy* s;','Sy* s; void a3(ND** b, int q, int c, u32 z) { s->a3(b, q, c, z); }').replace('m->s->a3(','m->a3('))]
for a in ('00d7a330','00d7a508'):
  s=PL[a][0][1].replace('m0 = m1 = m2 = m3 = 0;','m0 = 0; m1 = 0; m2 = 0; m3 = 0;')
  lp=s[s.index('for (int i = 0; i < 8'):s.index(' }\n// as')]
  t=s.replace(lp,'').replace('int y[2]; void* p[8][8];','int y;').replace('Hk<E> a; void* m0','Hk<E> a0; void* m0').replace('char z[7588 - 268];','')
  t=t.replace('struct T : B0','struct M { int y; void* p[8][8]; char z[7588 - 268]; Hk<E> a; ~M() { %s } };\nstruct T : B0'%lp).replace('int y;  Hk<E> a0;','int y; M a;')
  C[a]=[('m',t),('n',s.replace(lp,'T* t = this; '+lp.replace('p[i][j]','t->p[i][j]')))]
for a in ('00de6998','00de6c18'):
  s=PN[a][1][1]
  C[a]=[('a',s.replace('for (int i = 0; i < n; i++)','for (int i = n; i > 0; i--)')),('b',s.replace('P* o = a.ex(n);','int m = n; P* o = a.ex(n);').replace('i < n; i++','i < m; i++')),('c',s.replace('P* o = a.ex(n);','int m = n; P* o = a.ex(m);').replace('i < n; i++','i < m; i++')),('d',s.replace('sp(r)','sp(this->r)').replace('P* o = a.ex(n);','T* t = this; P* o = t->a.ex(n);').replace('this->r','t->r')),('e',s.replace(': R1(24), r(f) {',': R1(24) { r = f;')),('f',s.replace('int n, float f) : R1(24), r(f) { P* o','int n, float f) : R1(24), r(f) { ad(s, n); }\nvoid T::ad(const vf4* s, int n) { P* o').replace('virtual ~T(); };','void ad(const vf4*, int); virtual ~T(); };').replace('void T::ad','inline void T::ad'))]
HP2=HP.replace('void push(const T& x) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = x; }','T& ex1() { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); int k = n; n = k + 1; return d[k]; }')
s=PN['00d78c20'][0][1].replace(HP,HP2)
C['00d78c20']=[(str(k)+l,s.replace('P p; p.a = a; p.b = b; l.push(p);',x).replace('l[i].b == a) fn','a == l[i].b) fn').replace('i < n; i++) d[i] = d[i + 1]',y)) for k,x in enumerate(('P& p = l.ex1(); p.a = a; p.b = b;','P& p = l.ex1(); p.b = b; p.a = a;')) for l,y in (('','i < n; i++) d[i] = d[i + 1]'),('g','n > i; i++) d[i] = d[i + 1]'))]
s=PN['00b60120'][0][1].replace('t->e >= p + 16','t->e > p + 16')
C['00b60120']=[('a',s.replace('n->nx = 0; n->a = 0; n->b = 0; n->c = 0;','n->a = 0; n->b = 0; n->c = 0; n->nx = 0;')),('b',s)]
s=PN['00d76408'][1][1]
i=s.index('u16* p = o->ex(n * 3'); j=s.index('break; } }',i)
C['00d76408']=[(str(k)+l,s[:i]+x.replace('n * 3 - 6',y)+s[j:]) for l,y in (('','n * 3 - 6'),('t','(n - 2) * 3')) for k,x in enumerate(('u16* p = o->ex(n * 3 - 6); int v = b + 1; for (int i = 2; i < n; i++) { *p++ = v - 1; if (i & 1) { *p++ = v + 1; *p++ = v; } else { *p++ = v; *p++ = v + 1; } v++; } ','u16* p = o->ex(n * 3 - 6); int v = b; for (int i = 2; i < n; i++) { *p++ = v; if (i & 1) { *p++ = v + 2; *p++ = v + 1; } else { *p++ = v + 1; *p++ = v + 2; } v++; } '))]
C['00b3970c']=[(l,s.replace('u8 on','bool on')) for l,s in PN['00b3970c']]
s=PN['00df1760'][1][1]
C['00df1760']=[(l,s.replace('void fn_00df1760(S* s, int i, M* o) {','void fn_00df1760(const void* s_, int i, M* o) { S* s = (S*)s_;').replace('S* s, int, M*','const void*, int, M*')) for l,s in PN['00df1760']]
C['00df1760']+=[(l+'x',s.replace('o->d = VF4(0.0f); }','o->d = VF4(0.0f); }').replace('o->a = VF4(0.0f); o->b = VF4(0.0f); o->c = VF4(0.0f); ((float*)&o->a)[0] = 1.0f; ((float*)&o->b)[1] = 1.0f; ((float*)&o->c)[2] = 1.0f;','vf4 z = VF4(0.0f); o->a = z; o->b = z; o->c = z; f[0] = 1.0f; f[5] = 1.0f; f[10] = 1.0f;')) for l,s in C['00df1760']]
s=PN['00db3de8'][0][1].replace('get(int, char*)','get(u32, char*)').replace('int key;','u32 key;').replace('struct E { int k;','struct E { u32 k;')
C['00db3de8']=[('a',s),('b',s.replace('Cd k(b); int n = l.m_size; E* p = l.m_data;','int n = l.m_size; E* p = l.m_data; Cd k(b);')),('c',s.replace('Cd k(b); int n = l.m_size; E* p = l.m_data;','E* p = l.m_data; int n = l.m_size; Cd k(b);')),('d',s.replace('Cd k(b); int n = l.m_size; E* p = l.m_data;','E* p = l.m_data; Cd k(b); int n = l.m_size;'))]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,44)
    except Exception as e: print(a,'EXC',str(e)[:200])
