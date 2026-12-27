from rf1 import *
import re,itertools
s=open(S+'/keep/qz_00b2ea18.cpp').read(); V=[]
i=s.index('void f('); j=s.index('// as')
m=re.search(r'void en\(\) \{ (.*?) \}',s); en=m.group(1)
for p in itertools.permutations(['m_36 = 0;','m_48 = 0;','m_32 = 0;','m_44 = 0;']):
 for ty in (0,1):
  for k in (0,1,2):
    t=s[:i].replace(en,' '.join(p))
    if ty: t=t.replace('u32 m_44;','void* m_44;')
    b='if (b->m_48 == 2) b->r2(); else if (b->m_48 > 2) b->r3(); else if (b->m_48 == 1) b->r1(); else { TW b->en(); return; } fn_00b31fa8(H); b->en(); }\n'.replace('TW',TW)
    if k==0: f='void f(u32 h) { Sb* b = (Sb*)h; '+b.replace('H','h')+'// as ._Z1fj 00b2ea18\n'; t=t.replace('fn_00b31fa8(void*)','fn_00b31fa8(u32)').replace('fn_00b31fa8(this)','fn_00b31fa8((u32)this)')
    elif k==1: f='void f(Sb* h) { Sb* b = h; '+b.replace('H','h')+'// as ._Z1fP2Sb 00b2ea18\n'
    else: f='struct Sc : Sb { void g(); };\nvoid Sc::g() { Sb* b = this; '+b.replace('H','this')+'// as ._ZN2Sc1gEv 00b2ea18\n'
    V.append(t+f)
try2('00b2ea18',V)
