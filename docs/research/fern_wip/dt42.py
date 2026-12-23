from dt38 import *
if __name__=='__main__':
  X=X0%12
  OY=R+'struct O { O(void*) __asm__("fn_00561e10"); ~O() __asm__("fn_0056f254"); char p[32]; };\nstruct Y { u32 a, b, c; };\n'+loc('void*','0054bb50','')+'extern "C" { void fn_0056f8ec(Y*, O*, void*); u8 fn_0056eed4(Y*); void* fn_0056efdc(Y*); void* fn_0056f030(Y*); void* fn_00bc2ee0(void*, void*, u32); }\n'
  for cp in ('static inline void cp(void* d, void* s, u32 n) { fn_00bc2ee0(d, s, n); }\n','static inline void cp(void* d, u32 n, void* s) { fn_00bc2ee0(d, s, n); }\n'):
   call='cp(b, P, c)' if 'void* s, u32' in cp else 'cp(b, c, P)'
   for rr in (0,1,2,3):
    def w(cond,P):
      if rr==0: return 'int r; { O o(stub_0054bb50()); Y y; fn_0056f8ec(&y, &o, a); '+cond+' { '+call.replace('P',P)+'; r = 1; } else r = 0; } return r;'
      if rr==1: return 'O o(stub_0054bb50()); Y y; fn_0056f8ec(&y, &o, a); int r; '+cond+' { r = 1; '+call.replace('P',P)+'; } else r = 0; return r;'
      if rr==2: return 'O o(stub_0054bb50()); Y y; fn_0056f8ec(&y, &o, a); '+cond.replace('if (','if (!(')+') return 0; '+call.replace('P',P)+'; return 1;'
      return 'O o(stub_0054bb50()); Y y; fn_0056f8ec(&y, &o, a); void* q; '+cond.replace('void* p; ','').replace('p = ','q = ')+' { '+call.replace('P',P.replace('p','q') if P=='p' else P)+'; return 1; } return 0;'
    D('00551900',OY+cp+'extern "C" int fn_00551900(void* a, void* b, u32 c) { '+w('if (fn_0056eed4(&y))','fn_0056f030(&y)')+' }\n','.fn_00551900')
    D('00551a28',OY+cp+'extern "C" int fn_00551a28(void* a, void* b, u32 c) { '+w('void* p; if (fn_0056eed4(&y) && (p = fn_0056efdc(&y)))','p')+' }\n','.fn_00551a28')
  XX='extern "C" { void fn_0055b208(void*); u8 fn_00559300(void*); s8 fn_00559430(void*); void fn_005a7170(void*); u8 fn_005a6220(void*); void fn_005a631c(u32); }\n'+loc('u8','00562e2c','void*')
  x='struct Xi { int a, b, c; Xi() __asm__("fn_00556538"); ~Xi() __asm__("fn_00556554"); };'
  i1=('if (fn_00559300(&x)) { if (fn_00559430(&x) == 0) fn_005a7170(&x); }','if (fn_00559300(&x) && fn_00559430(&x) == 0) fn_005a7170(&x);')
  i2=('if (stub_00562e2c(*t)) { if (fn_005a6220(&x)) fn_005a631c(k); }','if (stub_00562e2c(*t) && fn_005a6220(&x)) fn_005a631c(k);')
  for a in i1:
   for b in i2:
    for h in ('if (x.a == 0) return; fn_0055b208(&x); %s %s','if (x.a) { fn_0055b208(&x); %s %s }','if (x.a == 0) { return; } else { fn_0055b208(&x); %s %s }'):
     D('00563e60',R+x+'\n'+XX+'extern "C" Xi __attribute__((noinline)) stub_00563dcc(void*, u32) { return Xi(); }\nextern "C" void fn_00563e60(void** t, u32 k) { Xi x = stub_00563dcc(*t, k); '+h%(a,b)+' }\n','.fn_00563e60')
  CC=''.join(f'struct P{i} {{ int x; ~P{i}() __asm__("fn_{a}"); }};\n' for i,a in ((1,'00bf4518'),(2,'00bf44cc'),(3,'00bf4480')))
  for f in ('P@* q = p; for (u32 i = 0; i < n; i++, q++) q->~P@();','P@* q = p; for (u32 i = 0; i < n; i++) (q++)->~P@();','P@* q = p; for (u32 i = 0; i != n; i++, q++) q->~P@();'):
    L=''.join(f'{{ P{i}* p = (P{i}*)((char*)this + o{o}); '+f.replace('@',str(i)).replace('< n',f'< n{i}').replace('!= n',f'!= n{i}')+' } ' for i,o in ((1,1),(2,3),(3,5)))
    D('00226204',R+'struct Rt { virtual ~Rt() __asm__("fn_00032ff0"); };\n'+CC+'struct D : Rt { char p[14]; u16 o1, o2, n1, o3, o4, n2, o5, o6, n3; virtual ~D(); };\nD::~D() { '+L+'}\n',D1)
  Y='extern "C" { void* fn_0054b50c(X*); void fn_%s; }\nstruct Y { float f[8]; float a; int b, c; int d; u8 e; char w[52]; Y() __asm__("fn_00c2e0e8"); };\nstruct O { int a; u8 b; };\n'
  for ad,cal,arg in (('005a8344','003bdc48(void*, Y*)','(p, &y)'),('005a8474','003bfebc(void*, Y*, int)','(p, &y, 1)')):
   for ret in ('u64','bool','u32','u8'):
    for rv in ('r','r & 1','r != 0'):
     b='void* t = stub_005a5b9c(); BR r = 0; if (t) { X x = fn_00563dcc(t, k); void* p; if (fn_0055b318(&x) && (p = fn_0054b50c(&x))) { Y y; y.a = f + y.a; CALL; if (y.c > 0) { o->a = y.d; o->b = y.e; r = 1; } } } return '+rv+';'
     for br in ('bool','u8','int'):
      D(ad,R+X+B3+'struct Y;\n'+Y%cal+'extern "C" X fn_00563dcc(void*, u16);\n'+loc('void*','005a5b9c','')+f'extern "C" {ret} fn_{ad}(O* o, u16 k, float f) {{ '+b.replace('CALL','fn_'+cal[:8]+arg).replace('BR',br)+' }\n','.fn_'+ad)
