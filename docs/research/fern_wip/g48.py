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
IT='struct It { int a, b, c, d; u8 e, f; };\n'
BD='r->list[r->k].d = 0; r->list[r->k].a = 0; r->list[r->k].b = 0; r->list[r->k].c = 0; '
RR=L('Sub','48 void* q','52 u16 m','54 u16 j','56 u16 n','58 u16 k','60 It* list',size=80)+'struct Rec { char p[12]; u16 n, k; Sub* list; };\n'+L('M_','4 void* ok','12 int cur','16 Rec* recs')
IS='struct Is { char p[8]; u8 a, b, c; char q[5]; };\n'
BD2='It* p = &r->list[r->k]; {{p->a = 0; p->b = 0; p->c = 0; p->d = 0;||p->d = 0; p->a = 0; p->b = 0; p->c = 0;}} p->a = IV(a++); {{if (n < 2) p->f = 0; else p->f = IV(a++);||p->f = n < 2 ? 0 : IV(a++);||if (n > 1) p->setf(IV(a++)); else p->setf(0);||if (n > 1) { p->f = IV(a++); r->k++; return 1; } p->f = 0;}} r->k++; return 1;'
IT=IT.replace('u8 e, f;','u8 e; {{u8||bool||char}} f; void setf(int x) { f = x; }')
X_='Rec* o = &M->recs[M->cur]; if (!o->list) return 0; if (!o->n) return 0; Sub* r = &o->list[o->k]; if (!r->list) return 0; if (!r->n) return 0; '
IT='struct It { int a, b, c, d; u8 e, f; };\n'
Z='It* p = &r->list[r->k]; p->a = 0; p->b = 0; p->c = 0; p->d = 0; '
Z2='It* p = &r->list[r->k]; p->d = 0; p->a = 0; p->b = 0; p->c = 0; '
for n,b in (('ifelse','if (n > 1) p->f = IV(a++); else p->f = 0;'),('lt','if (n < 2) p->f = 0; else p->f = IV(a++);'),('tern','p->f = n > 1 ? IV(a++) : 0;'),('ternu8','p->f = n > 1 ? (u8)IV(a++) : (u8)0;'),('v','u8 k = 0; if (n > 1) k = IV(a++); p->f = k;'),('vi','int k = 0; if (n > 1) k = IV(a++); p->f = k;')):
  for zn,z in (('z',Z),('z2',Z2)):
    print(n,zn,end=' ');go1(0x43433c,IT+RR,V2,X_+z+'p->a = IV(a++); '+b+' r->k++; return 1;')
go1(0x43433c,IT+RR,V2,X_+Z+'p->a = IV(a++); if (n > 1) p->f = IV(a++); else p->f = 0; r->k++; return 1;')
