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
HB='if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; '
def ls(a,o):
  go(a,HE+U+L('Rec',f'{o} {{{{int||u32}}}} n',f'{o+4} int* list',size=128)+L('M_','232 void* heap','236 int n','240 int cur','244 Rec* recs'),V2,HB+'Rec* r = &M->recs[M->cur - 1]; r->n = n; if (n) { {{r->list = (int*)fn_00031c3c(h, n * 4, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, n * 4);||u32 s = n * 4; r->list = (int*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s);}} {{int* p = r->list; for (int i = 0; i != n; i++) { *p = IV(a++); p++; }||u32 m = n; int* p = r->list; for (u32 i = 0; i != m; i++) { *p = IV(a++); p++; }||for (int i = 0; i != n; i++) r->list[i] = IV(a++); }} } else r->list = 0; return 1;')
for a,o in ((0x477b70,28),(0x477cf4,20),(0x477e78,8)): ls(a,o)
go(0x44d084,HE+'struct It { char p[12]; };\n'+L('M_','1308 void* heap','1324 void* ok','1328 int n','1332 int cur','1336 It* recs'),V1,'if (!M->ok) return 0; if (M->n and M->recs) return 1; M->n = IV(a); M->cur = 0; M->n = 64; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; if (M->n) { u32 s = M->n * sizeof(It); M->recs = (It*)get(h, s); if (s) { if (!M->recs) return 0; fn_00bc2f30(M->recs, 0, s); } } else M->recs = 0; return 1;')
