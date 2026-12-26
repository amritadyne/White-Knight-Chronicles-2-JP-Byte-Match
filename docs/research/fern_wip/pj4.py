import pj2
from pj2 import *
F.clear(); a='00ade8f8'
b='s64 t = fn_00bcddb0(0); s64 a = fn_00bcdda0(fn_00bcdd70(&t)); tk.off = a - fn_00bcdda0(fn_00bcdcc0(&t));'
for d in ('/ 1000000.0','/ 1000000.0f'):
  for cl in ('struct Tz { Tz() { tk.fr = (double)tbf() %s; %s } }; static Tz tz;','struct Tz { int z; Tz(int) { tk.fr = (double)tbf() %s; %s } }; static Tz tz(1);','static double ini() { tk.fr = (double)tbf() %s; %s return 0; }\nstatic int tz = (ini(), 1);'):
    for sfx in ('','\nstruct W { ~W(); }; W w;'):
      add(a,'extern "C" { s64 fn_00bcddb0(s64*); void* fn_00bcdd70(s64*); s64 fn_00bcdda0(void*); void* fn_00bcdcc0(s64*); }\nstruct Tk { int off; int z; double fr; }; extern Tk tk __asm__("lbl_015502a0");\n'+SC+cl%(d,b)+sfx+'\n// as ._Z41__static_initialization_and_destruction_0ii 0')
if __name__=='__main__': run(1500)
