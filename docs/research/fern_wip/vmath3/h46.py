from h33 import *
V='''struct V2 { vf4 m; inline V2() {} inline V2(vf4 v) : m(v) {}
inline V2& x(vf4 w) { m = vec_sld(m, m, 0); m = vec_sld(m, w, 4); m = vec_sld(m, m, 12); return *this; }
inline V2& y(vf4 w) { m = vec_sld(m, m, 4); m = vec_sld(m, w, 4); m = vec_sld(m, m, 8); return *this; }
inline V2& z(vf4 w) { m = vec_sld(m, m, 8); m = vec_sld(m, w, 4); m = vec_sld(m, m, 4); return *this; }
inline V2& X(vf4 w) { m = vec_sld(vec_sld(vec_sld(m, m, 0), w, 4), vec_sld(vec_sld(m, m, 0), w, 4), 12); return *this; }
};
struct A { int p; char* q; };
'''
Z='VF4(0.0f)'
T={}
for pn,(sg,rt) in {'v':('V2 F(A* a, V2 v)','return v;'),'f':('vf4 F(A* a, V2 v)','return v.m;'),'n':('void F(A* a, V2 v)',''),'q':('vf4 F(A* a, vf4 q)','return v.m;')}.items():
  for bn,b in {'a':f'if (!a->q) {{ v.x({Z}); v.y({Z}); }} RT','b':f'if (a->q) RX v.x({Z}); v.y({Z}); RT','c':f'if (!a->q) {{ vf4 z = {Z}; v.x(z).y(z); }} RT'}.items():
    b=b.replace('RT',rt).replace('RX',rt or 'return;')
    if pn=='q': b='V2 v(q); '+b
    T[pn+bn]=H+'}\n'+V+'extern "C" {\n'+sg.replace('F(','fn_0040ffe8(')+' { '+b+' }\n}\n'
go(0x40ffe8,T,6)
T={}
for ty,at in {'c':'*(float*)(a->q + (int)(i * 16 + K) + 12)','d':'*(float*)((char*)(a->q + (int)(i * 16 + K)) + 12)','e':'((float*)(a->q + (int)((i << 4) + K)))[3]','r':'((R*)(a->q + 3056))[i]'}.items():
  for fn,(sg,r) in {'f':('float F(A* a, u32 i, V2* v, float f)','return f;'),'v':('void F(A* a, u32 i, V2* v)','return;'),'vi':('void F(A* a, int i, V2* v)','return;')}.items():
    zz=f'v->x({Z}); v->y({Z}); v->z({Z});'; ii='(u32)i'
    g=lambda k: at.replace('K',str(3056+4*k))
    s=' '.join(f'((float*)v)[{k}] = {g(k)};' for k in range(3))
    for bn,b in {'a':f'if (a->q && {ii} <= 3) {{ {s} }} else {{ {zz} }} {r}','b':f'if (!a->q || {ii} > 3) {{ {zz} {r} }} {s} {r}','c':f'if (!a->q) {{ {zz} {r} }} if ({ii} > 3) {{ {zz} {r} }} {s} {r}'}.items():
      T[ty+fn+bn]=H+'}\n'+V+'extern "C" {\n'+sg.replace('F(','fn_00410238(')+' { '+b+' }\n}\n'
if __name__=='__main__': (go(0x410238,T,6), open('build/try/ke/w4.cpp','w').write(T['cfb']))
