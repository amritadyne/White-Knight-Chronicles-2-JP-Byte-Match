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
MS='struct Msg { u32 a; u32 b; int c; char p[6]; u8 v, x; char q[12]; };\nstruct M_;\nextern "C" void* fn_00275a00(void*);\n'
SS=st('002313b0','Value* a, int n','int').replace('ATT','noinline')+'static __attribute__((noinline)) void stub_00230230(Msg* m) { asm(""); }\n'
SA=''
HD='extern "C" { int fn_00041b4c(Value*); char* fn_00041bd0(Value*); float fn_00041b94(Value*); void* fn_0037a39c(void*, int); void* fn_00031c3c(void*, u32, int, int); void* fn_00bc2f30(void*, int, u32); }\n'
SZ['vec']=16
go(0x1e4ae0,HD+'struct V3 { float x, y, z, w; };\nstruct Q { char p[192]; {{vec v;||V3 v;}} };\nstruct O { Q* q; };\nstruct W_ { char p[32]; float x, y, z; u32 f; };\n'+L('M_','40 O* o','60 W_* w').replace('char p1[0];',''),V2,'if (n == 1 || n == 3) { float x = (a->type == 2 ? fn_00041b94(a++) : (float)fn_00041b4c(a++)); float y = x; float z = x; if (n > 1) { y = (a->type == 2 ? fn_00041b94(a++) : (float)fn_00041b4c(a++)); z = (a->type == 2 ? fn_00041b94(a++) : (float)fn_00041b4c(a++)); } if (M->o and M->o->q) { V3 v; v.x = x; v.y = y; v.z = z; M->o->q->v = *(typeof(M->o->q->v)*)&v; } W_* w = M->w; w->x = x; w->y = y; w->z = z; w->f |= 0x80000000; return 0; } return 1;'.replace('||','or'))
go(0x1e4ae0,HD+'struct V3 { float x, y, z, w; };\nstruct Q { char p[192]; {{vec v;||V3 v;}} };\nstruct O { Q* q; };\nstruct W_ { char p[32]; float x, y, z; u32 f; };\n'+L('M_','40 O* o','60 W_* w').replace('char p1[0];',''),V2,'if (n == 1 || n == 3) { float x = (a->type == 2 ? fn_00041b94(a++) : (float)fn_00041b4c(a++)); float z = x; float y = x; if (n > 1) { y = (a->type == 2 ? fn_00041b94(a++) : (float)fn_00041b4c(a++)); z = (a->type == 2 ? fn_00041b94(a++) : (float)fn_00041b4c(a++)); } if (M->o and M->o->q) { V3 v; v.x = x; v.y = y; v.z = z; M->o->q->v = *(typeof(M->o->q->v)*)&v; } W_* w = M->w; w->x = x; w->y = y; w->z = z; w->f |= 0x80000000; return 0; } return 1;'.replace('||','or'))
go(0x1e4ae0,HD+'struct V3 { float x, y, z, w; };\nstruct Q { char p[192]; {{vec v;||V3 v;}} };\nstruct O { Q* q; };\nstruct W_ { char p[32]; float x, y, z; u32 f; };\n'+L('M_','40 O* o','60 W_* w').replace('char p1[0];',''),V2,'if (n == 1 || n == 3) { float x, y, z; x = y = z = (a->type == 2 ? fn_00041b94(a++) : (float)fn_00041b4c(a++)); if (n > 1) { y = (a->type == 2 ? fn_00041b94(a++) : (float)fn_00041b4c(a++)); z = (a->type == 2 ? fn_00041b94(a++) : (float)fn_00041b4c(a++)); } if (M->o and M->o->q) { V3 v; v.x = x; v.y = y; v.z = z; M->o->q->v = *(typeof(M->o->q->v)*)&v; } W_* w = M->w; w->x = x; w->y = y; w->z = z; w->f |= 0x80000000; return 0; } return 1;'.replace('||','or'))
