import h60; from h33 import *
t=h60.T['naif']; T={}
i=t.index('inline V2& x('); j=t.index('};',i)
def mk(f):
    return '\n'.join('inline V2& %s(vf4 w) { %s return *this; }'%(n,f(a,b)) for n,a,b in (('x',0,12),('y',4,8),('z',8,4)))+'\n'
F={'tmp':lambda a,b:f'vf4 t = vec_sld(m, m, {a}); t = vec_sld(t, w, 4); m = vec_sld(t, t, {b});',
'tm2':lambda a,b:f'vf4 t = vec_sld(m, m, {a}); vf4 u = vec_sld(t, w, 4); m = vec_sld(u, u, {b});',
'tm3':lambda a,b:f'vf4 t = vec_sld(m, m, {a}); t = vec_sld(t, w, 4); t = vec_sld(t, t, {b}); m = t;',
'cp':lambda a,b:f'vf4 t = m; t = vec_sld(t, t, {a}); t = vec_sld(t, w, 4); t = vec_sld(t, t, {b}); m = t;',
'mix':lambda a,b:f'm = vec_sld(m, m, {a}); vf4 t = vec_sld(m, w, 4); m = vec_sld(t, t, {b});',
'V':lambda a,b:f'V2 t(vec_sld(m, m, {a})); t.m = vec_sld(t.m, w, 4); m = vec_sld(t.m, t.m, {b});'}
for k,f in F.items():
    T[k]=t[:i]+mk(f)+t[j:]
if __name__=='__main__':
  go(0x819838,T,6)
  U={}
  for k,x in T.items():
    v=x[x.index('struct V2'):x.index('};',x.index('struct V2'))+2]
    for sn,(sg,r) in {'V':('V2 F(A* a, V2 v)','return v;'),'f':('vf4 F(A* a, V2 v)','return v.m;'),'q':('vf4 F(A* a, vf4 q)','return v.m;')}.items():
      for bn,b in {'a':'if (!a->q) { v.x(VF4(0.0f)); v.y(VF4(0.0f)); } '+r,'b':f'if (a->q) {r} v.x(VF4(0.0f)); v.y(VF4(0.0f)); {r}'}.items():
        U[k+sn+bn]=H+'}\n'+v+'\nstruct A { int p; char* q; };\nextern "C" {\n'+sg.replace('F(','fn_0040ffe8(')+' { '+('V2 v(q); ' if sn=='q' else '')+b+' }\n}\n'
  go(0x40ffe8,U,5)
