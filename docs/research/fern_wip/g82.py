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
AA=(0x4af6a0,32),(0x4af83c,16),(0x4af9d8,0)
def ar(a,o,b):
  go(a,HE+'struct It { char p[32]; };\nstruct C_ { char p[6]; {{short||u8}} k; };\nextern C_* C;\n'+L('M_',*([] if not o else [])+[f'{o} void* heap',f'{o+4} It** a',f'{o+8} {{{{int||u32}}}}* n',f'{o+12} int* k']),V1,b)
B='u8 i = IV(a++); int n = IV(a++); if (i >= 10) return 0; if (!M->a) return 0; if (!M->n) return 0; if (!M->k) return 0; {{M->n[i] = 0; M->a[i] = 0; M->k[i] = 0;||M->a[i] = 0; M->n[i] = 0; M->k[i] = 0;}} if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; M->n[i] = n; if (!n) return 0; {{u32 s = n * sizeof(It); M->a[i] = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->a[i], 0, s);||M->a[i] = (It*)fn_00031c3c(h, n * sizeof(It), 16, 0); fn_00bc2f30(M->a[i], 0, n * sizeof(It));}} C->k = i; return 1;'
ar(0x4af6a0,32,B)
def nw(a,o,rs,sz,isz,off,x='',k='int',lst='if (M->cur > M->n) return 0; '):
  go(a,HE+SA+f'struct It {{ char p[{isz}]; }};\n'+L('Rec',*rs,size=sz)+L('M_',f'0 {k} k',f'{o} void* heap',f'{o+4} {{{{int||u32}}}} n',f'{o+8} {{{{int||u32}}}} cur',f'{o+12} Rec* recs'),V1,'if (!M->heap) return 0; if (!M->recs) return 0; '+lst+'void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* r = &M->recs[M->cur++]; char* s_ = fn_00041bd0(a++); int y = IV(a++); int z = IV(a++); '+x+' M->k = 0; return 1;')
nw(0x47a654,184,('0 Any a','4 int b','8 {{int||Any}} n','12 It* list'),16,32,0,'r->a.s = s_; r->b = y; *(int*)&r->n = z; '.replace('*(int*)&','')+al('z','r->list'))
nw(0x479f68,232,('0 Any a','4 int b','52 int n','56 It* list'),128,44,0,'r->a.s = s_; r->b = y; r->n = z; '+al('z','r->list'))
nw(0x47a9a8,152,('0 Any a','4 int b','8 int n','12 It* list'),16,4,0,'r->a.s = s_; r->b = y; {{r->n = z; ||}}'+al('z','r->list'))
go(0x47af2c,HE+SA+'struct It { char p[8]; };\nstruct Rec { Any a; int b, n; It* list; };\n'+L('M_','4 int k','92 void* heap','96 int n','100 int cur','108 Rec* recs'),V1,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* r = &M->recs[M->cur]; char* s_ = fn_00041bd0(a++); int y = IV(a++); int z = IV(a++); {{r->b = y; r->a.s = s_;||r->a.s = s_; r->b = y;}} r->n = 0; r->list = 0; if (z) { r->n = z; u32 s = z * sizeof(It); r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); } M->k = 0; return 1;')
go(0x470194,HE+'struct It { char p[104]; };\n'+L('M_','4 int* cn','8 int* ck','12 void* heap','16 int* n','20 int* k','24 It** a'),V1,'if (!M) return 0; if (!M->heap) return 0; if (!M->n) return 0; if (!M->k) return 0; if (!M->a) return 0; {{int||u32}} i = IV(a++); int n = IV(a++); if (n <= 0) return 0; if (i >= 18) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; {{u32 s = n * sizeof(It);||}} M->a[i] = (It*)fn_00031c3c(h, n * sizeof(It), 16, 0); if (!M->a[i]) return 0; fn_00bc2f30(M->a[i], 0, n * sizeof(It)); M->n[i] = n; M->k[i] = 0; {{M->cn = &M->n[i]; M->ck = &M->k[i];||M->ck = &M->k[i]; M->cn = &M->n[i];}} return 1;')
go(0x2a31dc,HX+FL+'struct Rec { u32 id; float a, b, c, d, e; };\nstruct M_ { char p[4]; int cur; Rec* recs; };\n',V2,'if (n < 6) return 0; M->recs[M->cur].id = fn_000769b4(&H_, fn_00041bd0(&a[0]), 0, -1, 0, 0); M->recs[M->cur].a = FV(&a[2]); M->recs[M->cur].b = FV(&a[3]); M->recs[M->cur].c = FV(&a[4]); M->recs[M->cur].d = FV(&a[5]); M->recs[M->cur].e = -1.0f; M->cur++; return 1;'.replace('FV(','fn_00041b94('))
