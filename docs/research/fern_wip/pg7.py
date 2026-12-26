import pg4
from pg4 import *
F.clear()
a='00ae7210'; L=[]
for A in ('D*','u32'):
  c='(u32)' if A=='u32' else '(D*)'
  n='struct D;\n'+X(a,'void fn_00ae6c50(%s)'%A)
  for d in ('virtual ~B() {}','~B() {}'):
   for b,dd in (('int f; B() : f(-1) {}','D() {}'),('int f;','D() { f = -1; }'),('int f; B() { f = -1; }','D() {}'),('','int f; D() : f(-1) {}')):
    for q in ('struct Q { D r; Q(); };\nQ::Q() { fn_00ae6c50(%s&r); }','struct Q : D { Q(); };\nQ::Q() { fn_00ae6c50(%sthis); }'):
      L.append(n+'struct B { virtual void v0(); %s %s };\nstruct D : B { virtual void v0(); %s };\n'%(d,b,dd)+q%c+'\n// as ._ZN1QC1Ev 0')
  for V_ in ('void*','u32','const Vt*'):
    cc='(u32)' if V_=='u32' else ''
    for o1 in ('t.vt = @D; t.f = -1;','t.f = -1; t.vt = @D;'):
     for w in ('Q::Q() : r() { }','Q::Q() { @I }'):
      e='struct Vt { void* p[4]; };\nextern "C" @Y lbl_01366330[], lbl_01366258[];\n'
      for Y in ('Vt','char'):
        if V_[0]=='c' and Y=='char': continue
        for u in ('','__attribute__((may_alias)) '):
          i=o1.replace('@D',cc+'lbl_01366258')+' fn_00ae6c50(%s&t);'%c
          L.append(n+e.replace('@Y',Y)+'typedef %s %sV;\nstruct T { V vt; int f; }; struct R { T t; R() { %s } ~R() { t.vt = %slbl_01366330; } };\nstruct Q { R r; Q(); };\n'%(V_,u,o1.replace('@D',cc+'lbl_01366258') if '@I' in w else i.split(' fn_')[0],cc)+w.replace('@I','fn_00ae6c50(%s&r.t);'%c).replace('{ }','{ fn_00ae6c50(%s&r.t); }'%c)+'\n// as ._ZN1QC1Ev 0')
          L.append(n+e.replace('@Y',Y)+'typedef %s %sV;\nstruct T { V vt; int f; }; struct R { T t; ~R() { t.vt = %slbl_01366330; } };\nstruct Q { R r; Q(); };\nQ::Q() { %s }'%(V_,u,cc,i.replace('t.','r.t.').replace('&t','&r.t'))+'\n// as ._ZN1QC1Ev 0')
add(a,L)
if __name__=='__main__': run(3000)
