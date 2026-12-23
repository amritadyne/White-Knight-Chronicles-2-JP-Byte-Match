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
import itertools
HB='if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* q = &M->recs[M->cur - 1]; if (!q->list) return 0; Sub* r = &q->list[M->k++]; '
FV=lambda v:f'fn_00041b94({v})'; SV=lambda v:f'fn_00041bd0({v})'
A4=lambda:'{{r->a = s; r->b = t; r->c = x; r->d = y;||r->c = x; r->d = y; r->a = s; r->b = t;||r->a = s; r->c = x; r->b = t; r->d = y;||r->b = t; r->a = s; r->d = y; r->c = x;}}'
RD='char* s = '+SV('a++')+'; int x = IV(a++); char* t = '+SV('a++')+'; int y = IV(a++); '
SUB='struct Sub { {{char* a; char* b; int c, d;||Any a, b, c, d;||char* a; char* b; Any c, d;}} int u[2]; %s };\n'
def SX(s): return s
TY=lambda b: b
def run(a,sub,off,sz,body,ret=''):
  SZ['Sub']=sz
  for u in (0,1,2):
    decl=['char* a; char* b; int c, d;','Any a, b; Any c, d;','char* a; char* b; Any c, d;'][u]
    bd=body
    if u==1: bd=bd.replace('r->a =','r->a.s =').replace('r->b =','r->b.s =')
    if u: bd=bd.replace('r->c =','r->c.i =').replace('r->d =','r->d.i =')
    print(u,end=' '); go(a,HE+'union Any { int i; float f; u32 u; char* s; };\nstruct Sub { '+decl+' '+sub+' };\n'+L('Rec','12 Sub* list',size=16)+L('M_','0 int k',f'{off} void* heap',f'{off+4} int n',f'{off+8} int cur',f'{off+12} Rec* recs'),V2,HB+bd+' return 1;')
run(0x47a474,'u8 f; int x_; int e; int y_;',184,32,RD+'int z = IV(a++); if (n > 5) r->f = IV(a++); else r->f = 0; '+A4()+' r->e = z;')
run(0x47ccc4,'int u[2]; u8 e; float f[4]; int z_;',200,48,RD+'int z = IV(a++); '+' '.join(f'float f{i} = {FV("a++")};' for i in range(4))+' '+A4()+' r->e = z; '+' '.join(f'r->f[{i}] = f{i};' for i in range(4)))
run(0x47d2ac,'int u[2]; char* e; int f; u16 g; float h, i; int z_;',216,48,RD+'char* z = '+SV('a++')+'; int v = IV(a++); int w = IV(a++); float f0, f1; {{if (n == 8) { f0 = 10.0f; f1 = __builtin_sqrtf('+FV('a++')+'); } else { f0 = '+FV('a++')+'; f1 = '+FV('a++')+'; }||if (n != 8) { f0 = '+FV('a++')+'; f1 = '+FV('a++')+'; } else { f1 = __builtin_sqrtf('+FV('a++')+'); f0 = 10.0f; }}} '.replace('; }}}','; } }}')+A4()+' r->e = z; r->f = v; r->g = w; r->h = f0; r->i = f1;')
