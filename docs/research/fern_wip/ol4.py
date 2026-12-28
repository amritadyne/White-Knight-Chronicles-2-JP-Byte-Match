from ol import *
A='extern "C" void @(B* b) { b->B::~B(); _ZdlPv(b); }'
Y=['struct A : L { virtual void a0(); virtual ~A() { clear(); } }; struct M : A { virtual void m0(); virtual ~M() { } }; struct B : M { virtual void b0(); virtual ~B() { } }; '+'extern "C" void _ZdlPv(void*); '+A]
W=['*(void***)this = %s;','OListBase* q = this; *(void***)q = %s;','*(void**)this = %s;']
for a,b,c in itertools.product(W,W,W):
    for hd in ('struct A : L { ~A() { %s clear(); } }; ','struct N : L { ~N() { clear(); } }; struct A : N { ~A() { %s } }; '):
        Y.append(v+hd%(a%'vt_c')+'struct M : A { ~M() { %s } }; struct B : M { ~B() { %s } }; '%(b%'vt_b',c%'vt_a')+A)
        Y.append(v+hd%(a%'vt_c')+'struct M : A { ~M() { %s } }; struct M2 : M { }; struct B : M2 { ~B() { %s } }; '%(b%'vt_b',c%'vt_a')+A)
go('00bd103c',Y)
go('00bd02c8',[v+'extern "C" void @(L* l) { *(void***)l = vt_a; l->clear(); _ZdlPv(l); }'])
BT=['if (x == 0 || c == 0 || has(x) || !has(c)) return false;','if (c == 0 || x == 0 || has(x) || !has(c)) return false;','if (!canadd(x) || !has(c)) return false;','if (!has(c)) return false;','if (c->owner != this) return false;','if (c == 0 || c->owner != this) return false;','if (c == 0 || !has(c)) return false;','if (x == 0 || c == 0 || !has(c)) return false;','if (!canadd(x) || c == 0 || !has(c)) return false;']
OB=['x->prev = c->prev; x->next = c; x->owner = this;','x->owner = this; x->prev = c->prev; x->next = c;','x->next = c; x->prev = c->prev; x->owner = this;','x->owner = this; x->next = c; x->prev = c->prev;']
OA=['x->prev = c; x->next = c->next; x->owner = this;','x->owner = this; x->prev = c; x->next = c->next;','x->next = c->next; x->prev = c; x->owner = this;','x->owner = this; x->next = c->next; x->prev = c;']
F=['if (!l->canadd(x)) return 0; if (p == 0) return l->@A(x); if (!l->has(p)) return 0; return l->@B(p, x);','if (!l->canadd(x)) return 0; if (p == 0) return l->@A(x); return l->@B(p, x);','if (p == 0) return l->@A(x); return l->@B(p, x);','if (!l->canadd(x)) return 0; if (p == 0) return l->@A(x); if (p->owner != l) return 0; return l->@B(p, x);','if (!l->canadd(x)) return 0; if (p == 0) return l->@A(x); if (!l->@B(p, x)) return 0; return 1;','if (!l->canadd(x)) return 0; if (p == 0) return l->@A(x); if (l->@B(p, x)) return 1; return 0;','if (!l->canadd(x)) return 0; if (p != 0) return l->@B(p, x); return l->@A(x);']
def sub(n1,n2):
    r=[]
    for bt,f in itertools.product(BT,F):
      for o in (OB if n2=='before' else OA):
        h2=h; i=h2.index('bool %s('%n2); j=h2.index('return true;',i); m=h2[i:j]
        b=m.replace(BT[0],bt).replace((OB if n2=='before' else OA)[0],o)
        k=h2.index('    int add(T*'); h2=h2[:k]+'    '+b.replace(n2+'(',n2+'2(',1)+'return true;\n    }\n'+h2[k:]
        r.append((h2,'extern "C" int @(L* l, I* p, I* x) { '+f.replace('@A',n1).replace('@B',n2+'2')+' }'))
    return r
for a,n1,n2 in (('00bd1a2c','add','before'),('00bd041c','addfirst','after')):
    R=go(a,sub(n1,n2)); open(S+'/ol4_%s.cpp'%a,'w').write(R[2][0]+R[2][1]) if isinstance(R[2],tuple) else open(S+'/ol4_%s.txt'%a,'w').write(R[2])
