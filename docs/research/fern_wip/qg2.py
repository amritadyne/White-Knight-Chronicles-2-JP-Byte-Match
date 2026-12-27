import qg1
from qg1 import *
h=h.replace('struct Op_tw : Op {};','struct Nn { const char* s; u32 z; }; static inline void cpy(char* b, const Nn* n) { fn_00ac7a50(b, n->s, 256); }\nstruct Md_tw : Md {}; struct Op_tw : Op {};')
AC=[]
for pre in ('','Nn* n = (Nn*)&m->s; ','const char** n = &m->s; ','Md_tw* w = (Md_tw*)m; '):
  ms='m->s' if not pre else ('n->s' if 'Nn' in pre else '*n' if '**' in pre else 'w->s')
  for v in ('b.a = m->d48; b.b = m->d64;',):
    for r in ('if (fn_00acc4f8(t, o, 1, b.s, &b.a, &b.b, &p, &q)) fn_00acc2d0(t, o, q, p, b.s); else fn_00acc2d0(t, o, 0, 0, %s);'%ms,):
      AC+=[pre+'if (%s) { X b; fn_00ac7a50(b.s, %s, 256); %s %s } else fn_00acc2d0(t, o, 0, 0, 0);'%(ms,ms,v,r),pre+'X b; if (%s) { fn_00ac7a50(b.s, %s, 256); %s %s } else fn_00acc2d0(t, o, 0, 0, 0);'%(ms,ms,v,r),pre+'if (%s == 0) { fn_00acc2d0(t, o, 0, 0, 0); } else { X b; fn_00ac7a50(b.s, %s, 256); %s %s }'%(ms,ms,v,r)]
o1['AC']=AC
# split BODY into parts
OWNa='C1* c = (C1*)m->c; @QA fn_00acb11c(t, o, @QQ, c, @N1);'
o1['ORD']=[0,1,2,3]
o1['OWN']=['if (m->d32 == 0) { @OA } else { @OB }','if (m->d32 != 0) { @OB } else { @OA }']
o1['OA']=['C1* c = (C1*)m->c; q = m->id; fn_00acb11c(t, o, q, c, gn(c->nm));','C1* c = (C1*)m->c; q = m->id; const char* k = 0; if (*c->nm.s) k = c->nm.s; fn_00acb11c(t, o, q, c, k);','q = m->id; C1* c = (C1*)m->c; fn_00acb11c(t, o, q, c, gn(c->nm));','q = m->id; fn_00acb11c(t, o, q, m->c, gn(((C1*)m->c)->nm));']
o1['OB']=[x+' if (m->ty == 13 && m->er == 0) fn_00ab6ca0(c, 0x100e0100, 3);' for x in ('C2* c = (C2*)m->c; p = m->id; fn_00acbf3c(t, o, p, &c->b, gn(c->nm));','p = m->id; C2* c = (C2*)m->c; fn_00acbf3c(t, o, p, &c->b, gn(c->nm));','C2* c = (C2*)m->c; p = m->id; const char* k = 0; if (*c->nm.s) k = c->nm.s; fn_00acbf3c(t, o, p, &c->b, k);')]
o1['CD']=['t == m->a','m->a == t']
o1['MD']=['Md* m = o->m;','Md_tw* m0 = (Md_tw*)o->m; Md* m = m0;','u32 m0 = (u32)o->m; Md* m = (Md*)m0;']
o1['C16']=['if (mine(t, m)) { m->er = 0; } else { X* x = m->x; @RR fn_00acc2d0(t, o, q, p, x->s); }','if (m->a == 0 && m->id == (void*)t) { m->er = 0; break; } X* x = m->x; @RR fn_00acc2d0(t, o, q, p, x->s);']
CC='fn_00acc4f8(t, o, 1, x->s, &x->a, &x->b, &p, &q)'
o1['RR']=['bool r = %s; m->er = r ? 0 : 0x80010705;'%CC,'m->er = %s ? 0 : 0x80010705;'%CC,'int r = 0; if (!%s) r = 0x80010705; m->er = r;'%CC]
for k in ('BODY',): o1.pop(k)
o1['TT']=['t','((T_tw*)t)']
ORDS=['if (@CD) { @OWN } else { @SW @TL }','if (!(@CD)) { @SW @TL } else { @OWN }','if (@CD) { @OWN return; } @SW @TL','if (likely(!(@CD))) { @SW @TL } else { @OWN }']
o1['TL']=['if (m->er == 0x80010701) m->er = 0;','if (o->m->er == 0x80010701) o->m->er = 0;']
SWt='switch (m->ty) { case 8: case 9: case 10: case 11: case 14: case 15: case 17: case 18: case 19: { @AC } break; case 5: fn_00accd44(t, o); break; case 16: { @C16 } break; default: dn(t, o); }'
SWu='switch (m->ty) { case 5: fn_00accd44(t, o); break; case 16: { @C16 } break; case 8: case 9: case 10: case 11: case 14: case 15: case 17: case 18: case 19: { @AC } break; default: dn(t, o); }'
o1['SW']=[SWt,SWu]
h=h.replace('Md* m = o->m; @BODY','@MD @BODY')
def g2(c):
    x=h.replace('@BODY',ORDS[c['ORD']])
    for k in ('OWN','OA','OB','SW','C16','RR','TL','AC','MD','CD','VT','OW','DV'): x=x.replace('@'+k,c[k])
    return x
if __name__=='__main__': 
    open('build/try/qq.cpp','w').write('#include "wkc2.h"\n'+g2({k:v[0] for k,v in o1.items()})+'\n// as ._Z1fP1TP2Op 00acdf3c\n')
    desc(a,o1,g2,100)
