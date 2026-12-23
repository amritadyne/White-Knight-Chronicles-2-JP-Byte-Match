import h46; T=h46.T
from h33 import *
V=h46.V; Z='VF4(0.0f)'
T={}
for k,(sg,b) in {'n':('void F(A* a, V2 v)',f'if (!a->q) {{ v.x({Z}); v.y({Z}); }}'),'u':('void F(A* a, V2 v)',f'if (a->q) return; v.x({Z}); v.y({Z});'),'i':('void F(A* a, V2 v)',f'if (!a->q) {{ v.x({Z}).y({Z}); }}'),'vv':('void F(A* a, vf4 v)',f'if (!a->q) {{ ((V2*)&v)->x({Z}); ((V2*)&v)->y({Z}); }}'),'vr':('void F(A* a, vf4 v)',f'V2& r = (V2&)v; if (!a->q) {{ r.x({Z}); r.y({Z}); }}')}.items():
    T[k]=H+'}\n'+V+'extern "C" {\n'+sg.replace('F(','fn_0040ffe8(')+' { '+b+' }\n}\n'
if __name__=='__main__':
    go(0x40ffe8,T,8); open('build/try/ke/ff.cpp','w').write(T['vr'])
