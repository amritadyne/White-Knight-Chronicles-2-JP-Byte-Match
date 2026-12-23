from h29 import *
a=0xe896cc; T={}
pre='struct MK { vector unsigned int m[4]; };\nextern MK g_masks;\nextern const vector unsigned int g_m3;\nextern vec g_mv;\nextern vec g_one;\n'
for mk in ('g_masks.m[0]','g_m3','(vector unsigned int)g_mv'):
  for on in (one,'g_one'):
    for k,b in Z.items():
        T[f'{mk} {on[:5]} {k}']=y2[:y2.index('void fn_00e896cc')]+pre+'static inline vector float rc(vector float a, vector float b) { '+b.replace('vector float m = (vector float)M','vector unsigned int m = M').replace('M',mk).replace('O',on)+' }\n'+y2[y2.index('void fn_00e896cc'):]
print('==='); go(a,T,6)
