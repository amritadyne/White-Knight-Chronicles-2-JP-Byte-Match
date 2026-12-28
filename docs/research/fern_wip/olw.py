from ol import *
def save(a,z,cm):
    r=compf('fn_'+a,1,z,['-O2']); sc=bat.sc(bat.target(a),r[1]) if r!='x' else 9999
    if sc==0: open(S+'/q2/sg_%s.cpp'%a,'w').write('// '+cm+'\n'+z)
    print(a,sc,end=' ')
TD='typedef OList<OItem> L; typedef OItem I;\n'
HI='#include "wkc2_olist.h"\n'
def saveh(a,b,cm):   # uses the header
    z=TD+b.replace('@','fn_'+a); r=compf('fn_'+a,1,h+z,['-O2']); sc=bat.sc(bat.target(a),r[1]) if r!='x' else 9999
    if sc==0: open(S+'/q2/sg_%s.cpp'%a,'w').write('// '+cm+'\n'+HI+z)
    print(a,sc,end=' ')
if __name__=='__main__':
    for a in '00bd0c80 00bd11a4 00bd1c10 00bd1d3c 00bd204c 00bd2a88 00bd2d88 00bda5a4'.split(): saveh(a,'extern "C" int @(L* l, I* x) { return l->add(x); }\n','Adds an item at the end of a counted list whose items know their owner.')
    saveh('00bd0198','extern void* vt_00bd0198[];\nextern "C" void @(L* l) { *(void***)l = vt_00bd0198; l->clear(); }\n','Destructor of the counted list: takes every item out.')
    v3='struct A : L { virtual void a0(); virtual ~A() { clear(); } };\nstruct M : A { virtual void m0(); virtual ~M() { } };\nstruct B : M { virtual void b0(); virtual ~B() { } };\n'
    s=open(S+'/ol7_00bd1a2c.cpp').read()
    for a in ('00bd1a2c','00bd1e68','00bd3084'): save(a,s.replace('fn_00bd1a2c','fn_'+a),'Puts an item before another one in the counted list, or at the end.')
    s=open(S+'/ol9.cpp').read()
    for a in '00bd041c 00bd05ec 00bd26e8 00bd28b8 00bd2eb4 00bda6d0'.split(): save(a,s.replace('fn_00bd041c','fn_'+a),'Puts an item after another one in the counted list, or at the front.')
    os.path.exists(S+'/q2/sg_00bd0198.cpp') and os.remove(S+'/q2/sg_00bd0198.cpp')
    def vt(a,b,vs,cm):
        for k,x in zip(('vt_a','vt_b','vt_c'),vs): b=b.replace(k,'g_'+x)
        saveh(a,''.join('extern void* g_%s[];\n'%x for x in vs)+b,cm)
    C='Destructor of the counted list: takes every item out.'
    vt('00bd0198','extern "C" void @(L* l) { *(void***)l = vt_a; l->clear(); }\n',['0137bc28'],C)
    for a,x in (('00bd0044','0137bc18'),('00bd02c8','0137bc28')): vt(a,'extern "C" void _ZdlPv(void*);\nextern "C" void @(L* l) { *(void***)l = vt_a; l->clear(); _ZdlPv(l); }\n',[x],C[:-1]+' and frees it.')
    H3='struct A : L { ~A() { *(void***)this = vt_c; clear(); } };\nstruct M : A { ~M() { *(void***)this = vt_b; } };\nstruct B : M { ~B() { *(void***)this = vt_a; } };\n'
    N3='struct N : L { ~N() { clear(); } };\nstruct A : N { ~A() { *(void***)this = vt_c; } };\nstruct M : A { ~M() { *(void***)this = vt_b; } };\n'
    T={'00bd0dac':['0137bce8','0137bbc8','0137bc18']}
    T.update(eval(os.environ.get('VT','{}')))
    for a in T:
        for q in (H3,N3+'struct B : M { ~B() { *(void***)this = vt_a; } };\n',N3+'struct K : M { };\nstruct B : K { ~B() { *(void***)this = vt_a; } };\n'):
            vt(a,('extern "C" void _ZdlPv(void*);\n' if a=='00bd103c' else '')+q+'extern "C" void @(B* b) { b->B::~B(); %s}\n'%('_ZdlPv(b); ' if a=='00bd103c' else ''),T[a],C)
