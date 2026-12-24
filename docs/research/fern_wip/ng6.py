import sys,os,itertools,re
import ng5; from ng5 import *
F.clear()
from mam import main
P=[]
LX2=LX.replace('int fn_0105af08','int fn_0105af08')
G2='struct Cx; extern Cx* gc __asm__("lbl_015502b0");\nstruct Hp { char z[292]; }; struct Mg { char z[80]; Hp h1; Hp h2; char z2[2269-664]; bool b2269; }; extern Mg mg __asm__("lbl_01551208");\nextern "C" { void fn_00bce100(Cx*, u8); void fn_00bce230(Cx*, u32); void fn_00bce240(Cx*); void fn_00bce250(Cx*, u8, u32); void fn_00bcdf70(Cx*, u32, u32); void fn_00ae33f8(Cx*); void fn_00b8a050(void*, u32); void fn_00b898f4(void*); static __attribute__((noinline)) void fn_00b7c5fc(void* t) { __asm__("" : : "r"(t)); stub_any(); } }\n'
PG='struct Pg { u32* a; u32 b; }; struct Q { Pg* z; };\n'
TT='struct Bf { u32** p; u32 cur; };\nstruct T { char z[28]; u32 w28; char z1[8]; u32 w40; char z2[53-44]; bool b53; char z3[448-54]; Bf a[1]; u32 ia; Bf* c; u32 ic; char z4[816-472]; Mx m; };\n'
P=[]
open(os.environ['S']+'/none.txt','w').write('')
if __name__=='__main__': main()
