import pg4
from pg4 import *
F.clear()
a='00ae7210'; L=[]
for A in ('D*','u32'):
  c='(u32)' if A=='u32' else '(D*)'
  n='struct D;\n'+X(a,'void fn_00ae6c50(%s)'%A)
  for V_,Y,cc in (('void*','char',''),('const Vt*','Vt',''),('u32','char','(u32)'),('u32','Vt','(u32)')):
   for sg in ('Q(int)','Q(u32)','Q(void*)','Q()'):
    m={'Q(int)':'Ei','Q(u32)':'Ej','Q(void*)':'EPv','Q()':'Ev'}[sg]
    for o in ('r.t.vt = %slbl_01366258; r.t.f = -1;'%cc,'r.t.f = -1; r.t.vt = %slbl_01366258;'%cc):
     for dt in ('t.vt = %slbl_01366330;'%cc,'T* p = &t; p->vt = %slbl_01366330;'%cc,'const Vt* volatile* p = (const Vt* volatile*)&t; *p = (Vt*)lbl_01366330;','u64 z = (u32)lbl_01366330; t.vt = (%s)(u32)z;'%V_,'t.sv(lbl_01366330);'):
      L.append(n+'struct Vt { void* p[4]; };\nextern "C" %s lbl_01366330[], lbl_01366258[];\nstruct T { %s vt; int f; void sv(const void* v) { vt = (%s)v; } }; struct R { T t; R() {} ~R() { %s } };\nstruct Q { R r; %s; };\nQ::%s { %s fn_00ae6c50(%s&r); }\n// as ._ZN1QC1%s 0'%(Y,V_,V_,dt,sg,sg,o,c,m))
add(a,[x.replace('(const void* v) { vt = (u32)v;','(const void* v) { vt = (u32)v;') for x in L])
if __name__=='__main__': run(3000)
