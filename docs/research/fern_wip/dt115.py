from dt75 import *
def LL(n0,n1): return '#include "wkc2_lock.h"\nstruct S3 { u32 a, b, c; };\nextern "C" { S3 fn_0002b48c(int)'+n0+'; void* fn_0002ba04(u32, S3)'+n1+'; void fn_00bdb2cc(void*, S3, u32)'+n1+'; void* fn_00bc33b0(u32)'+n1+'; void fn_00bc33c0(void*)'+n1+'; }\n'
HP='''struct T {
    char q[2588]; int sys; Lock l;
    void* al(u32 n) { AL }
    void fr(void* p) { FR }
};
'''
ALs=['u32 r = sys ? (u32)fn_00bc33b0(n + 16) : (u32)fn_0002ba04(n + 16, fn_0002b48c(10)); u32 p = (r + 16) & ~15; ((u32*)p)[-1] = p - r; return (void*)p;',
 'char* r; if (!sys) r = (char*)fn_0002ba04(n + 16, fn_0002b48c(10)); else r = (char*)fn_00bc33b0(n + 16); char* p = (char*)(((u32)r + 16) & ~15); ((u32*)p)[-1] = p - r; return p;',
 'u32 s = n + 16; char* r; if (!sys) r = (char*)fn_0002ba04(s, fn_0002b48c(10)); else r = (char*)fn_00bc33b0(s); char* p = (char*)(((u32)r + 16) & ~15); ((u32*)p)[-1] = p - r; return p;']
FRs=['char* r = (char*)p - ((u32*)p)[-1]; if (!sys) fn_00bdb2cc(r, fn_0002b48c(10), ((u32)p - ((u32*)p)[-1])); else fn_00bc33c0(r);',
 'if (!sys) { char* r = (char*)p - ((u32*)p)[-1]; fn_00bdb2cc(r, fn_0002b48c(10), ((u32)p - ((u32*)p)[-1])); } else fn_00bc33c0((char*)p - ((u32*)p)[-1]);',
 'if (!sys) { u32* h = (u32*)((char*)p - 4); char* r = (char*)p - *h; fn_00bdb2cc(r, fn_0002b48c(10), (u32)((char*)p - *h)); } else fn_00bc33c0((char*)p - ((u32*)p)[-1]);']
NT=[('',''),('',' throw()'),(' throw()','')]
B={'00bdbf5c':['extern "C" void* X(T* t, u32 n) { Guard<Lock> g(&t->l); return (void*)((u32)t->al(n) & ~15); }\n','extern "C" u32 X(T* t, u32 n) { u32 r; { Guard<Lock> g(&t->l); r = (u32)t->al(n); } return r & ~15; }\n'],
 '00bdb840':['extern "C" void X(T* t, void* p) { if (!p) return; Guard<Lock> g(&t->l); t->fr(p); }\n'],
 '00bdb614':['extern "C" void X(T* t, void** o, int c, u32 n) { Guard<Lock> g(&t->l); for (int i = 0; i < c; i++) o[i] = t->al(n); }\n','extern "C" void X(T* t, void** o, int c, u32 n) { Guard<Lock> g(&t->l); for (int i = 0; i < c; i++) *o++ = t->al(n); }\n'],
 '00bdbd38':['extern "C" void X(T* t, void** o, int c) { Guard<Lock> g(&t->l); for (int i = 0; i < c; i++) if (o[i]) t->fr(o[i]); }\n','extern "C" void X(T* t, void** o, int c) { Guard<Lock> g(&t->l); for (int i = 0; i < c; i++) { void* p = o[i]; if (p) t->fr(p); } }\n']}
if __name__=='__main__':
  for a,bs in B.items():
   it=[]
   al=a in('00bdbf5c','00bdb614')
   for ni,n in enumerate(NT):
    for xi,x in enumerate(ALs if al else FRs):
     for bi,b in enumerate(bs):
      it.append((f'{ni}{xi}{bi}',LL(*n)+HP.replace('AL',x if al else ALs[0]).replace('FR',FRs[0] if al else x)+b.replace('X','fn_'+a)+A%(a,a)))
   r=sweep(a,it,4); show(a,r[0][2],50)
