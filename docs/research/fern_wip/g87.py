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
D2='extern "C" void* fn_00275a00(void*);\n'
D2='extern "C" void* fn_00275a00(void*);\n'
A5='{{int x = IV(a++);||}} '
OP5='if (n > %d) r->%s = IV(a++); '
# 437b68 / 437cb4
RQ='if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; '
MQ=L('M_','28 void* ok','32 Rec* recs','36 int n','40 int cur')
def H4(h,rq,n=1): return ''.join(f'if (!M->{x}) return 0; ' for x in rq.split())+f'void* h = fn_0037a39c(M->{h}, 0); if (!h) return 0; '
IQ='struct It { int id; char p[%d]; };\n'
CO='extern "C" { int fn_00041b4c(Value*); float fn_00041b94(Value*); }\nstruct M_;\nstatic inline void rgb(float* c, Value* a) { for (int i = 0; i < 3; i++) { {{c[i] = fn_00041b4c(a) / 255.0f; a++;||c[i] = fn_00041b4c(a++) / 255.0f;}} } }\nstatic inline void xyz(float* c, Value* a) { for (int i = 0; i < 3; i++) { {{c[i] = fn_00041b94(a); a++;||c[i] = fn_00041b94(a++);}} } }\n'
OO=L('Obj','180 float c[3]','196 float d[3]','212 float e','216 float f','220 float g','224 float h','228 float i','232 float j')+'struct T_ { Obj* o; };\n'
go(0x52452c,FL+OO+CO,'Value* a, int n, T_* t','Obj* o = t->o; if (n != 12) return 0; {{o->e = fn_00041b94(a++); o->f = fn_00041b94(a++); rgb(o->c, a); o->h = fn_00041b94(a + 3); o->j = fn_00041b94(a + 4); o->g = fn_00041b94(a + 5); o->i = fn_00041b94(a + 6); rgb(o->d, a + 7);||o->e = fn_00041b94(a++); o->f = fn_00041b94(a++); rgb(o->c, a); a += 3; o->h = fn_00041b94(a++); o->j = fn_00041b94(a++); o->g = fn_00041b94(a++); o->i = fn_00041b94(a++); rgb(o->d, a);}} return 0;')
