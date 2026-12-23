from h33 import *
NZ={'to':'static inline void nz(hk_col* o) { o->v = vec_madd(o->v, vec_splat(hk_rsqrt(hk_dot3(o->v, o->v)), 0), VF4(0.0f)); }\n',
'l':'static inline void nz(hk_col* o) { vf4 s = vec_splat(hk_rsqrt(hk_dot3(o->v, o->v)), 0); o->v = vec_madd(o->v, s, VF4(0.0f)); }\n',
'q':'static inline void nz(hk_col* o) { vf4 q = o->v; o->v = vec_madd(q, vec_splat(hk_rsqrt(hk_dot3(q, q)), 0), VF4(0.0f)); }\n'}
X='static inline void cr(hk_col* o, const hk_col& a, const hk_col& b) { o->v = cross3(a.v, b.v); }\n'
SS='struct S { char p[32]; hk_mat3 a; hk_mat3 b; };\n'
T={}
for nn,n in NZ.items():
  for cn,c in {'c':lambda m,i:f's->{m}.c{i}','i':lambda m,i:f'(&s->{m}.c0)[{i}]'}.items():
    for on in range(4):
      def side(m,p,q):
        A=[f'{c(m,0)} = {p};',f'nz(&{c(m,0)});',f'{c(m,1)} = {q};',f'nz(&{c(m,1)});',f'cr(&{c(m,2)}, {p}, {q});']
        return ' '.join([A[i] for i in [(0,1,2,3,4),(0,2,1,3,4),(0,2,4,1,3),(0,1,2,3,4)][on]])
      b1,b2=side('a','xa','ya'),side('b','xb','yb')
      for ps,ar in {'1':'const hk_col& xa, const hk_col& xb, const hk_col& ya, const hk_col& yb'}.items():
        w=b1+' '+b2 if on!=3 else ' '.join(x+' '+y for x,y in zip(b1.split('; '),[z+(';' if not z.endswith(';') else '') for z in b2.split('; ')]))
        if on==3: w=' '.join(x.rstrip(';')+'; '+y.rstrip(';')+';' for x,y in zip(b1.split('; '),b2.split('; ')))
        T[f'{nn}{cn}{on}']=H+n+X+SS+f'void fn_00e5ede4(S* s, {ar}) {{ {w} }}\n}}\n'
if __name__=='__main__':
    go(0xe5ede4,T,5)
    a=0xe5bd8c; T={}
    HH=H+'float fn_00c8c8c8(void);\n'+X+'''static inline void m4(hk_col* o, const hk_col& a, float s) { o->v = vec_madd(a.v, hk_splat(s), VF4(0.0f)); }
static inline void a4(hk_col* o, const hk_col& a, float s) { o->v = vec_madd(a.v, hk_splat(s), o->v); }
struct Q { char p[256]; hk_mat3 m; char q[16]; hk_col x; hk_col y; };
'''
    for i,b in enumerate(['hk_col t; cr(&t, s->y, s->x); m4(&s->m.c0, s->x, n); a4(&s->m.c0, t, c); cr(&s->m.c2, s->m.c0, s->y);','hk_col t; cr(&t, s->y, s->x); hk_col r; m4(&r, s->x, n); a4(&r, t, c); s->m.c0 = r; cr(&s->m.c2, r, s->y);','hk_col t; cr(&t, s->y, s->x); m4(&t, t, c); hk_col r; m4(&r, s->x, n); s->m.c0.v = vec_add(r.v, t.v); cr(&s->m.c2, s->m.c0, s->y);','hk_col r; m4(&r, s->x, n); hk_col t; cr(&t, s->y, s->x); a4(&r, t, c); s->m.c0 = r; cr(&s->m.c2, s->m.c0, s->y);']):
      for j,sq in enumerate(['float c = fn_00c8c8c8(); float n = __fsqrts(1.0f - c * c);','float c = fn_00c8c8c8(); float n = __fsqrts(1.0f - (c * c));']):
        for v in ('Q* s',):
          t=HH+f'void fn_00e5bd8c({v}) {{ {sq} {b} }}\n}}\n'
          T[f'{i}{j}']=t; T[f'{i}{j}x']=t.replace('s->m.c0','(&s->m.c0)[0]').replace('s->m.c2','(&s->m.c0)[2]')
    go(a,T,6)
    open('build/try/ke/e5.cpp','w').write(T['30x'])
