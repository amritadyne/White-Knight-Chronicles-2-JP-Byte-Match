from dt43 import *
if __name__=='__main__':
  X=X0%12
  # store order fixed by local copies / inline helpers
  Y='extern "C" { void* fn_0054b50c(X*); void fn_%s; }\nstruct Y { float f[8]; float a; int b, c; int d; u8 e; char w[52]; Y() __asm__("fn_00c2e0e8"); };\nstruct O { int a; u8 b; };\n'
  for ad,cal,arg in (('005a8344','003bdc48(void*, Y*)','(p, &y)'),('005a8474','003bfebc(void*, Y*, int)','(p, &y, 1)')):
   for ret in ('u64 fn','bool fn'):
    for add in ('y.a += f;','y.a = y.a + f;','y.add(f);','float g = y.a; y.a = g + f;'):
     for rt in ('return r;','return r ? 1 : 0;','return (u32)r & 1;'):
      b='void* t = stub_005a5b9c(); bool r = false; if (t) { X x = fn_00563dcc(t, k); void* p; r = false; if (fn_0055b318(&x) && (p = fn_0054b50c(&x))) { Y y; '+add+' CALL; if (y.c > 0) { o->a = y.d; o->b = y.e; r = true; } } } '+rt
      D(ad,R+X+B3+'struct Y;\n'+(Y%cal).replace('Y() __asm__','void add(float g) { a += g; } Y() __asm__')+'extern "C" X fn_00563dcc(void*, u16);\n'+loc('void*','005a5b9c','')+f'extern "C" {ret}_{ad}(O* o, u16 k, float f) {{ '+b.replace('CALL','fn_'+cal[:8]+arg)+' }\n','.fn_'+ad)
