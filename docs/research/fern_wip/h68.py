from h33 import *
D='''struct V4 { vf4 m; inline V4() {} inline V4(vf4 v) : m(v) {} inline V4(const V4& o) { m = o.m; } inline V4& operator=(const V4& o) { m = o.m; return *this; } inline V4 operator-(const V4& o) const { return V4(vec_sub(m, o.m)); } inline V4 operator+(const V4& o) const { return V4(vec_add(m, o.m)); } inline V4& operator+=(const V4& o) { *this = *this + o; return *this; } };
struct M { V4 r[4], a, b, x, y, last; };
struct RM { V4 r[4]; };
static inline V4 msk(V4 v) { return V4(vec_and(v.m, (vf4)(vu4){0xffffffff,0xffffffff,0xffffffff,0})); }
static inline void clr(V4& v) { v.m = vec_and(v.m, (vf4)(vu4){0xffffffff,0xffffffff,0xffffffff,0}); }
extern "C" void fn_010571d4(V4* o, const M& m, const V4& v);
'''
T={}
for sn,(sg,p) in {'p':('void F(const V4* p, M* m)','*p'),'r':('void F(const V4& p, M* m)','p')}.items():
  for i,b in enumerate(['V4 d = P - m->last; m->last = P;','V4 d; d = P - m->last; m->last = P;','V4 d(vec_sub(P.m, m->last.m)); m->last.m = P.m;']):
    for j,c in enumerate(['V4 r; fn_010571d4(&r, *m, d); clr(r); m->a += r; m->b += r;','V4 r; fn_010571d4(&r, *m, d); r = msk(r); m->a += r; m->b += r;','V4 r; fn_010571d4(&r, *m, d); clr(r); m->a.m = vec_add(m->a.m, r.m); m->b.m = vec_add(m->b.m, r.m);','V4 r; fn_010571d4(&r, *m, d); clr(r); V4 s = r; m->a += r; m->b += s;']):
      T[f'{sn}{i}{j}']=H+'}\n'+D+'extern "C" {\n'+sg.replace('F(','fn_00fd0cf8(')+' { '+b.replace('P',p)+' '+c+' }\n}\n'
if __name__=='__main__':
  go(0xfd0cf8,T,5); R=sorted(E3(0xfd0cf8,T)); open('build/try/ke/fd.cpp','w').write(T[R[0][1]])
