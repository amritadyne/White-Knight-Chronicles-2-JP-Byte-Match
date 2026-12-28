from ol import *
P0='''extern "C" void fn_000845a8(void*);
struct Mb { char b[56]; ~Mb() __asm__("fn_000886a8"); };
template <int N> struct It : OLink<It<N> > { u32 key; };
extern void* g_0137bbe8[]; extern void* g_0137bc08[]; extern void* g_0137bbe0[]; extern void* g_0137bc28[]; extern void* g_0137bbd8[]; extern void* g_0137bc18[];
'''
VT=[('0137bbd8','0137bc18'),('0137bbe0','0137bc28'),('0137bbe8','0137bc08')]
F=['struct A%d : OList<It<%d> > { ~A%d() { *(void***)this = g_%s; clear(); } };\nstruct B%d : A%d { ~B%d() { *(void***)this = g_%s; } };\n',
'struct A%d : OList<It<%d> > { ~A%d() { *(void***)this = g_%s; this->clear(); } };\nstruct B%d : A%d { ~B%d() { *(void***)this = g_%s; } };\n',
'struct N%d : OList<It<%d> > { ~N%d() { clear(); } };\nstruct A%d : N%d { ~A%d() { *(void***)this = g_%s; } };\nstruct B%d : A%d { ~B%d() { *(void***)this = g_%s; } };\n']
def cls(f):
    r=''
    for k,(b,a) in enumerate(VT): r+=F[f]%((k,k,k,a,k,k,k,b) if f<2 else (k,k,k,k,k,k,a,k,k,k,b))
    return r
Y=[]
if __name__=='__main__':
  RV='struct A%d : OList<It<%d> > { virtual void a0(); virtual ~A%d() { clear(); } };\nstruct B%d : A%d { virtual void b0(); virtual ~B%d() { } };\n'
  for c in (cls(1),cls(2),''.join(RV%((k,)*6) for k in range(3))):
   for ord_ in ((0,1,2),):
    for b in ('fn_000845a8(this);','fn_000845a8(&a);'):
     Y.append(P0+c+'struct X { B0 a; Mb m; B1 c; B2 d; ~X() { %s } };\nextern "C" void @(X* x) { x->~X(); }\n'%b)
     Y.append(P0+c+'struct X : B0 { Mb m; B1 c; B2 d; ~X() { %s } };\nextern "C" void @(X* x) { x->X::~X(); }\n'%b.replace('&a','(B0*)this'))
  R=go('00bd12d0',Y,D=1); open(S+'/bd1.cpp','w').write(h+'typedef OList<OItem> L; typedef OItem I;\n'+R[2].replace('@','fn_00bd12d0'))
