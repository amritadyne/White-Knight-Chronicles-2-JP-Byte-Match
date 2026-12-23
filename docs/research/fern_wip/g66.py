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
X4=((0x476d84,320,12,20,24),(0x476efc,320,10,16,40),(0x478618,128,12,20,24),(0x478790,128,10,16,40))
def f4(a,o,m,l,sz,b):
  R=L('Rec',f'{m} u16 n',f'{l} It* list',size=28)
  MM=L('M_',f'{o} void* heap',f'{o+4} int n',f'{o+8} int cur',f'{o+12} Rec* recs')
  go(a,HE+IQ%(sz-4)+R+MM,V2,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; {{Rec* r = &M->recs[M->cur]; void* h = fn_0037a39c(M->heap, 0);||Rec* l = M->recs; int k = M->cur; void* h = fn_0037a39c(M->heap, 0); Rec* r = &l[k];}} if (!h) return 0; r->n = 0; r->list = 0; u32 s = n * sizeof(It); if (s) { r->list = (It*)fn_00031c3c(h, s, 16, 0); if (r->list) { fn_00bc2f30(r->list, 0, s); r->n = n; '+b+' } } return 1;')
LP='{{for (int i = 0; i != n; i++, a++) r->list[i].id = IV(a);||It* p = r->list; for (int i = 0; i != n; i++) { p->id = IV(a); a++; p++; }||It* p = r->list; for (int i = 0; i != n; i++) { int v = IV(a); a = a + 1; p->id = v; p++; }||for (int i = 0; i != n; i++) r->list[i].id = IV(&a[i]);||It* p = r->list; for (int i = 0; n != i; i++, a++, p++) p->id = IV(a);||u32 m = n; It* p = r->list; for (u32 i = 0; i != m; i++, a++, p++) p->id = IV(a);||u32 m = n; It* p = r->list; for (u32 i = 0; i != m; i++) { p->id = IV(a++); p++; }}}'.replace('p++; }}}','p++; } }}')
B1='u32 m = n; It* p = r->list; for (u32 i = 0; i != m; i++) { p->id = IV(a++); p++; }'
for x in X4[1:]: f4(*x,B1)
