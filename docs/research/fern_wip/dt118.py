from dt117 import *
if __name__=='__main__':
   a='00bdb614'; it=[]
   ST=['((u32*)p)[-1] = (u32)p - (u32)r;','u32 d = (u32)p - (u32)r; u32* h = (u32*)p - 1; *h = d;','*(u32*)((u32)p - 4) = (u32)p - (u32)r;']
   PT=['u32 r = (u32)rw(n + 16); u32 p = (r + 16) & ~15; @ return p;','void* r = rw(n + 16); void* p = (void*)(((u32)r + 16) & ~15); @ return (u32)p;','char* r = (char*)rw(n + 16); char* p = (char*)(((u32)r + 15 + 1) & ~15); @ return (u32)p;','u32 r = (u32)rw(n + 16); u64 p = (r + 16) & ~15; @ return p;']
   LO=['o[i] = V;','*o++ = V;','u32 v = V; o[i] = v;','u32 v = V; *o = v; o++;','S(&o[i], V);']
   for vi,v in enumerate(('t->al(n)','t->al(n) & ~15','(u32)(void*)t->al(n)')):
    for si,s in enumerate(ST):
     for pi,p in enumerate(PT):
      for li,l in enumerate(LO):
        it.append((f'{vi}{si}{pi}{li}',LL('',' throw()')+HP.replace('@','void* rw(u32 s) { if (!sys) return fn_0002ba04(s, fn_0002b48c(10)); return fn_00bc33b0(s); } u32 al(u32 n) { '+p.replace('@',s)+' }')+'static inline void S(u32* a, u32 v) { *a = v; }\nextern "C" void fn_00bdb614(T* t, u32* o, int c, u32 n) { Guard<Lock> g(&t->l); for (int i = 0; i < c; i++) { '+l.replace('V',v)+' } }\n'+A%(a,a)))
   r=sweep(a,it,6); show(a,r[0][2],34)
