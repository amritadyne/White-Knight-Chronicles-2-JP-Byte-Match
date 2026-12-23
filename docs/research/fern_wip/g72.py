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
go(0x49e9f0,HE+'struct Rec { int a; int* list; u16 n; };\n'+L('M_','96 void* heap','100 u32 n','104 u32 cur','108 Rec* recs','4158 u16 k','4160 bool ok')+'static inline Rec* at(Rec* l, u32 i) { return &l[i]; }\nstatic inline Rec* at2(u32 i, Rec* l) { return &l[i]; }\n',V1,'int ret = 0; if (M->ok) { void* hp = M->heap; {{Rec* l = M->recs;||u32 l = (u32)M->recs;}} u32* c = &M->cur; if (hp) { if (M->n) { if (*c < M->n) { void* h = fn_0037a39c(hp, 0); Rec* r = {{at((Rec*)l, *c)||at2(*c, (Rec*)l)||(Rec*)(*c * 12 + (u32)l)||(Rec*)((char*)l + *c * 12)||*c + (Rec*)l||(Rec*)(*c * sizeof(Rec)) + (u32)l / 12}}; r->a = 0; r->list = 0; r->n = 0; u32 n = IV(a++); r->a = IV(a); r->n = n; u32 s = n * 4; r->list = (int*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); M->k = 0; ret = 1; } } } } return ret;')
NT='if (M->recs) { if (M->ok) { void* h = fn_0037a39c(M->heap, 0); if (h) { BB return 1; } } } return 0;'
go(0x4773f0,HE+U+'struct S8 { char p[8]; };\nstruct It { int a, b, c; S8* list; };\nstruct Rec { int a; int n; It* list; };\n'+L('M_','252 void* ok','268 void* heap','272 int n','276 int cur','280 Rec* recs'),V1,NT.replace('BB','Rec* r = &M->recs[M->cur - 1]; It* p = &r->list[r->n]; p->a = IV(&a[0]); p->b = IV(&a[2]); {{int||u32}} n = IV(&a[3]); p->c = 0; {{u32 s = n * 8; if (n) { p->list = (S8*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p->list, 0, s); } else p->list = 0;||u32 s = n * 8; if (!n) p->list = 0; else { p->list = (S8*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p->list, 0, s); }||p->list = 0; if (n) { u32 s = n * 8; p->list = (S8*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p->list, 0, s); }}} r->n++;').replace('s); }}} r','s); } }} r').replace('s); }||p','s); } ||p'))
