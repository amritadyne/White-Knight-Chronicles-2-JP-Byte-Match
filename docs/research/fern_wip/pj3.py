import pj2
from pj2 import *
A=list(dict.fromkeys(F['00acf26c'])); F.clear()
a='00acf26c'; L=[]
for i in (6,9,18,21):
    x=A[i]
    for q in ('volatile u32* c = &t->cnt; ','volatile u32& c = t->cnt; '):
        y=x.replace('const int* k, s64 v) { ','const int* k, s64 v) { '+q)
        y=y.replace('(&t->cnt','(c' if '* c' in q else '(&c')
        for z in (y,y.replace('s64 sw = 0, s = 0;','s64 s = 0, sw = 0;'),y.replace('if (ld(','u32 z = ld(').replace(' > 1000) {','; if (z > 1000) {')):
            L+=[z,re.sub(r's \+= x; (sw \+= [^;]*;)',r'\1 s += x;',re.sub(r's \+= k\[i\]; (sw \+= [^;]*;)',r'\1 s += k[i];',z))]
add(a,L)
a='00ade8f8'
for d in ('/ 1000000.0','/ 1000000.0f','* 0.000001'):
  for b in ('s64 t = fn_00bcddb0(0); s64 a = fn_00bcdda0(fn_00bcdd70(&t)); tk.off = a - fn_00bcdda0(fn_00bcdcc0(&t));',):
    for cl in ('struct Tz { Tz() { tk.fr = (double)tbf() %s; %s } }; static Tz tz;','struct Tz { int o; int z; double fr; Tz() { fr = (double)tbf() %s; %s } }; Tz tz __asm__("lbl_015502a0");'):
      x='extern "C" { s64 fn_00bcddb0(s64*); void* fn_00bcdd70(s64*); s64 fn_00bcdda0(void*); void* fn_00bcdcc0(s64*); }\nstruct Tk { int off; int z; double fr; };'+(' extern Tk tk __asm__("lbl_015502a0");\n' if 'tk.fr' in cl else '\n')+SC+cl%(d,b if 'tk.fr' in cl else b.replace('tk.off','o'))+'\n// as ._Z41__static_initialization_and_destruction_0ii 0'
      add(a,x); add(a,x.replace('return r3;','return r3 + 0;').replace('u64 tbf','s64 tbf'))
if __name__=='__main__': run(1500)
