from h3 import *
import random,time,sys
print('-----')
rnd=random.Random(5)
B_=['struct B { virtual void k(); virtual ~B() { } char z[32]; };\n','struct B { virtual void k(); virtual ~B() { union { u32 u; B* p; } x; x.p = this; ((B*)x.u)->q(); } void q() { } char z[32]; };\n',
'struct B { virtual void k(); virtual ~B(); char z[32]; };\ninline B::~B() { }\n','struct B0 { virtual void k(); char z[32]; ~B0() { } };\nstruct B : B0 { virtual ~B() { } };\n','struct B0 { virtual void k(); char z[32]; };\nstruct B : B0 { virtual ~B() { } };\n',
'struct B { void** vt; char z[32]; ~B() { union { u32 u; B* p; } x; x.p = this; B* t = (B*)x.u; t->vt = g_01359548; } };\n','struct B { void** vt; char z[32]; ~B() { union { u32 u; B* p; } x; x.p = this; *(void***)x.u = g_01359548; } };\n']
def lay(name,base,e): # e empty layers
    s=''; b=base
    for i in range(e): s+='struct %s_%d : %s { };\n'%(name,i,b); b='%s_%d'%(name,i)
    return s,b
def gen(g,d):
    s='struct E0 { ~E0() { } };\n'+B_[g['b']]; ex=B_[g['b']].startswith('struct B { void')
    V=lambda n,v:('~%s() { *(void***)this = g_%s; }' if ex else 'virtual ~%s() { }').replace('%s',n,1)%((v,) if ex else ())
    l,bm=lay('LM','B',g['lm']); s+=l+'struct M1 : %s%s { %s };\n'%(bm,', E0' if g['em'] else '',V('M1','0135b048'))
    l,b0=lay('L0','B',g['l0']); s+=l+'struct X1 : B { char y[3848]; %s m0; %s };\n'%(b0,V('X1','0135a9f0'))
    l,b1=lay('L1','X1',g['l1']); s+=l+'struct X2 : %s { %s m1; %s };\n'%(b1,'M1',V('X2','0135a4f0'))
    l,b2=lay('L2','X2',g['l2']); s+=l
    if g['l2']: s+='typedef %s T;\n'%b2
    else: s+='typedef X2 T;\n'
    s=s.replace('struct X1 : B {','struct X1 : %s {'%['B','LB'][g['lb']]).replace('struct X1 :',('struct LB : B { };\n' if g['lb'] else '')+'struct X1 :')
    return s+'extern "C" void @(T* o) { o->T::~T(); %s }\n'%('operator delete(o);' if d else '')
AX=dict(b=range(7),lm=range(3),l0=range(3),l1=range(3),l2=range(2),em=range(2),lb=range(2))
K=list(AX); fs=[gen(dict(zip(K,v)),0) for v in itertools.product(*AX.values())]

for fl in (['-O2','-fno-strict-aliasing'],['-O3'],['-O2','-fno-exceptions'],['-O2','-fno-exceptions','-fno-strict-aliasing']):
    print(fl); r=G('00c21cc8',fs,fl=fl)
    if r[0]==0: print(r[3][-700:]); break
