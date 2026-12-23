from dt100 import *
from dt96 import OO,INs,OUTs
L='#include "wkc2_lock.h"\n'
sub=lambda s:s.replace('K','0x23DF4554').replace('V','tls_00c924ac_0')
O=TL+OO(sub(INs[0]),sub(OUTs[0]))
E3='int a; s16 n; u16 k;'
LNK=['node.next = 0; node.prev = 0; g_list.lock(); node.prev = g_list.node.prev; if (node.prev) node.prev->node.next = this; g_list.node.prev = this; node.next = &g_list; g_list.unlock();',
 'LockNode* m = &node; m->prev = 0; m->next = 0; g_list.lock(); m->prev = g_list.node.prev; if (m->prev) m->prev->node.next = this; g_list.node.prev = this; m->next = &g_list; g_list.unlock();']
INI=' LockAttr t; t.protocol = 2; t.recursive = 32; t.shared = 0; if (fn_0105afe8(mutex, &t) == 0) { owner = -1; fn_01057a68(this); self = this; } }\n'
INI2=' LockAttr t = { 2, 32, 0 }; if (fn_0105afe8(mutex, &t) == 0) { owner = -1; fn_01057a68(this); self = this; } }\n'
def ctor(k,i): return 'Cs(int s) { node.spin = s; '+LNK[k]+(INI,INI2)[i]
GET='void* get4() { FL* q = &f[4]; void* p = q->head; if (p) { q->n--; q->head = *(void**)p; return p; } return fn_00c8e418(this, 4, 22); }'
GET2='void* get4() { FL* q = &f[4]; void* p = q->head; if (p) { q->n--; q->head = *(void**)p; } else p = fn_00c8e418(this, 4, 22); return p; }'
if __name__=='__main__':
  flags(HK)
  a='00c922e8'; it=[]
  RC='struct R { virtual void z(); virtual void del(); u16 size; s16 refs; };\n'
  for bi,b in enumerate(('if (r->size == 0) return; O* o = G; if (o->mode == 1 && V != K) { o->in(); if (--r->refs == 0) r->del(); o->out(); } else if (--r->refs == 0) r->del();','if (r->size == 0) return; O* o = G; if (o->mode == 1 && V != K) { o->in(); if (r->refs == 1) { r->refs = 0; r->del(); } else r->refs--; o->out(); } else { if (r->refs == 1) { r->refs = 0; r->del(); } else r->refs--; }','if (r->size == 0) return; O* o = G; if (o->mode == 1 && V != K) { o->in(); r->rem(); o->out(); } else r->rem();')):
    for x in ('','V'):
      it.append((f'{bi}{x}',L+O+RC.replace('u16 size','void rem() { --refs; if (refs == 0) del(); } u16 size')+'extern "C" void fn_'+a+'(R* r) { '+sub(b)+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  RC=RC.replace('u16 size','void add() { if (size) refs++; } void rem() { if (size) { if (--refs == 0) del(); } } u16 size')
  for a,op in (('00c920b8','add'),('00c91e38','rem')):
    it=[]
    for bi,b in enumerate(('for (int i = 0; i < n; i++) { (*p)->@(); p = (R**)((char*)p + st); }','for (int i = 0; i < n; i++) { R* r = *p; p = (R**)((char*)p + st); r->@(); }','for (int i = n - 1; i >= 0; i--) { (*p)->@(); p = (R**)((char*)p + st); }')):
      for c in ('O* o = G; if (o->mode && V != K) { o->in(); # o->out(); } else { # }','O* o = G; if (o->mode == 0 || V == K) { # } else { o->in(); # o->out(); }','O* o = G; if (o->mode && V != K) { o->in(); # o->out(); return; } #'):
        it.append((f'{bi}{c[:30]}',L+O+RC+'extern "C" void fn_'+a+'(R** p, int n, int st) { '+sub(c.replace('#',b.replace('@',op)))+' }\n'+A%(a,a)))
    r=sweep(a,it,3); show(a,r[0][2],30)
  FMG=FM.replace('void* p) { if (f[4]','void* p) { if (f[4]').replace('fn_00c8e590(void*, int, void*, int); }','fn_00c8e590(void*, int, void*, int); void* fn_00c8e418(void*, int, int); }')
  for a in ('00cba020','00e880b8'):
    it=[]
    for g in (GET,GET2):
     for k in (0,1):
      for i in (0,1):
        C2='extern HkLock g_list;\nstruct Cs : HkLock { static void* operator new(__typeof__(sizeof(0))) { return ((Mem*)tls_00bdd1b0_0.f_0)->get4(); } '+ctor(k,i)+' };\n'
        f=FMG.replace('void put4',g+' void put4')
        if a=='00cba020': b='extern Cs* G;\nextern "C" void fn_00cba020() { G = new Cs(1000); }\n'
        else: b='extern "C" void fn_00cb9cb8(void*);\nstruct T { int w[2]; int s[2]; Cs* l; };\nextern "C" void fn_00e880b8(T* t, int n) { if (t->l == 0) { t->l = new Cs(n); fn_00cb9cb8(t->s); } }\n'
        it.append((f'{g==GET}{k}{i}',L+TL+f+C2+b+A%(a,a)))
    r=sweep(a,it,3); show(a,r[0][2],40)
