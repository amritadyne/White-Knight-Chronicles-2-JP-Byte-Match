from dt100 import *
import itertools
import dt103
from dt103 import L,GET,sub,O
ATT=['t.recursive = 32; t.shared = 0; t.protocol = 2;','t.recursive = 32; t.protocol = 2; t.shared = 0;','t.shared = 0; t.recursive = 32; t.protocol = 2;','t.shared = 0; t.protocol = 2; t.recursive = 32;']
AF=[('plain','LockAttr t; %s if (fn_0105afe8(mutex, &t) == 0)'),('ctor','LA t; if (fn_0105afe8(mutex, &t) == 0)'),('fn','LockAttr t; at(t); if (fn_0105afe8(mutex, &t) == 0)')]
ND='g_list.lock(); prev = g_list.node.prev; if (prev) prev->node.next = o; g_list.node.prev = o; next = &g_list; g_list.unlock();'
NC=[('nc0','struct Nd : LockNode { Nd(int s, LockBase* o) { spin = s; prev = 0; next = 0; '+ND+' } };\n'),
    ('nc1','struct Nd : LockNode { Nd(int s, LockBase* o) { spin = s; next = 0; prev = 0; '+ND+' } };\n'),
    ('nc2','struct Nd : LockNode { Nd(int s) { spin = s; next = 0; prev = 0; } void ln(LockBase* o) { '+ND+' } };\n'),
    ('nc3','struct Nd : LockNode { Nd(int s) { spin = s; prev = 0; next = 0; } void ln(LockBase* o) { '+ND+' } };\n')]
if __name__=='__main__':
  flags(HK)
  FMG=FM.replace('fn_00c8e590(void*, int, void*, int); }','fn_00c8e590(void*, int, void*, int); void* fn_00c8e418(void*, int, int); }').replace('void put4',GET+' void put4')
  for a in ('00cba020','00e880b8'):
    it=[]
    for (nn,nc),(an,af),(ai,at) in itertools.product(NC,AF,enumerate(ATT)):
        pre='struct LA : LockAttr { LA() { '+at.replace('t.','')+' } };\nstatic inline void at(LockAttr& t) { '+at+' }\n'
        c=af.replace('%s',at)
        C2='extern HkLock g_list;\n'+nc+pre+'struct Cs { int kind; int depth; u64 owner; char mutex[24]; LockBase* self; Nd node; static void* operator new(__typeof__(sizeof(0))) { return ((Mem*)tls_00bdd1b0_0.f_0)->get4(); } Cs(int s) : node(s'+(', (LockBase*)this) {' if nn in('nc0','nc1') else ') { node.ln((LockBase*)this);')+' '+c+' { owner = -1; fn_01057a68(this); self = (LockBase*)this; } } };\n'
        if a=='00cba020': b='extern Cs* G;\nextern "C" void fn_00cba020() { G = new Cs(1000); }\n'
        else: b='extern "C" void fn_00cb9cb8(void*);\nstruct T { int w[2]; int s[2]; Cs* l; };\nextern "C" void fn_00e880b8(T* t, int n) { if (t->l == 0) { t->l = new Cs(n); fn_00cb9cb8(t->s); } }\n'
        it.append((f'{nn}{an}{ai}',L+TL+FMG+C2+b+A%(a,a)))
    r=sweep(a,it,3); show(a,r[0][2],40)
