import re
exec(open(__import__('os').environ['S']+'/fam.py').read())
SZ['float']=4; SZ['Col']=12; SZ['C4']=4; SZ['Any1']=1
HE='extern "C" void* fn_0037a3c4(void*, int);\n'
FL='extern "C" float fn_00041b94(Value*);\n'
HX='extern "C" u32 fn_000769b4(void*, char*, int, int, int, int);\nstruct Obj_ { int x; };\nextern Obj_ H_;\n'
TAB='extern "C" int fn_0003f3ec(char*, char*);\n'
F3='extern "C" u32 fn_000343e0(void*, char*, int, int, int);\n'
A2='union A1 { char i; };\n'
def go(a,*x,**k):
  if len(__import__('sys').argv)>1 and '%x'%a not in __import__('sys').argv: return
  go1(a,*x,**k)
SZ['Sub4']=4
S4='struct Sub4 { u8 a, b, c, d; void set(int x, int y, int z, int w) { a = x; b = y; c = z; d = w; } };\n'
RI='int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a); '
SR='struct It { char p[8]; u8 a, b, c; char q[5]; };\n'+L('Rec','48 It* list','52 u16 n','54 u16 cur',size=80)+L('M_','8 bool mode','20 int i1','24 Rec* r1','36 int i2','40 Rec* r2')
bd='if (!r->list) return 1; if (r->cur >= r->n) return 1; r->list[r->cur].a = IV(a++); r->list[r->cur].b = IV(a++); r->list[r->cur].c = IV(a++); return 1;'
go(0x44c7c0,SR,V1,'Rec* r; if (M->mode{{|| != 0}}) r = &M->r2[M->i2]; else r = &M->r1[M->i1]; '+bd)
D2='extern "C" void* fn_00275a00(void*);\n'
import random; random.seed(5); SZ["Sub"]=32
P=['q->x = x;','q->y = y;','q->v = z;','q->w = w;','q->e = e;','q->a = id;','o->on = 1;']
pp=[' '.join(random.sample(P,7)) for _ in range(330)]
go(0x1e3520,FL+'extern "C" u32 fn_00bc37b0(char*);\nstruct Sub { int z[2]; u32 a; float y, x, w, v; int e; };\n'+L('Obj','7428 Sub s','7464 {{u8||bool}} on')+L('M_','60 Obj* o'),V2,'if (n < 6) return 1; Obj* o = M->o; char* s = fn_00041bd0(a++); float x = fn_00041b94(a++); float y = fn_00041b94(a++); float z = fn_00041b94(a++); float w = fn_00041b94(a++); int e = IV(a++); Sub* q = &o->s; u32 id = fn_00bc37b0(s); {{'+'||'.join(pp)+'}} return 0;')
