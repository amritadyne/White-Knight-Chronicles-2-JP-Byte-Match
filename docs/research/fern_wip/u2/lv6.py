from lv2 import *
h='hkFinishLoadedObjectFlag f'
def mk(a):
    s=src(a); 
    if 'struct GD_L0' in s: i=s.index('struct GD_L0'); j=s.index('struct GD : GD_L0'); s=s[:i]+s[j:].replace('GD_L0','CB')
    k=s.index('struct CB : hkReferencedObject'); V=[]
    for f in ('struct Ro { virtual ~Ro() {} virtual void r1(); u16 a, b; Ro(%s) {} };','struct Rb { virtual ~Rb() {} virtual void r1(); }; struct Ro : Rb { u16 a, b; Ro(%s) {} };','struct Ro { virtual void r0(); virtual void r1(); u16 a, b; Ro(%s) {} };'):
        for n in (0,1,2,3):
            x=s[:k]+f%h+'\n'+s[k:].replace('struct CB : hkReferencedObject','struct CB : Ro').replace(': hkReferencedObject(f)',': Ro(f)')
            if n: x=x.replace('struct GD : CB',''.join('struct L%d : %s { L%d(%s) : %s(f) {} };'%(z,'CB' if z==0 else 'L%d'%(z-1),z,h,'CB' if z==0 else 'L%d'%(z-1)) for z in range(n))+'struct GD : L%d'%(n-1)).replace(') : CB(f), m_12',') : L%d(f), m_12'%(n-1))
            V.append(x)
    return V
for a in ('00e61da4','00e62020'): go(a,mk(a))
