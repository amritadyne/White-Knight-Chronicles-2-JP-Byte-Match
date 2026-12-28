import sys; ZR9=sys.argv[1:]; sys.argv=['x','1']
import itertools; from swd import *; import fr
R='#include "wkc2.h"\n'+fr.REF.replace('typedef Ref<1> resource_ref;','').replace('extern "C" {','extern "C" { ',1)
TY='struct Val { int k; Ref<1> r; %s };\nstruct Node { Node* l; Node* p; Node* r; Val v; char c, nil; };\n'
CL='''struct Tree { @H@
 void erase(Node* p); };
inline void Tree::erase(Node* p) { @B@ }
void stub_any2(Tree* t, Node* n) { t->erase(n); }
'''
H={'-':'','d':'static char& isnil(Node* n) { return n->nil; } static Node*& left(Node* n) { return n->l; } static Node*& right(Node* n) { return n->r; } static Val& val(Node* n) { return n->v; } '}
AL={'c':('','fn_000f3500((void*)3, X, 24);'),'m':('void dealloc(Node* n) { fn_000f3500((void*)3, n, sizeof(Node)); } ','dealloc(X);'),'a':('struct A { static void dealloc(Node* n, u32 c) { fn_000f3500((void*)3, n, c * sizeof(Node)); } }; ','A::dealloc(X, 1);')}
DE={'c':('','VAL(X).~Val();'),'m':('static void destroy(Val* v) { v->~Val(); } ','destroy(&VAL(X));'),'r':('','VAL(X).r.~Ref<1>();'),'t':('template <class U> static void destroy(U* v) { v->~U(); } ','destroy(&VAL(X));')}
B={'din':'for (Node* n = p; !NIL(n); p = n) { erase(RIGHT(n)); n = LEFT(n); D(p) A(p) }','w':'while (!NIL(p)) { erase(RIGHT(p)); Node* n = p; p = LEFT(p); D(n) A(n) }','w2':'while (!NIL(p)) { erase(RIGHT(p)); Node* n = LEFT(p); D(p) A(p) p = n; }','din2':'Node* n = p; while (!NIL(n)) { erase(RIGHT(n)); n = LEFT(n); D(p) A(p) p = n; }'}
def mk(h,al,de,b,vd,nx=''):
    a0,a1=AL[al]; d0,d1=DE[de]; t=B[b]
    t=re.sub(r'D\((\w)\)',lambda m:d1.replace('X',m[1]),t); t=re.sub(r'A\((\w)\)',lambda m:a1.replace('X',m[1]),t)
    for n,f,i in (('NIL','isnil','nil'),('LEFT','left','l'),('RIGHT','right','r'),('VAL','val','v')): t=re.sub(r'%s\((\w)\)'%n,(r'%s(\1)'%f) if h=='d' else r'\1->%s'%i,t)
    return R+TY%vd+CL.replace('@H@',H[h]+a0+d0).replace('@B@',t)
if __name__=='__main__':
    J=[(k,fl) for k in itertools.product(H,AL,DE,B,('','~Val() {}')) for fl in ('-O2','-O3')]
    for a in ZR9:
        T=bat.target(a)
        def g(i):
            r=compf('5eraseEP4Node',i,mk(*J[i][0]),[J[i][1]]); return (9999 if isinstance(r,str) else bat.sc(T,r[1])),len(r[1]) if not isinstance(r,str) else ERR[-1][-300:],J[i]
        with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(g,range(len(J))),key=lambda z:z[0])
        print(a,len(T),Z[:4])
