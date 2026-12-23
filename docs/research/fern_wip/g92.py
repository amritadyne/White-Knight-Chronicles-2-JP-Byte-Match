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
G='G.recs[G.cur]'
A='{D}.id = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); {D}.a = FV(a + 1); {D}.b = FV(a + 2); {D}.c = FV(a + 3); {D}.d = FV(a + 4); {D}.e = -1.0f;'.replace('{D}',G).replace('FV(','fn_00041b94(')
B='{D}.id = fn_000769b4(&H_, fn_00041bd0(a), 0, -1, 0, 0); a += 2; {D}.a = FV(a++); {D}.b = FV(a++); {D}.c = FV(a++); {D}.d = FV(a++); {D}.e = -1.0f;'.replace('{D}',G).replace('FV(','fn_00041b94(')
C='{D}.id = fn_000769b4(&H_, fn_00041bd0(a), 0, -1, 0, 0); a++; {D}.a = FV(++a); {D}.b = FV(++a); {D}.c = FV(++a); {D}.d = FV(++a); {D}.e = -1.0f;'.replace('{D}',G).replace('FV(','fn_00041b94(')
go(0x2a31dc,HX+FL+'struct Rec { u32 id; float a, b, c, d, e; };\nstruct M_ { char p[4]; int cur; Rec* recs; };\n{{extern M_ G;||M_ G;}}\n',V2,'{{int ret = 0; if (n > 5) { @ G.cur++; ret = 1; } return ret;||if (n <= 5) return 0; @ G.cur++; return 1;}}'.replace('@','XX')) if 0 else None
for nm,x in (('A',A),('B',B),('C',C)):
  for h in ('extern M_ G;','M_ G;'):
    for w in ('int ret = 0; if (n > 5) { @ G.cur++; ret = 1; } return ret;','if (n <= 5) return 0; @ G.cur++; return 1;','if (n > 5) { @ G.cur++; return 1; } return 0;'):
      print(nm,h[:4],w[:8],end=' '); go1(0x2a31dc,HX+FL+'struct Rec { u32 id; float a, b, c, d, e; };\nstruct M_ { char p[4]; int cur; Rec* recs; };\n'+h+'\n',V2,w.replace('@',x))
