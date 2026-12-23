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
MS='struct Msg { u32 a; u32 b; int c; char p[6]; u8 v, x; char q[12]; };\nstruct M_;\nextern "C" void* fn_00275a00(void*);\n'
SS=st('002313b0','Value* a, int n','int').replace('ATT','noinline')+'static __attribute__((noinline)) void stub_00230230(Msg* m) { asm(""); }\n'
SA=''
M2=MS.replace('char p[6]; u8 v, x;','char p[5]; u8 w, u, v;')
M3=MS.replace('char p[6]; u8 v, x;','int r; u8 w, t, u, v;')
E2=' Msg m; fn_00275a00(&m); m.a = x; m.b = y; m.c = z; m.w = w; m.v = v; m.u = u; stub_00230230(&m); return 0;'
E3=E2.replace('m.u = u;','m.u = u; m.t = t;')
P1='u32 x = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); u32 y = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); int w = IV(a++); '
OP='static inline int opt1(Value*& a, int n, int& k) { if (n <= k) return 0; k++; return fn_00041b4c(a++); }\nstatic inline int opt2(Value*& a, int n, int& k) { int v = 0; if (n > k) { v = fn_00041b4c(a++); k++; } return v; }\nstatic inline int opt3(Value*& a, int n, int& k) { return n > k ? (k++, fn_00041b4c(a++)) : 0; }\nstatic inline void opt4(Value*& a, int n, int& k, int& v) { if (n > k) { v = fn_00041b4c(a++); k++; } }\nstatic inline void opt5(Value*& a, int n, int& k, int& v) { if (n > k) { v = fn_00041b4c(a++); k++; } else v = 0; }\n'
HD='extern "C" { int fn_00041b4c(Value*); char* fn_00041bd0(Value*); float fn_00041b94(Value*); void* fn_0037a39c(void*, int); void* fn_00031c3c(void*, u32, int, int); void* fn_00bc2f30(void*, int, u32); }\n'
def mk(f,vs):
  i=f; 
  if i in(1,2,3): return 'int k = 3; '+' '.join(f'int {v} = opt{i}(a, n, k);' for v in vs)
  if i==4: return 'int k = 3; '+' '.join(f'int {v} = 0;' for v in vs)+' '+' '.join(f'opt4(a, n, k, {v});' for v in vs)
  if i==5: return 'int k = 3; '+' '.join(f'int {v}; opt5(a, n, k, {v});' for v in vs)
  if i==6: return ' '.join(f'int {v} = n > {q} ? IV(a++) : 0;' for q,v in enumerate(vs,3))+f' int k = {3+len(vs)}; if (n < k) k = n;'
  if i==7: return 'int k = 3; '+' '.join(f'int {v}; if (n > {q}) {{ {v} = IV(a++); k = {q+1}; }} else {v} = 0;' for q,v in enumerate(vs,3))
  if i==8: return ' '.join(f'int {v} = 0;' for v in vs)+' int k = 3; '+' '.join(f'if (k < n) {{ k = {q+1}; {v} = IV(a++); }}' for q,v in enumerate(vs,3))
  if i==9: return ' '.join(f'int {v} = 0;' for v in vs)+' int k = 3; '+' '.join(f'if (k != n) {{ k = {q+1}; {v} = IV(a++); }}' for q,v in enumerate(vs,3))
  if i==10: return ' '.join(f'int {v} = 0;' for v in vs)+' int k = 3; '+' '.join(f'if (k != n) {{ {v} = IV(a++); k++; }}' for q,v in enumerate(vs,3))
  if i==11: return ' '.join(f'int {v} = 0;' for v in vs)+' int k = 3; '+' '.join(f'if (n - k) {{ {v} = IV(a++); k++; }}' for q,v in enumerate(vs,3))
import itertools,sys
HS=lambda v:f'fn_000769b4(&H_, fn_00041bd0({v}), 0, -1, 0, 0)'
TL=lambda st:' int z = stub_002313b0(a, n - k); Msg m; fn_00275a00(&m); '+st+' stub_00230230(&m); return 0;'
def nest(vs,rd=lambda v:'IV(a++)'):
  b=' '.join(f'if (n != {q}) {{ {v} = {rd(v)}; k = {q+1};' for q,v in enumerate(vs,3)); return b+' }'*len(vs)
def al(s): return '{{'+'||'.join(s)+'}}'
P0='u32 x = '+HS('a++')+'; u32 y = '+HS('a++')+'; '
go(0x2329d4,HX+HD+M2,V2,'if (n < 3) return 1; '+P1+'u8 u = 0; u8 v = 0; int k = 3; '+nest('vu')+TL('m.a = x; m.b = y; m.c = z; m.w = w; m.v = v; m.u = u;'),SS)
M3=MS.replace('char p[6]; u8 v, x;','u32 r; u8 w, v, t, u, s;').replace('char q[12]','char q[7]')
go(0x2318d8,HX+HD+M3,V2,'if (n < 3) return 1; '+P1+'u8 v = 0; u8 t = 0; u8 u = 0; int k = 3; '+nest('vut')+TL(al(['m.a = x; m.b = y; '+' '.join(p)+' '+' '.join(q) for p in itertools.permutations(('m.c = z;','m.w = w;')) for q in itertools.permutations(('m.v = v;','m.u = u;','m.t = t;'))])),SS)
for od in itertools.permutations('vut'):
  go(0x2324bc,HX+HD+M3,V2,'if (n < 3) return 1; '+P0+'u32 w = '+HS('a++')+'; '+' '.join(f'u8 {v} = 0;' for v in od)+' int k = 3; '+nest('vut')+TL('{{m.a = x; m.b = y; m.r = w; m.c = z;||m.a = x; m.b = y; m.c = z; m.r = w;}} m.v = v; m.u = u; m.t = t;'),SS)
for od in (('v','u','t','h'),('h','v','t','u'),('v','t','u','h'),('v','h','t','u'),('u','v','t','h'),('h','u','t','v')):
  go(0x23331c,HX+HD+M3,V2,'if (n < 3) return 1; '+P1+' '.join(f'u8 {v} = 0;'.replace('u8 h','u32 h') for v in od)+' int k = 3; '+nest('hvut',lambda v: HS('a++') if v=='h' else 'IV(a++)')+TL('{{m.a = x; m.b = y; m.c = z; m.r = h; m.s = w;||m.a = x; m.b = y; m.r = h; m.c = z; m.s = w;||m.a = x; m.b = y; m.s = w; m.r = h; m.c = z;}} m.v = v; m.u = u; m.t = t;'),SS)
