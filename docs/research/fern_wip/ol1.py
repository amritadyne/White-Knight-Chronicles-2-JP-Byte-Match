from ol import *
sys.stdout.reconfigure(line_buffering=True)
go('00bd0c80',['extern "C" int @(L* l, I* x) { return l->add(x); }'])
V=['*(void***)l = %s;','*(void**)l = %s;']
for a in ('00bd0198','00bd0044'):
    go(a,[v+'extern "C" void @(%s) { %s l->clear(); %s }'%(p,x%'vt_a','_ZdlPv(l);' if a=='00bd0044' else '') for x in V for p in ('L* l','L* const l')])
X=[v+'static inline void d1(L* l) { %s l->clear(); } static inline void d2(L* l) { %s d1(l); } extern "C" void @(L* l) { %s d2(l); }'%(z%'vt_c',y%'vt_b',x%'vt_a') for x in V for y in V for z in V]
# real destructor chain: derived / list / base
Y=[]
for k in range(3):
    Y.append(v+'''struct A : L { %s ~A() { %s clear(); %s } }; struct B : A { %s ~B() { %s } }; extern "C" void @(B* b) { b->~B(); }'''%(('','*(void***)this = vt_b;','*(void***)this = vt_c;','','*(void***)this = vt_a;') if k==0 else ('','*(void***)this = vt_c;','','','*(void***)this = vt_a; *(void***)this = vt_b;') if k==1 else ('','*(void***)this = vt_c;','','','*(void***)this = vt_b;')))
for a in('00bd0dac','00bd0ef0'): go(a,X+Y)
