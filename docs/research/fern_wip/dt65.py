from dt52 import *
if __name__=='__main__':
  from dtt import best
  OE='struct O { O() __asm__("fn_00bc4840"); ~O() __asm__("fn_00bc4870"); int p[16]; };\nextern "C" { u32 fn_00bc4850(O*); RefBlock<1>* fn_00bdf1e8(void*, u32); void fn_00bc4860(void*, u32, O*); }\n'
  RI='struct RefI2 { int k; char** a; };\nstatic inline char* dat(RefBlock<1>* p) { RefI2* i = (RefI2*)p->e; return *i->a + i->k; }\n'
  n=0
  for rk in ('struct Rk : Ref<1> { Rk(RefBlock<1>* q) { p = q; if (p) p->addref(); } };\n','struct Rk : Ref<1> { Rk(RefBlock<1>* q) { p = q; if (p) p->addref(); } ~Rk() {} };\n','struct Rk { RefBlock<1>* p; Rk(RefBlock<1>* q) { p = q; if (p) p->addref(); } ~Rk() { if (p) { if (p->release() == 0) delete p; p = 0; } } };\n','struct Rk { RefBlock<1>* p; Rk(RefBlock<1>* q) : p(q) { if (p) p->addref(); } void free() { if (p) { if (p->release() == 0) delete p; p = 0; } } ~Rk() { free(); } };\n'):
   for f in ('O o; u32 n = fn_00bc4850(&o); Rk r(fn_00bdf1e8(h, n)); fn_00bc4860(dat(r.p), n, &o); return r;','O o; u32 n = fn_00bc4850(&o); RefBlock<1>* q = fn_00bdf1e8(h, n); Rk r(q); fn_00bc4860(dat(q), n, &o); return r;','O o; u32 n = fn_00bc4850(&o); RefBlock<1>* q; Rk r(q = fn_00bdf1e8(h, n)); fn_00bc4860(dat(q), n, &o); return r;','O o; u32 n = fn_00bc4850(&o); Rk r = fn_00bdf1e8(h, n); fn_00bc4860(dat(r.p), n, &o); return r;'):
    n+=1; best.pop('000f1a44',None); print('#',n,end=' ')
    D('000f1a44',R+RI+OE+rk+'extern "C" Rk fn_000f1a44(void*, void*, void* h) { '+f+' }\n','.fn_000f1a44')
