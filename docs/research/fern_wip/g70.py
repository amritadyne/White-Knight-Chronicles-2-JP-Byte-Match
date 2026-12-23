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
SZ['It']=12
OB='struct It { u16 k, v; u32 id; int z; };\n'+L('Obj','12 u8 c','62 u8 n','80 int on','2196 It v[48]','7928 u8 on2')+L('M_','64 Obj* o')
BD='if (!o->c) return 1; if (o->n >= 48) return 1; It* p = &o->v[o->n]; p->k = KK; p->id = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); p->v = 0; if (n > 1) p->v = fn_00041b94(a) * 65535.0f; o->n++; return 0;'
for a,k in ((0x1ee6c8,12),(0x1ee840,13)):
  go(a,HX+FL+OB,V2,('Obj* o = M->o; if (!o) return 1; {{if (!o->on and !o->on2) return 1; BB||if (o->on or o->on2) { BB } return 1;}}').replace('BB',BD).replace('KK',str(k)))
NT='if (M->recs) { if (M->ok) { void* h = fn_0037a39c(M->heap, 0); if (h) { BB return 1; } } } return 0;'
go(0x4773f0,HE+U+'struct S8 { char p[8]; };\nstruct It { int a, b, c; S8* list; };\nstruct Rec { int a; int n; It* list; };\n'+L('M_','252 int ok','268 void* heap','272 int n','276 int cur','280 Rec* recs'),V1,NT.replace('BB','Rec* r = &M->recs[M->cur - 1]; It* p = &r->list[r->n]; p->a = IV(&a[0]); p->b = IV(&a[2]); u32 n = IV(&a[3]); p->c = 0; {{u32 s = n * 8; if (n) { p->list = (S8*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p->list, 0, s); } else p->list = 0;||u32 s = n * sizeof(S8); if (s) { p->list = (S8*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p->list, 0, s); } else p->list = 0;||p->list = n ? (S8*)get(h, n * 8) : 0; if (n) fn_00bc2f30(p->list, 0, n * 8);||p->list = 0; if (n) { u32 s = n * 8; p->list = (S8*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p->list, 0, s); }}} r->n++;').replace('s); }}} r','s); } }} r'))
for z in ('int z = 0; int x = IV(a++); int y = IV(a++); if (n > 2) z = IV(a++); ','int z = 0; int x = IV(a++); int y = IV(a++); if (n > 2) { z = IV(a++); } '):
 for w in ('u8 w = n > 3 ? IV(a) != 0 : 0;','bool w = n > 3 ? IV(a) != 0 : 0;','int w = n > 3 ? IV(a) != 0 : 0;','bool w = n > 3 and IV(a) != 0;','bool w = 0; if (n > 3) w = IV(a) != 0;','bool w = 0; if (n > 3) w = bool(IV(a));','bool w; if (n <= 3) w = 0; else w = IV(a) != 0;','int w = 0; if (n > 3) { bool q = IV(a); w = q; }'):
  for o in ('r->a = x; r->d = y; r->b = z; r->c = w;','r->a = x; r->b = z; r->d = y; r->c = w;'):
    print(w,o[10:14],end=' '); go1(0x45cfc0,'struct Rec { u8 a, b, c; int d; };\n'+L('M_','0 int ok','4 Rec* recs','8 int n','12 int cur'),V2,'if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; Rec* r = &M->recs[M->cur]; '+z+w+' '+o+' M->cur++; return 1;')
