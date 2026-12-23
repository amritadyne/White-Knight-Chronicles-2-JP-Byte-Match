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
AL='{{u32 s = {N} * sizeof(It); if ({N}) { {D} = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30({D}, 0, s); } else {D} = 0;||u32 s = {N} * sizeof(It); {D} = (It*)get(h, s); if (s) fn_00bc2f30({D}, 0, s);||if ({N}) { u32 s = {N} * sizeof(It); {D} = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30({D}, 0, s); } else {D} = 0;}}'
def al(n,d): return AL.replace('{N}',n).replace('{D}',d)
SA='union Any { int i; u32 u; float f; char* s; };\n'
MS='struct Msg { u32 a; u32 b; int c; char p[6]; u8 v, x; char q[12]; };\nstruct M_;\nextern "C" void* fn_00275a00(void*);\n'
SS=st('002313b0','Value* a, int n','int').replace('ATT','noinline')+'static __attribute__((noinline)) void stub_00230230(Msg* m) { asm(""); }\n'
SA=''
HD='extern "C" { int fn_00041b4c(Value*); char* fn_00041bd0(Value*); float fn_00041b94(Value*); void* fn_0037a39c(void*, int); void* fn_00031c3c(void*, u32, int, int); void* fn_00bc2f30(void*, int, u32); }\n'
SZ['Ref']=4
RF='extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); void fn_00275a20(void*); void fn_00276754(void*, char*); }\nstruct Obj { char p[78]; u16 o1, o2; };\nstruct Ref { Obj** p; Ref(Obj** q) : p(0) { if (q) { p = q; fn_00032e9c(*p); } } Ref(const Ref& r) : p(0) { if (r.p) { p = r.p; fn_00032e9c(*p); } } ~Ref() { if (p) fn_00032f00(*p); } };\nstruct Rec { char p[36]; u32 off : 16; u32 f : 14; u32 b : 1; u32 c : 1; char q[4]; };\nstruct S12 { int a, b, c; };\n'
SZ['A_']=12; SZ['B_']=8; SZ['Pool']=24
PO='struct A_ { int a, b, c; };\nstruct B_ { int a, b; };\nstruct Pool { void* heap; B_* b; int nb; A_* mem; int na; int cur; };\n'+L('M_','112 Pool p1_','136 Pool p2_','4158 u16 z','4160 u8 k')
BD='int x = IV(a); int y = IV(a + 1); void* m = fn_00031c3c(fn_0037a39c(h, 0), (x * 12 + y * 8) & ~3, 16, 0); if (!m) return 0; b = (B_*)((char*)m + x * 12); nb = y; na = x; cur = 0; mem = (A_*)m; return 1;'
F1='static inline int make(Value* a, void* h, B_*& b, int& nb, A_*& mem, int& na, int& cur) { if (!h) return 0; '+BD+' }\n'
IVF=lambda t:t.replace('IV(','fn_00041b4c(')

SZ['Ref']=4
F2='static inline int make(Value* a, void* h, B_** b, int* nb, A_** mem, int* na, int* cur) { if (!h) return 0; '+BD.replace('b = (B','*b = (B').replace('nb = y','*nb = y').replace('na = x','*na = x').replace('cur = 0','*cur = 0').replace('mem = (A','*mem = (A')+' }\n'
AR=lambda p:f'M->{p}.heap, &M->{p}.b, &M->{p}.nb, &M->{p}.mem, &M->{p}.na, &M->{p}.cur'
DC='void* h; B_** b; int* nb; A_** mem; int* na; int* cur; if (M->k) { '
AS=lambda p:f'h = M->{p}.heap; b = &M->{p}.b; nb = &M->{p}.nb; mem = &M->{p}.mem; na = &M->{p}.na; cur = &M->{p}.cur;'
go(0x49e83c,HD+PO+IVF(F2),V1,'M->z = 0; {{if (M->k) return make(a, %s); return make(a, %s);||if (M->k) return make(a, %s); else return make(a, %s);||%s } else { %s } return make(a, h, b, nb, mem, na, cur);}}'%(AR('p2_'),AR('p1_'),AR('p2_'),AR('p1_'),DC+AS('p2_'),AS('p1_')))
