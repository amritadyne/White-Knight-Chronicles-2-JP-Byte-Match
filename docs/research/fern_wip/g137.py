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
SA=''
FV=lambda v:f'fn_00041b94({v})'; SV=lambda v:f'fn_00041bd0({v})'
import re
D2='struct D_ { u64 f; };\nstruct T_; struct M_;\n'
SA3='Value* a, int n, T_* t'
STB=st('0019fd0c','T_* t','Set*')+st('0019fd14','T_* t','D_*')
R1='struct Rec { char p0[8]; float w; char p1[4]; float d, x, y, z; };\n'
R2='struct Rec2 { char p[20]; float x; char q[4]; float y; };\n'
CL='{ float w = fn_00041b94(a++); r->w = w; if ({{w > 1.0f or w < 0.0f||!(w <= 1.0f and w >= 0.0f)}}) r->w = 0.5f; }'
H=HE+'extern "C" float fn_00041b94(Value*);\nstruct Set { char p[28]; int base; };\n'+R1+D2
al=lambda c: '{{'+c[0]+'||'+c[1]+'}}'
go(0x1a30ac,H,SA3,'Set* s = stub_0019fd0c(t); if ({{(u32)(stub_0019fd14(t)->f >> 63)||(stub_0019fd14(t)->f >> 63) != 0||(bool)(stub_0019fd14(t)->f >> 63)}}) return 0; int x = IV(a++) + s->base; int y = IV(a++) + s->base; float z = '+FV('a++')+'; Rec* r = stub_001a2d1c(t, x, y, z); if (!r) return 0; {{float v = '+FV('a++')+'; float k = r->x; r->x = v * k;||float v = '+FV('a++')+'; float k = r->x; r->x = k * v;}} r->y = k * '+FV('a++')+'; r->z = k * '+FV('a++')+'; if (n > 6) r->d = '+FV('a++')+'; r->w = 0.5f; if (n > 7) '+CL+' return 1;',STB+'static __attribute__((noinline)) Rec* stub_001a2d1c(T_* t, int x, int y, float z) { Rec* r; __asm__ volatile ("" : "=r"(r) : "r"(t), "r"(x), "r"(y), "f"(z)); return r; }\n')
H4=HE+'extern "C" float fn_00041b94(Value*);\nstruct Grp { int first, count, c; s16 id[12]; };\nstruct Rec2_; struct Set { char p[44]; int n; Grp g[4]; };\n'+D2+R2
go(0x1a7be4,H4,SA3,'Set* s = stub_0019fd0c(t); if (n < 2) return 0; if ({{(u32)(stub_0019fd14(t)->f >> 63)||(stub_0019fd14(t)->f >> 63) != 0||(bool)(stub_0019fd14(t)->f >> 63)}}) return 0; int g = IV(a++); if (g >= s->n) return 0; Grp* q = &s->g[g]; {{int k = 1; int i = 0; do {||int i = 0; int k = 1; do {}} float v = '.replace('do {}}','do { }}')+FV('a++')+'; k++; {{int||s16||u16}} id = q->id[i / 2]; Rec2* x = stub_001a751c(id, q->first + i, t); Rec2* y = stub_001a751c(id, q->first + i + 1, t); if (!x) return 0; if (!y) return 0; x->x = v; y->x = v; i += 2; } while {{(i <= q->count and k < n)||(k < n and i <= q->count)}}; return 1;',STB+st('001a751c','int id, int k, T_* t','Rec2*'))
go(0x1a79f8,H4,SA3,'Set* s = stub_0019fd0c(t); if (n < 2) return 0; if ({{(u32)(stub_0019fd14(t)->f >> 63)||(stub_0019fd14(t)->f >> 63) != 0||(bool)(stub_0019fd14(t)->f >> 63)}}) return 0; int g = IV(a++); if (g >= s->n) return 0; Grp* q = &s->g[g]; {{int k = 1; int i = 0; do {||int i = 0; int k = 1; do {}} float v = '.replace('do {}}','do { }}')+FV('a++')+'; float w = '+FV('a++')+'; {{k += 2;||}} int id = q->id[i / 2]; Rec2* x = stub_001a751c(id, q->first + i, t); Rec2* y = stub_001a751c(id, {{q->first + i + 1||q->first + k}}, t); {{||k += 2; }}if (!x) return 0; if (!y) return 0; x->x = v; x->y = w; y->x = v; y->y = w; i += 2; } while {{(i <= q->count and k < n)||(k < n and i <= q->count)}}; return 1;',STB+st('001a751c','int id, int k, T_* t','Rec2*'))
