from lv6 import *
def conv(x,k):
    D='GD::GD(hkFinishLoadedObjectFlag f)'
    x=x.replace('GD(hkFinishLoadedObjectFlag f); virtual','GD(hkFinishLoadedObjectFlag f) __attribute__((always_inline)); virtual')
    x=x.replace(D,'inline '+D)
    t=['void f(void* p, int n) { hkFinishLoadedObjectFlag g; g.m_finishing = n; ::new (p) GD(g); }','void f(GD* p, hkFinishLoadedObjectFlag g) { ::new ((void*)p) GD(g); }'][k]
    s=['_Z1fPvi','_Z1fP2GD24hkFinishLoadedObjectFlag'][k]
    x=re.sub(r'\n// as \S+ ','\n%s\n// as .%s '%(t,s),x)
    if 'operator new(' not in x: x=x.replace('struct CB;','inline void* operator new(unsigned, void* p) throw() { return p; }\nstruct CB;',1)
    return x
V=[conv(v,k) for v in mk('00e61da4') for k in (0,1)]
go('00e61da4',V)
