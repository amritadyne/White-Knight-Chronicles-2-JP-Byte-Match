from dt75 import *
def rd(f): return open('build/try/sw/'+f+'.cpp').read().replace('extern "C" void stub_any();\n','',1)
if __name__=='__main__':
  a='0034c47c'; s=rd('0034c47c_12'); i0=s.index('struct V3'); i1=s.index('extern "C" int fn_0034c47c'); it=[]
  import re
  print(re.sub(r'\n',' ',s[i0:i0+160]))
  for k,V in enumerate(('struct V3 { float x, y, z; V3(float a, float b, float c) { set(a, b, c); } void set(float a, float b, float c) { x = a; y = b; z = c; } };','struct V2 { float x, y, z; };\nstruct V3 : V2 { V3(float a, float b, float c) { x = a; y = b; z = c; } };','struct V3 { float f[3]; V3(float a, float b, float c) { f[0] = a; f[1] = b; f[2] = c; } };','struct V3 { float x, y, z; V3(float a, float b, float c) { *(volatile float*)&x = a; *(volatile float*)&y = b; *(volatile float*)&z = c; } };','struct V3 { float x, y, z; V3(float a, float b, float c) { V3* t = (V3*)(u32)this; t->x = a; t->y = b; t->z = c; } };','struct V3 { float x, y, z; V3(float a, float b, float c) { float* t = (float*)(u32)this; t[0] = a; t[1] = b; t[2] = c; } };','struct V3 { float x, y, z, w; V3(float a, float b, float c) { x = a; y = b; z = c; } } __attribute__((aligned(16)));','struct V3 { float x, y, z; V3(float a, float b, float c) { x = a; y = b; z = c; } ~V3() {} };')):
   b=s[i1:]
   for m in (0,1,2):
     bb=b
     if m==1: bb=b.replace('V3 v(x, y, z);','').replace('&v','(void*)&(const V3&)V3(x, y, z)')
     if m==2: bb=b.replace('V3 v(x, y, z);','V3 v(x, y, z); V3* w = (V3*)(u32)&v;').replace('&v,','w,')
     it.append((f'{k}{m}',s[:i0]+V+'\n'+bb))
  r=sweep(a,it,3); show(a,r[0][2],30)
  a='00563b0c'; it=[]
  XX='struct X { void* a; void* b; u16 k; X() __asm__("fn_00556538"); ~X() __asm__("fn_00556554"); };\nextern "C" { u8 fn_0055b318(X*); u16 fn_00570738(void*, u32); }\n'
  for T,T2 in (('u32','u32'),('u16','u16'),('u32','u16'),('void*','void*'),('int','int'),('u16','u32')):
   for e in ('X x; x.a = a; x.b = b; x.k = (u32)t; *o = x; return fn_0055b318(o);','X x; x.b = b; x.a = a; x.k = (u32)t; *o = x; return fn_0055b318(o);'):
    for z in ('X x; *o = x; return 0;','*o = X(); return 0;'):
     for c in ('(u16)h == 0 || (u16)h != fn_00570738(b, (u32)(t = stub_0055e9bc(h)))','!h || h != fn_00570738(b, (u32)(t = stub_0055e9bc(h)))','(u16)h == 0 || (t = stub_0055e9bc(h), (u16)h != fn_00570738(b, (u32)t))'):
      it.append((f'{T}{T2}{e[5:9]}{z[:4]}{c[:9]}',R+XX+'extern "C" '+T+' __attribute__((noinline)) stub_0055e9bc(u16 h) { stub_any(); return 0; }\nextern "C" int fn_00563b0c(void* a, void* b, X* o, u16 h) { '+T2+' t; if ('+c+') { '+z+' } '+e+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  a='005bcc04'; it=[]
  for f in ('9','25'):
   s=rd('005bcc04_'+f)
   for i,(o,n) in enumerate((('',''),('if (fn_0055b318(&x)) { if (fn_005598f0(&x)) {','if (fn_0055b318(&x) && fn_005598f0(&x)) { {'),('if (fn_0055b318(&x)) { if (fn_005598f0(&x)) {','if (ok(&x)) { {'),('if (fn_0055b318(&x)) { if (fn_005598f0(&x)) {','if (ok(&x) == true) { {'),('if (fn_0055b318(&x)) { if (fn_005598f0(&x)) {','if ((int)fn_0055b318(&x) != 0) { if (fn_005598f0(&x)) {'),('if (fn_0055b318(&x)) {','bool v = fn_0055b318(&x); if (v) {'),('if (fn_0055b318(&x)) { if (fn_005598f0(&x)) {','if (!fn_0055b318(&x) || !fn_005598f0(&x)) return; { {'),('if (fn_0055b318(&x)) {','if (!fn_0055b318(&x)) return; {'))):
    t=s.replace(o,n) if o else s
    t=t.replace('extern "C" void fn_005bcc04','static inline bool ok(X* x) { return fn_0055b318(x) && fn_005598f0(x); }\nextern "C" void fn_005bcc04')
    it.append((f+str(i),t)); it.append((f+str(i)+'b',t.replace('u8 fn_005598f0','bool fn_005598f0').replace('u8 fn_0055b318','bool fn_0055b318')))
  r=sweep(a,it,3); show(a,r[0][2],40)
