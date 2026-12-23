from dt75 import *
from dt78 import vc,PH,HK
from dt69 import MF
if __name__=='__main__':
  a='000ac820'; s=open(OK+'000ac9b0.cpp').read().replace('extern "C" void stub_any();\n','')
  s=s[:s.index('// as')].replace('struct Rt {',HK+'struct Rt {',1)
  HD='void operator delete(void* p) { fn_00bc3c50(tls_00bdd1b0_0.f_0, p, ((Hk*)p)->sz, 21); } '
  it=[('own',s.replace('struct D : Em { int a;','struct D : Em { '+HD+'int a;')),('root',s.replace('struct Rt { ','struct Rt { '+HD)),('em',s.replace('struct Em : Rt {','struct Em : Rt { '+HD))]
  it=[(k,x+'// as ._ZN1DD0Ev 000ac820\n') for k,x in it]
  r=sweep(a,it,2); show(a,r[0][2],30)
  a='001697e4'; it=[]
  h=R+PH+lx('u8','001693b8','void*, void*')+'struct Q { char p[52]; int a; void* b; };\nextern "C" { u8 fn_00be89ac(void*); u8 fn_00158474(Q*); void fn_002081ac(void*, Q*); void fn_0020e104(void*, Ph*); }\nextern "C" int fn_001697e4(void* s, Q** q, Ph* o) { '
  for ar in ('Ph(*o)','*o'):
   for st in (['?q','?!fn_00be89ac(o)','Q* t = *q;','?t','?t->a','?fn_00158474(t)','if (!t->b) { if (!stub_001693b8(s, q)) return 0; } fn_002081ac(t->b, t); fn_0020e104(t->b, &Ph(*o)); return 1;'],
     ['?q','?!fn_00be89ac(o)','Q* t = *q;','?t','?t->a','?fn_00158474(t)','void* b = t->b; if (!b) { if (!stub_001693b8(s, q)) return 0; b = t->b; } fn_002081ac(b, t); fn_0020e104(b, &Ph(*o)); return 1;'],
     ['?q && !fn_00be89ac(o)','Q* t = *q;','?t && t->a && fn_00158474(t)','if (!t->b && !stub_001693b8(s, q)) return 0; void* b = t->b; fn_002081ac(b, t); fn_0020e104(b, &Ph(*o)); return 1;']):
    ss=[('?',x[1:]) if x[0]=='?' else x for x in st]
    if len(ss)>5: ss=[x for x in ss]
    for l,b in nest(ss,'return 0;'):
     if l in ('n'*len(l),'r'*len(l)) or len(l)<4: it.append((l+ar,h+b.replace('&Ph(*o)','&Ph(*o)' if ar[0]=='P' else '&(const Ph&)Ph(*o)')+' return 0; }\n'+A%(a,a)))
  r=sweep(a,it[:40],2); show(a,r[0][2],50)
  a='0020e5bc'; it=[]
  h=R+PH.replace('Ph(void** q)','Ph(void** q, int)')+lx('void**','0020c374','void*, void*')+'struct V1 { char p[48]; void* k; };\nstruct Vo { V1* v; };\nstruct T { char p[32]; void** g; };\nextern "C" { u8 fn_00bf38b4(Ph*); void** fn_00202b9c(void*, void*, Ph*); }\n'
  # o->p is an object whose vtable-like word holds the key
  for ret in ('void**','void*'):
   for i,b in enumerate(('if (fn_00bf38b4(o)) return 0; void** r = stub_0020c374(t, ((V1*)*o->p)->k); if (r) return r; Ph g(t->g, 0); return fn_00202b9c(*g.p, b, &Ph(*o));','void** r = 0; if (fn_00bf38b4(o)) return r; r = stub_0020c374(t, ((V1*)*o->p)->k); if (r) return r; Ph g(t->g, 0); r = fn_00202b9c(*g.p, b, &Ph(*o)); return r;','void** r = 0; if (!fn_00bf38b4(o)) { r = stub_0020c374(t, ((V1*)*o->p)->k); if (!r) { Ph g(t->g, 0); r = fn_00202b9c(*g.p, b, &Ph(*o)); } } return r;')):
    for gg in ('Ph g(t->g, 0);','struct Lk { void** p; Lk(void** q) : p(q) { if (p) fn_00032e9c(*p); } ~Lk() { fn_00032f00(*p); } } g(t->g);'):
     it.append((f'{i}{gg[:9]}{ret}',h+'extern "C" void** fn_0020e5bc(T* t, void* b, Ph* o) { '+b.replace('Ph g(t->g, 0);',gg)+' }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],50)
  a='00563b0c'; it=[]
  XX='struct X { void* a; void* b; u16 k; X() __asm__("fn_00556538"); ~X() __asm__("fn_00556554"); };\nextern "C" { u8 fn_0055b318(X*); u16 fn_00570738(void*, u32); }\n'+lx('u16','0055e9bc','u16').replace('u16) {','u16 h) {')
  XX2=XX.replace('~X() __asm__("fn_00556554"); ','~X() __asm__("fn_00556554"); X(void* a_, void* b_, u16 k_); ')
  for ht in ('u16','u32','int'):
   for i,b in enumerate(('if ((u16)h) { T t = stub_0055e9bc(h); if (fn_00570738(b, t) == (u16)h) { X x; x.a = a; x.b = b; x.k = t; *o = x; return fn_0055b318(o); } } X x; *o = x; return 0;','if ((u16)h) { T t = stub_0055e9bc(h); if (fn_00570738(b, t) == (u16)h) { X x; x.a = a; x.b = b; x.k = t; *o = x; return fn_0055b318(o); } } *o = X(); return 0;','T t; if ((u16)h == 0 || fn_00570738(b, t = stub_0055e9bc(h)) != (u16)h) { *o = X(); return 0; } X x; x.a = a; x.b = b; x.k = t; *o = x; return fn_0055b318(o);','T t; if ((u16)h == 0 || fn_00570738(b, t = stub_0055e9bc(h)) != (u16)h) { X x; *o = x; return 0; } X x; x.a = a; x.b = b; x.k = t; *o = x; return fn_0055b318(o);')):
    for T in ('u16','u32','int'):
     for f in ('int','u16'):
      for rt in ('int',):
       X3=XX.replace('u16 fn_00570738(void*, u32)',f'u16 fn_00570738(void*, {"u32" if f=="int" else "u16"})').replace('u16 __attribute__((noinline)) stub_0055e9bc(',('u32' if T!='u16' else 'u16')+' __attribute__((noinline)) stub_0055e9bc(')
       it.append((f'{ht}{i}{T}{f}',R+X3+f'extern "C" int fn_00563b0c(void* a, void* b, X* o, {ht} h) {{ '+b.replace('T t',T+' t')+' }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],60)
