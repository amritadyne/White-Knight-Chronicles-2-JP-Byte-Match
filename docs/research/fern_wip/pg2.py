import pg1
from pg1 import *
O=dict(F); F.clear()
for a,g,k in (('00ae7210','00ae6c50',1),('00ae730c','00ae6c50',2),('00ae7dd8','00ae7814',1),('00ae7ed4','00ae7814',2)):
  bv,dv=(('lbl_01366330','lbl_01366258') if k and g=='00ae6c50' else ('lbl_013662e8','lbl_01366230'))
  for vt in ('void* vt','u32 vt'):
    c='(u32)' if 'u32' in vt else ''
    for d in ('D() __attribute__((noinline)); };\nD::D() { vt = %s%s; fn_%s(this); }'%(c,dv,g),):
      for i in (' : f(-1) {}',' { f = -1; }'):
        F.setdefault(a,[]).append('extern "C" char %s[], %s[];\nstruct D;\n'%(bv,dv)+X(a,'void fn_%s(D*)'%g)+'struct B { '+vt+'; int f; B()'+i+' ~B() { vt = '+c+bv+'; } };\nstruct D : B { '+d+'\n// as ._ZN1DC%dEv 0'%k)
a='00ad6ef4'; F[a]=[]
for x in O[a]:
    y=x.replace('struct Tk { u32 z[2]; double r; }; extern Tk tk __asm__("lbl_015502a8");','extern double tk __asm__("lbl_015502a8");').replace('tk.r','tk')
    F[a]+=[y,y.replace('(double n)','(double n, double r)').replace('(float n)','(float n, double r)').replace('tk *','r *').replace('double r = tk; ','').replace('1000.0f)','1000.0f, r)').replace('1000.0)','1000.0, r)').replace('while (!','double r = tk; while (!')]
a='00acc2d0'; F[a]=[]
for x in O[a]:
    y=x.replace('if (c) return; ','if (!c) { ')+' }'
    F[a]+=[y,y.replace('void f(T* t,','void f(T* t0,').replace('{ if (a)','{ T* t = t0; if (a)'),y.replace('if (unlikely(t->n == 0)) return; t->n->open(o);','Vt* n = t->n; if (unlikely(n == 0)) return; n->open(o);')]
if __name__=='__main__': run(1000)
