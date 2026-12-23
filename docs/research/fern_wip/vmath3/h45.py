from h33 import *
from h43 import P as PP
from h44 import SIG
P=PP.replace('WW','vsplat(w)')
T={}
for bn,b in {'a':'V3 s = n->s; V3 t = n->t; vm_mat4 m = app(m4(M3(n->q), t), s); RR','c':'V3 s = n->s; V3 t = n->t; vm_mat4 m = app(m4(M3(n->q), t), s); QQ'}.items():
  for r,(sg,x,y) in {'v':('vm_mat4 F(N2* n)','return trp(m);','vm_mat4 r = trp(m); return r;'),'vc':('const vm_mat4 F(const N2& n_)','return trp(m);','return vm_mat4(trp(m));'),'p':('vm_mat4* F(vm_mat4* o, N2* n)','*o = trp(m); return o;','return &(*o = trp(m));'),'r':('vm_mat4& F(vm_mat4& o, N2* n)','o = trp(m); return o;','return o = trp(m);'),'pr':('vm_mat4* F(vm_mat4& o, N2* n)','o = trp(m); return &o;','return &(o = trp(m));')}.items():
    bb=b.replace('RR',x).replace('QQ',y)
    if r=='vc': bb='const N2* n = &n_; '+bb
    T[r+bn]=H+'}\n'+P+SIG+'struct N2 { vf4 q; V3 t; V3 s; };\nextern "C" {\n'+sg.replace('F(','fn_00c7e11c(')+' { '+bb+' }\n}\n'
if __name__=='__main__': go(0xc7e11c,T,10)
