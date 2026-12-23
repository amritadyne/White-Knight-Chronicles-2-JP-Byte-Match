from dt75 import *
import re
def rd(f): return open(f).read().replace('extern "C" void stub_any();\n','',1)
if __name__=='__main__':
  a='0034c47c'; s=rd(S+'/k2.cpp'); i0=s.index('struct V3'); i1=s.index('extern "C" int fn_0034c47c'); it=[]
  for k,V in enumerate(('struct V3 { float x, y, z; V3(float a, float b, float c) { float* t = (float*)(u32)this; t[0] = a; t[1] = b; t[2] = c; } } __attribute__((aligned(16)));','struct V3 { float x, y, z, w; V3(float a, float b, float c) { float* t = (float*)(u32)this; t[0] = a; t[1] = b; t[2] = c; } } __attribute__((aligned(16)));','union V3 { vec_float4 v; float f[4]; V3(float a, float b, float c) { float* t = (float*)(u32)&v; t[0] = a; t[1] = b; t[2] = c; } };')):
   it.append((str(k),s[:i0]+V+'\n'+s[i1:]))
  r=sweep(a,it,3); show(a,r[0][2],30)
  a='005bcc04'; s=rd(S+'/k1.cpp'); it=[('0',s)]
  P=[('G3);','G3); return;'),('X x = fn_00563dcc(t->a, t->b);','X x = gx(t);'),('X x = fn_00563dcc(t->a, t->b);','void* ta = t->a; X x = fn_00563dcc(ta, t->b);'),('fn_0055e700(t->a, G3);','fin(t);'),('void* a; u16 b; };','void* a; s16 b; };'),('X x = fn_00563dcc(t->a, t->b);','X x(fn_00563dcc(t->a, t->b)); X& y = x;'),('fn_0055b318(&x) && fn_005598f0(&x)','ok(&x)'),('fn_0055b318(&x) && fn_005598f0(&x)','x.ok()')]
  for n in range(1,4):
   for c in itertools.combinations(range(len(P)),n):
    t=s; good=1
    for i in c:
      if P[i][0] not in t: good=0;break
      t=t.replace(P[i][0],P[i][1])
    if not good: continue
    t=t.replace('extern "C" void fn_005bcc04','static inline X gx(T* t) { return fn_00563dcc(t->a, t->b); }\nstatic inline void fin(T* t) { fn_0055e700(t->a, G3); }\nextern "C" void fn_005bcc04')
    it.append((str(c),t))
  r=sweep(a,it,4); show(a,r[0][2],40)
  a='00294cf8'; it=[]
  src=open('build/try/sw/00294cf8_0.cpp').read().replace('extern "C" void stub_any();\n','',1)
  print(src[-560:])
