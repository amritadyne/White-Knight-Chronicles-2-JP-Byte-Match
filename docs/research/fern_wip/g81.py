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
go(0x46d2e8,HX+HE+L('Rec','4 u32* t[6]',size=28)+L('O','8 Rec* recs')+L('M_','84 void* heap','88 O* o','92 u16 i','94 u16 j'),V2,'Rec* l = M->o->recs; u16 k = M->i; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; Rec* r = &l[k]; if (n > 0) { r->t[M->j] = (u32*)fn_00031c3c(h, 16, 16, 0); u32* t = r->t[M->j]; t[3] = 0; t[0] = 0; t[1] = 0; t[2] = 0; for (int i = 0; {{i < n||i != n}}; i++) { {{u32* p = r->t[M->j] + i; *p = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0);||u32* p = &r->t[M->j][i]; char* s = fn_00041bd0(a++); *p = fn_000769b4(&H_, s, 0, -1, 0, 0);||u32& p = r->t[M->j][i]; p = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0);||u32* p = i + r->t[M->j]; *p = fn_000769b4(&H_, fn_00041bd0(a), 0, -1, 0, 0); a++;}} } } M->j++; return 1;')
