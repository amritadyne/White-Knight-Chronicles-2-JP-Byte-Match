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
B1='Rec* r = &M->recs[M->cur]; int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); int u = IV(a++); {{r->a = x; r->b = y; r->c.i = z; r->d = w; r->e = u;||r->c.i = z; r->a = x; r->b = y; r->d = w; r->e = u;}} M->cur++;'
NT='if (M->recs) { if (M->n) { if (M->ok) { if (fn_0037a3c4(M->heap, 1)) { BB return 1; } } } } return 0;'
go(0x4b26ec,HE+U+'struct Rec { int a, b; Any c; int d; u16 e; };\n'+L('M_','8 void* heap','24 void* ok','28 int n','32 int cur','36 Rec* recs'),V1,NT.replace('BB',B1))
for zt in ('int','u8','bool'):
 for wt in ('int','bool','u8'):
  for k,b in (('a','ZT z = 0; WT w = 0; if (n > 2) z = IV(a++); if (n > 3) w = IV(a++) != 0;'),('b','ZT z = 0; if (n > 2) z = IV(a++); WT w = 0; if (n > 3) w = IV(a++) != 0;'),('c','ZT z = n > 2 ? IV(a++) : 0; WT w = n > 3 ? IV(a++) != 0 : 0;')):
   for o in ('r->a = x; r->d = y; r->b = z; r->c = w;','r->a = x; r->b = z; r->c = w; r->d = y;'):
    print(zt,wt,k,o[10:14],end=' '); go1(0x45cfc0,'struct Rec { u8 a, b, c; int d; };\n'+L('M_','0 int ok','4 Rec* recs','8 int n','12 int cur'),V2,'if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; Rec* r = &M->recs[M->cur]; int x = IV(a++); int y = IV(a++); '+b.replace('ZT',zt).replace('WT',wt)+' '+o+' M->cur++; return 1;')
