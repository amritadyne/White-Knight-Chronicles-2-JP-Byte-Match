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
SA=''
ZZ='int n; void clr() { n = 0; for (int i = 0; i < 15; i++) v[i] = 0; }'
SZ['S']=64
go(0x4996e0,HE+U+'struct S { int v[15]; int n; void clr() { n = 0; '+' '.join(f'v[{i}] = 0;' for i in range(15))+' } };\nstruct Rec { {{int a, b, c, d, e, f, g;||Any a, b, c, d, e, f, g;}} S s; };\n'+L('M_','0 void* heap','32 Rec* recs','40 int cur'),V1,'{{if (!M->heap) return 0; if (!fn_0037a39c(M->heap, 0)) return 0; @ return 1;||if (M->heap) { if (fn_0037a39c(M->heap, 0)) { @ return 1; } } return 0;}}'.replace('@',' '.join(f'int x{i} = IV(a++);' for i in range(6))+' Rec* r = &M->recs[M->cur]; '+' '.join(f'*(int*)&r->{"abcdef"[i]} = x{i};' for i in range(6))+' *(int*)&r->g = 0; r->s.clr();'))
MS='struct Msg { u32 a; u32 b; int c; char p[6]; u8 v, x; char q[12]; };\nstruct M_;\nextern "C" void* fn_00275a00(void*);\n'
SS=st('002313b0','Value* a, int n','int').replace('ATT','noinline')+'static __attribute__((noinline)) void stub_00230230(Msg* m) { asm(""); }\n'
for nm,b in (('k','int k = 3; int v = 0; if (n != 3) { v = IV(a++); k = 4; } int z = stub_002313b0(a, n - k);'),('t','int k = 3; int v = 0; if (n > k) { v = IV(a++); k++; } int z = stub_002313b0(a, n - k);'),('v0','int v = 0; int k = 3; if (n != 3) { k = 4; v = IV(a++); } int z = stub_002313b0(a, n - k);')):
  print(nm,end=' '); go1(0x2326e4,HX+MS,V2,'if (n < 3) return 1; {{u32 x = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); u32 y = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0);||int k = 0; }} '.replace('||int k = 0; ','')+'int w = IV(a++); '+b+' Msg m; fn_00275a00(&m); m.a = x; m.b = y; m.c = z; m.x = w; m.v = v; stub_00230230(&m); return 0;',SS)
go(0x48fc7c,HE+'struct It { char p[20]; };\nstruct Rec { u16 n; It* list; u32 f : 1; u32 g : 31; int c; };\n'.replace('struct Rec','struct Rec')+L('M_','0 int k','100 void* heap','104 int n','108 int cur','112 Rec* recs'),V1,'if (!M->recs) return 0; if (!M->n) return 0; if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; int x = IV(a++); int y = IV(a++); int z = IV(a++); {{Rec* r = &M->recs[M->cur++];||int i = M->cur++; Rec* r = &M->recs[i];||Rec* r = &M->recs[M->cur]; M->cur++;}} {{r->f = x != 0; r->c = y; r->n = z;||r->c = y; r->f = x != 0; r->n = z;}} {{u32 s = r->n * sizeof(It); if (r->n) { r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); } else r->list = 0;||if (r->n) { u32 s = r->n * sizeof(It); r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); } else r->list = 0;}} M->k = 0; return 1;')
