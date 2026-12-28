from k3 import *
T=bat.target('00bea250')
fs=[];nm=[]
TY=['u32','void*','u16*','bool']
IN={'f':'x = 0; y = 0; z = 0; w = 0;','y':'y = 0; z = 0; w = 0; x = 0;','yx':'y = 0; x = 0; z = 0; w = 0;'}
for mx,my,vx,vy,z1,z2,d in itertools.product(TY[:3],TY[:2],TY[:3],TY[:2],IN,IN,(0,1,2)):
    x='struct V { %s x; %s y, z, w; void zero() { %s } };\n'%(vx,vy.replace('*','*') if 0 else vy,IN[z2])
    if vy=='void*': x=x.replace('void* y, z, w','void *y, *z, *w')
    y='struct M { %s x; %s y, z, w; void in() { %s rst(); } void rst() { V* v = (V*)this; v->zero(); } };\n'%(mx,my,IN[z1])
    if my=='void*': y=y.replace('void* y, z, w','void *y, *z, *w')
    e=['struct Bs { virtual ~Bs() __asm__("fn_00085244"); u32 q[9]; };\nstruct @ : Bs { M m[6]; virtual ~@(); };\n@::~@() { m[5].in(); m[4].in(); m[3].in(); m[2].in(); m[1].in(); m[0].in(); }\n','struct Bs { virtual ~Bs() __asm__("fn_00085244"); u32 q[9]; };\nstruct @ : Bs { M m[6]; virtual ~@(); };\n@::~@() { for (int i = 5; i >= 0; --i) m[i].in(); }\n','struct N : M { ~N() { in(); } };\nstruct Bs { virtual ~Bs() __asm__("fn_00085244"); u32 q[9]; };\nstruct @ : Bs { N m[6]; virtual ~@(); };\n@::~@() { }\n'][d]
    fs.append(W+(x+y+e).replace('@','tab_00bea250')); nm.append((mx,my,vx,vy,z1,z2,d))
def g(t):
    pass
