from tr import *
import os,itertools
S=os.environ['S']; b=open(S+'/g_beb.cpp').read().replace('fn_00beb4f0(Obj','@(Obj')
for fl in (['-O3'],['-O2','-fno-strict-aliasing'],['-O3','-fno-strict-aliasing']): go('00beb4f0',[b],fl=fl)
L0='if (p) { E* e = p; for (u32 i = n; i != 0; --i) { e->~E(); ++e; } }'; assert L0 in b
fs=[]
W_=['this->clear();','VM* m = this; m->clear();','((VM&)*this).clear();','clr();','reset();']
X=['void clr() { clear(); }','void clr() { if (p) { kill(); } z(); } void kill() { E* e = p; for (u32 i = n; i != 0; --i) { e->~E(); ++e; } } void z() { n = 0; a = 0; b = 0; p = 0; }','E* begin() { return p; } E* end() { return p + n; } void clr() { kill(begin(), n); z(); } static void kill(E* e, u32 i) { if (e) for (; i != 0; --i) { e->~E(); ++e; } } void z() { n = 0; a = 0; b = 0; p = 0; }','void clr() { if (p) { del(p, n); } z(); } void del(E* e, u32 i) { while (i != 0) { e->~E(); ++e; --i; } } void z() { n = 0; a = 0; b = 0; p = 0; }','void clr() { if (p) { u32 c = size(); for (u32 i = 0; i < c; ++i) p[i].~E(); } z(); } u32 size() const { return n; } void z() { n = 0; a = 0; b = 0; p = 0; }','void clr() { E* q = p; if (q) { u32 c = size(); E* e = q; while (c--) { e->~E(); e++; } } z(); } u32 size() const { return n; } void z() { n = 0; a = 0; b = 0; p = 0; }','void clr() { if (p) { for (E* e = p, *z = p + n; e != z; ++e) e->~E(); } z(); } void z() { n = 0; a = 0; b = 0; p = 0; }','void clr() { if (p) { u32 i = n; E* e = p; if (i != 0) { for (;;) { e->~E(); if (--i == 0) break; ++e; } } } z(); } void z() { n = 0; a = 0; b = 0; p = 0; }']
W_=['clr();','VM* m = this; m->clr();']
for w,x,ob,tail in itertools.product(W_,X,(0,1,2),('','int c;')):
    s=b.replace('~V() { clear(); }','~V() { %s }'%w).replace('struct VM : VB {','struct VM : VB { '+x)
    if ob==1: s=s.replace('struct Obj : Bs { V v;','struct V2 : V { };\nstruct Obj : Bs { V2 v;')
    if ob==2: s=s.replace('struct Obj : Bs { V v; virtual ~Obj() { } };','struct Obj : Bs { V v; virtual ~Obj() { } };\nstruct O2 : Obj { virtual ~O2() { } };').replace('o->Obj::','((O2*)o)->O2::')
    fs.append(s.replace('u32 a, b; ~VB','u32 a, b; '+''+'~VB'))
R=go('00beb4f0',fs,D=30); open(S+'/g_beb2.cpp','w').write(R[3])
