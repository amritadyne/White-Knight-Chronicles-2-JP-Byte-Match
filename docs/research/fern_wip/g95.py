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
SW='switch (M->state) { case 6: d = &r->q; break; case 7: d = &r->p1; break; }'
go(0x460e3c,U+'struct V8 { Any v[8]; };\nstruct Rec { char p[60]; union { V8 p1; struct { char k[24]; V8 q; }; }; };\n'+L('M_','0 int state'),V1,'Rec* r = stub_0045e7bc(M); if (!r) return 0; '+' '.join(f'int x{i} = IV(a++);' for i in range(8))+' V8* d = 0; '+SW+' if (d) { {{'+' '.join(f'd->v[{i}].i = x{i};' for i in range(8))+'||'+' '.join(f'd->v[{i}].i = x{i};' for i in [7]+list(range(7)))+'}} } return 1;',st('0045e7bc','M_* m','Rec*'))
go(0x4a21d0,U+'struct Rec { Any a, b, c, d; Any e; int x[3]; {{Any f;||u16 f; u16 g;}} };\n'.replace('{{Any f;||u16 f; u16 g;}}','u16 f; u16 g;')+L('M_','0 int state'),V2,'if (!stub_0049d30c(M)) return 0; int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); int v = 0; if (n > 4) v = IV(a++); int u = 0; if (n > 5) u = IV(a++); Rec* r = &stub_0049d654(M)[stub_0049d5d4(M)]; {{r->b.i = y; r->e.i = u; r->a.i = x; r->f = z; r->c.i = w; r->d.i = v;||r->a.i = x; r->b.i = y; r->c.i = w; r->d.i = v; r->e.i = u; r->f = z;||r->a.i = x; r->b.i = y; r->f = z; r->c.i = w; r->d.i = v; r->e.i = u;}} return 1;',st('0049d30c','M_* m','bool')+st('0049d654','M_* m','Rec*')+st('0049d5d4','M_* m','int'))
