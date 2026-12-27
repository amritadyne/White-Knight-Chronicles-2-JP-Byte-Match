from rf1 import *
import re
s=open(S+'/keep/qz_00b2ea18.cpp').read(); V=[]
i=s.index('void f('); t=s[:i]
for pt,m in (('u64','y'),('int','i'),('s64','x'),('long','l'),('unsigned long','m'),('u32','j')):
 for at in (pt,'u64','int','u32'):
  for r in ('Sb* b = (Sb*)(u32)h;','Sb* b = (Sb*)h;'):
    u=re.sub(r"void al\(\) \{.*? en\(\); \}(?= \})","",t).replace('fn_00b31fa8(void*)','fn_00b31fa8(%s)'%at).replace('fn_00b31fa8(this)','fn_00b31fa8((%s)(u32)this)'%at)
    u=u.replace('fn_00b31fa8(b)','fn_00b31fa8((%s)(u32)b)'%at)
    b='if (b->m_48 == 2) b->r2(); else if (b->m_48 > 2) b->r3(); else if (b->m_48 == 1) b->r1(); else { TW b->en(); return; } fn_00b31fa8(h); b->en(); }\n'.replace('TW',TW)
    V.append(u+'void f(%s h) { '%pt+r+' '+b+'// as ._Z1f%s 00b2ea18\n'%m)
try2('00b2ea18',V)
r,D=bat.score('00b2ea18',V,fl=['-O2']); print(r); bat.show('00b2ea18',D[0],900)
