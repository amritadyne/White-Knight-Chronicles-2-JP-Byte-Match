from dt75 import *
from dt86 import rd
from dt78 import vc,PH,HK
if __name__=='__main__':
  SC='static inline int sc141(u64 a) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = 141; register u64 p2 __asm__("4"); register u64 p3 __asm__("5"); register u64 p4 __asm__("6"); register u64 p5 __asm__("7"); register u64 p6 __asm__("8"); register u64 p7 __asm__("9"); register u64 p8 __asm__("10"); __asm__ volatile ("sc" : "+r"(p1), "+r"(n), "=r"(p2), "=r"(p3), "=r"(p4), "=r"(p5), "=r"(p6), "=r"(p7), "=r"(p8) : : "0", "12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }\n'
  for a,sl,sg,cl in (('00bdbba8',{4:'virtual void* f(int, void*);'},'int a, void* b','return s->f(a, b);'),('00bdba10',{5:'virtual void f(void*, int, void*);'},'void* c, int a, void* b','s->f(c, a, b);')):
   it=[]
   for lk in ('void lock() { u64 id = fn_00bc3af0(); if (o == id) { c++; return; } @ }','void lock() { u64 id = fn_00bc3af0(); if (o == id) c++; else { @ } }','void lock() { u64 id = fn_00bc3af0(); if (o != id) { @ } else c++; }'):
    for lb in ('fn_0105af08(m, 0); while (fn_01057a88(this)) sc141(1); o = id; c = 1;','fn_0105af08(m, 0); while (fn_01057a88(this)) sc141(1); c = 1; o = id;'):
     for ot in ('u64','s64'):
      for g in ('struct Gd { Lk& l; Gd(Lk& k) : l(k) { l.lock(); } ~Gd() { l.unlock(); } };','struct Gd { Lk* l; Gd(Lk* k) : l(k) { l->lock(); } ~Gd() { l->unlock(); } };'):
       it.append((lk[40:75]+lb[-14:]+ot+g[11:16],R+SC+f'struct Lk;\nextern "C" {{ u64 fn_00bc3af0(); void fn_0105af08(void*, int); int fn_01057a88(void*); void fn_01057a48(void*); void fn_0105af28(void*); }}\nstruct Lk {{ int z; int c; {ot} o; char m[32]; '+lk.replace('@',lb)+' void unlock() { if (--c == 0) { o = -1; fn_01057a48(this); fn_0105af28(m); } } };\n'.replace('{ot}',ot)+g+'\n'+vc('V',sl).replace('};','char q[2588]; Lk l; };')+f'extern "C" {"void*" if "return" in cl else "void"} fn_{a}(V* s, {sg}) {{ Gd g({"&" if "Lk*" in g else ""}s->l); '+cl+' }\n'+A%(a,a)))
   r=sweep(a,it,3); show(a,r[0][2],40)
  a='00c2cab8'; it=[]
  for bd in ('if (h != -1) { fn_00035ad4(h); h = -1; }',):
   for m in ('struct Rm : Ref<1> { ~Rm() { fn_0052f048(this); } };','struct Rm : Ref<1> { void cl() __asm__("fn_0052f048"); ~Rm() { cl(); } };','struct Rm { Ref<1> r; ~Rm() { fn_0052f048(this); } };'):
    for v in ('virtual ~Bs() __asm__("fn_005195c8"); char q[60];',):
     it.append((m,R+'extern "C" { void fn_00035ad4(u32); void fn_0052f048(void*); }\nstruct Bs { '+v+' };\n'+m+'\nstruct D : Bs { Rm r; char w[60]; int h; virtual ~D(); };\nD::~D() { '+bd+' }\n// as ._ZN1DD1Ev 00c2cab8\n'))
  r=sweep(a,it,3); show(a,r[0][2],40)
  a='000da03c'; it=[]
  for sp in ('(V4){x, x, x, x}','vec_splat(vec_lvlx(0, &x), 0)'):
   for z in ('0.0f','0.5f'):
    for rn in ('_ZN1DC1ERK3ResS2_','fn_000da03c'):
     body='fn_000d223c(&m, 1.5f, 1.5f, Z, Z); fn_000d225c(&m, 1.5f, 1.5f, Z, Z); fn_000d5154(&m, spl(Z)); fn_000d91a4(&w, a, b);'.replace('Z',z)
     it.append((sp+z+rn[:4],R+'typedef __vector float V4;\nstatic inline V4 spl(float x) { return '+sp+'; }\nextern "C" { void fn_000d223c(void*, float, float, float, float); void fn_000d225c(void*, float, float, float, float); void fn_000d5154(void*, V4); void fn_000d91a4(void*, Res, Res); }\nstruct M { M() __asm__("fn_000d6678"); char p[8]; };\nstruct Bs { Bs() __asm__("fn_000c3668"); int a, b; };\nstruct D : Bs { char w[32]; M m; D(const Res& a, const Res& b); };\nD::D(const Res& a, const Res& b) { '+body+' }\n// as ._ZN1DC1ERK3ResS2_ 000da03c\n'))
  r=sweep(a,it,3); show(a,r[0][2],40)
