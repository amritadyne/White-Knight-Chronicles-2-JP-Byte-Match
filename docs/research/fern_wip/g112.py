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
SZ["R44"]=44; SZ["R68"]=68; SZ["It"]=10; SZ["A_"]=12; SZ["B_"]=24; SZ["R36"]=36
go(0x43fda8,U+'struct M_;\nstruct R36 { int a; u16 b, c; float d, e, f, g, h, i, j; };\nstruct Q { int a; u32 n, cur; R36* recs; };\nstruct G_ { int a; Q* q; };\nextern G_ G;\n',V2,'Q* q = G.q; if (!stub_0043f4f0(q)) return 0; if (q->n <= q->cur) return 0; R36* r = &q->recs[q->cur]; {{r->c = 0; r->f = 1.0f; r->j = 0; r->a = 0; r->b = 0; r->d = 1.0f; r->e = 1.0f; r->g = 0; r->h = 0; r->i = 0;||r->a = 0; r->b = 0; r->c = 0; r->d = 1.0f; r->e = 1.0f; r->f = 1.0f; r->g = 0; r->h = 0; r->i = 0; r->j = 0;}} r->a = IV(a++); r->b = IV(a++); r->c = IV(a++); float x = FV(a++); float y = FV(a++); float z = FV(a++); r->d = x; r->e = y; r->f = z; float u = FV(a++); float v = FV(a++); float w = FV(a++); r->g = u; r->h = v; r->i = w; if (n > 9) { a++; if (n > 11) { a++; r->j = FV(a) * 0.01745329238474369f; } } G.q->cur++; return 1;'.replace('FV(','fn_00041b94('),st('0043f4f0','Q* m','bool'))
