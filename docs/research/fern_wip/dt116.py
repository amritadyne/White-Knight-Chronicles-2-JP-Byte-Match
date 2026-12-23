from dt75 import *
from dt115 import LL
HD=open('include/wkc2_lock.h').read()
E0=HD[HD.index("        if (owner != id) {"):HD.index("    void leave()")]
ENT=[E0,"        if (owner == id) { depth++; return; }\n        fn_0105af08(mutex, 0); while (fn_01057a88(this)) lock_sleep(1); owner = id; depth = 1;\n    }\n",
"        if (owner == id) depth++; else { fn_0105af08(mutex, 0); while (fn_01057a88(this)) lock_sleep(1); owner = id; depth = 1; }\n    }\n"]
HP='enum Hk { OWN, SYSTEM };\nstruct T {\n    char q[2588]; Hk sys; Lock l;\n    @\n};\n'
def hd(e): return HD.replace(E0,ENT[e])
AL=['void* al(u32 n) { u32 s = n + 16; char* r; if (!sys) r = (char*)fn_0002ba04(s, fn_0002b48c(10)); else r = (char*)fn_00bc33b0(s); char* p = (char*)(((u32)r + 16) & ~15); ((u32*)p)[-1] = p - r; return p; }',
 'void* rw(u32 s) { if (!sys) return fn_0002ba04(s, fn_0002b48c(10)); return fn_00bc33b0(s); } void* al(u32 n) { char* r = (char*)rw(n + 16); char* p = (char*)(((u32)r + 16) & ~15); ((u32*)p)[-1] = p - r; return p; }',
 'void* al(u32 n) { char* r; if (!sys) r = (char*)fn_0002ba04(n + 16, fn_0002b48c(10)); else r = (char*)fn_00bc33b0(n + 16); u32 p = ((u32)r + 16) & ~15; ((u32*)p)[-1] = p - (u32)r; return (void*)p; }',
 'u32 al(u32 n) { u32 s = n + 16; u32 r; if (!sys) r = (u32)fn_0002ba04(s, fn_0002b48c(10)); else r = (u32)fn_00bc33b0(s); r += 16; u32 p = r & ~15; ((u32*)p)[-1] = p - (r - 16); return p; }',
 'void* al(u32 n) { void* r; if (!sys) r = fn_0002ba04(n + 16, fn_0002b48c(10)); else r = fn_00bc33b0(n + 16); void* p = (void*)(((u32)r + 16) & ~15); ((int*)p)[-1] = (u32)p - (u32)r; return p; }',
 'u32 al(u32 n) { u32 r; if (!sys) r = (u32)fn_0002ba04(n + 16, fn_0002b48c(10)); else r = (u32)fn_00bc33b0(n + 16); u32 p = (r + 16) & ~15; ((u32*)p)[-1] = p - r; return p; }']
FR=['void fr(char* p) { if (!sys) { char* r = p - ((u32*)p)[-1]; fn_00bdb2cc(r, fn_0002b48c(10), (u32)(p - ((u32*)p)[-1])); } else fn_00bc33c0(p - ((u32*)p)[-1]); }',
 'char* rawp(char* p) { return p - ((u32*)p)[-1]; } void fr(char* p) { if (!sys) { char* r = rawp(p); fn_00bdb2cc(r, fn_0002b48c(10), (u32)rawp(p)); } else fn_00bc33c0(rawp(p)); }',
 'void fr(char* p) { if (!sys) { u32 r = (u32)p - ((u32*)p)[-1]; fn_00bdb2cc((void*)r, fn_0002b48c(10), (u32)p - ((u32*)p)[-1]); } else fn_00bc33c0((void*)((u32)p - ((u32*)p)[-1])); }',
 'void fr(char* p) { if (sys) { fn_00bc33c0(p - ((u32*)p)[-1]); return; } char* r = p - ((u32*)p)[-1]; fn_00bdb2cc(r, fn_0002b48c(10), (u32)(p - ((u32*)p)[-1])); }',
 'void fr(char* p) { if (!sys) { S3 s = fn_0002b48c(10); fn_00bdb2cc(p - ((u32*)p)[-1], s, (u32)(p - ((u32*)p)[-1])); } else fn_00bc33c0(p - ((u32*)p)[-1]); }']
B={'00bdbf5c':['extern "C" void* X(T* t, u32 n) { Guard<Lock> g(&t->l); return (void*)((u32)t->al(n) & ~15); }\n','extern "C" void* X(T* t, u32 n) { void* r; { Guard<Lock> g(&t->l); r = (void*)t->al(n); } return (void*)((u32)r & ~15); }\n'],
 '00bdb840':['extern "C" void X(T* t, char* p) { if (!p) return; Guard<Lock> g(&t->l); t->fr(p); }\n','extern "C" void X(T* t, char* p) { if (p) { Guard<Lock> g(&t->l); t->fr(p); } }\n'],
 '00bdb614':['extern "C" void X(T* t, void** o, int c, u32 n) { Guard<Lock> g(&t->l); for (int i = 0; i < c; i++) o[i] = (void*)t->al(n); }\n','extern "C" void X(T* t, u32* o, int c, u32 n) { Guard<Lock> g(&t->l); for (int i = 0; i < c; i++) { u32 v = (u32)t->al(n); o[i] = v; } }\n'],
 '00bdbd38':['extern "C" void X(T* t, char** o, int c) { Guard<Lock> g(&t->l); for (int i = 0; i < c; i++) if (o[i]) t->fr(o[i]); }\n','extern "C" void X(T* t, char** o, int c) { Guard<Lock> g(&t->l); for (int i = 0; i < c; i++) { char* p = o[i]; if (p) t->fr(p); } }\n']}
if __name__=='__main__':
  import sys
  for a,bs in B.items():
   it=[]
   al=a in('00bdbf5c','00bdb614')
   for ni,n in enumerate((('',''),('',' throw()'))):
    for e in range(3):
     for xi,x in enumerate(AL if al else FR):
      for bi,b in enumerate(bs):
       it.append((f'{ni}{e}{xi}{bi}',LL(*n).replace('#include "wkc2_lock.h"\n',hd(e))+HP.replace('@',x)+b.replace('X','fn_'+a)+A%(a,a)))
   r=sweep(a,it,4); show(a,r[0][2],34)
