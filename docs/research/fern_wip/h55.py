import h46
from h33 import *
Z='VF4(0.0f)'; T={}
D={'st':'static inline void E(vf4* p, vf4 w, int) {}\nstruct V2 { vf4 m; inline void x(vf4 w) { vf4 t = vec_sld(m, m, 0); t = vec_sld(t, w, 4); vec_st(vec_sld(t, t, 12), 0, (float*)&m); } inline void y(vf4 w) { vf4 t = vec_sld(m, m, 4); t = vec_sld(t, w, 4); vec_st(vec_sld(t, t, 8), 0, (float*)&m); } };\n',
'un':'union V2 { vf4 m; float f[4]; inline void x(vf4 w) { m = vec_sld(m, m, 0); m = vec_sld(m, w, 4); m = vec_sld(m, m, 12); } inline void y(vf4 w) { m = vec_sld(m, m, 4); m = vec_sld(m, w, 4); m = vec_sld(m, m, 8); } };\n',
'cp':'struct V2 { vf4 m; inline V2() {} inline V2(const V2& o) { m = o.m; } inline void x(vf4 w) { m = vec_sld(m, m, 0); m = vec_sld(m, w, 4); m = vec_sld(m, m, 12); } inline void y(vf4 w) { m = vec_sld(m, m, 4); m = vec_sld(m, w, 4); m = vec_sld(m, m, 8); } };\n',
'pl':'struct V2 { vf4 m; inline void x(vf4 w) { m = vec_sld(m, m, 0); m = vec_sld(m, w, 4); m = vec_sld(m, m, 12); } inline void y(vf4 w) { m = vec_sld(m, m, 4); m = vec_sld(m, w, 4); m = vec_sld(m, m, 8); } };\n'}
AV='struct A { int p; char* q; };\n'
for dn,d in D.items():
  for sn,sg in {'V':'V2 F(A* a, V2 v)','f':'vf4 F(A* a, V2 v)','Vq':'V2 F(A* a, vf4 v_)','n':'void F(A* a, V2 v)'}.items():
    for bn,b in {'a':f'if (!a->q) {{ v.x({Z}); v.y({Z}); }} RT','b':f'if (a->q) RT v.x({Z}); v.y({Z}); RT','p':f'V2* w = &v; if (a->q) RP w->x({Z}); w->y({Z}); RP','u':f'V2* w = (V2*)(u32)&v; if (a->q) RP w->x({Z}); w->y({Z}); RP'}.items():
      b=b.replace('RT','return v.m;' if sn=='f' else 'return;' if sn=='n' else 'return v;').replace('RP','return w->m;' if sn=='f' else 'return;' if sn=='n' else 'return *w;')
      if sn=='Vq': b='V2 v; v.m = v_; '+b
      T[dn+sn+bn]=H+'}\n'+d+AV+'extern "C" {\n'+sg.replace('F(','fn_0040ffe8(')+' { '+b+' }\n}\n'
go(0x40ffe8,T,6)
from pathlib import Path
b=sorted((E3(0x40ffe8,T)) or [])[0]; open('build/try/ke/ff.cpp','w').write(T[b[1]])
t=open(os.environ['S']+'/ok2/00410238.cpp').read()
for a,o in ((0x410418,3024),(0x410508,2912)):
    go(a,{'x':re.sub(r'(\(u32\)i|\bi) (>|<=) 3\b',r'\1 \2 1',t).replace('00410238','%08x'%a).replace('764',str((o)//4))},1)
