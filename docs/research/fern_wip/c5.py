import c4; from c4 import *
z={k:v for k,v in F['00b20814']}; F.clear()
b=z['11Opa']
A='struct B0 : stub_C { Bf b; B0() {} virtual ~B0(); };\n'; assert A in b
L={'1':'struct E0 : stub_C { E0() {} virtual ~E0() {} };\nstruct B0 : E0 { Bf b; B0() {} virtual ~B0() {} };\n',
'2':'struct E0 : stub_C { E0() {} virtual ~E0(); };\nstruct B0 : E0 { Bf b; B0() {} virtual ~B0() {} };\n',
'3':'struct E0 : stub_C { E0() {} };\nstruct B0 : E0 { Bf b; B0() {} virtual ~B0() {} };\n',
'4':'struct E0 : stub_C { E0() {} virtual ~E0() {} };\nstruct B0 : E0 { Bf b; B0() {} };\n'}
sw='case 1: case 32: break; '; assert sw in b
for k,l in L.items():
  for m,t in (('',b),('c',b.replace(sw,'').replace('default: fn_00b15e24','case 1: case 32: break; default: fn_00b15e24')),('d',b.replace(sw,'case 1: break; case 32: break; '))):
    for v,(o1,n1) in {'':('v != 0','v != 0'),'n':('v != 0','v'),'q':('int v; if (fn_00ae3b08(r, &v, x, b)) o->m.b = v != 0;','int v; if (fn_00ae3b08(r, &v, x, b)) o->m.b = (bool)v;')}.items():
     A_('00b20814',k+m+v,t.replace(A,l).replace(o1,n1).replace('u8 b; };\nstruct Bd','bool b; };\nstruct Bd') if v=='n' else t.replace(A,l).replace(o1,n1))
if __name__=='__main__': main()
