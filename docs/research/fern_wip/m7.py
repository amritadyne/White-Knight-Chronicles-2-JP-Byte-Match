from m5b import *
print('-----')
M='struct M%d { char c[%d]; ~M%d() __asm__("%s"); };\n'
Z='extern "C" void fn_000bf800(void*);\nextern void* g_vt[];\nstruct Zv { void** vt; ~Zv() __asm__("fn_000bf80c"); };\nstruct Z : Zv { ~Z() { vt = g_vt; fn_000bf800(this); } };\n'
s=M%(1,12,1,'fn_005cd1e8')+M%(2,204,2,'fn_000cda8c')+M%(3,96,3,'fn_0002e4bc')+M%(4,20,4,'fn_005cd17c')
Q('00c26de0',[Z+s+'struct T : Z { char p0[324]; M1 a[3]; char p1[24]; M2 b; M3 c; M4 d, e; };'],D=40)
hs=[]
for t,l,g in itertools.product(('u32 n','void* p','u32 cap'),('b->base','b->base + 0'),(0,1)):
    pass
