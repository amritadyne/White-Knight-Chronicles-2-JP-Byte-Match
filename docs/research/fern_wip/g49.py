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
IT="struct It { int a, b, c, d; u8 e, f; };\n"
RR=L('Sub','48 void* q','52 u16 m','54 u16 j','56 u16 n','58 u16 k','60 It* list',size=80)+'struct Rec { char p[12]; u16 n, k; Sub* list; };\n'+L('M_','4 void* ok','12 int cur','16 Rec* recs')
C0='fn_00bc2f30'
IT='struct It { int a, b, c, d; u8 e, f; };\n'
RR=L('Sub','48 void* q','52 u16 m','54 u16 j','56 u16 n','58 u16 k','60 It* list',size=80)+'struct Rec { char p[12]; u16 n, k; Sub* list; };\n'+L('M_','4 void* ok','12 int cur','16 Rec* recs')
IT=IT.replace('u8 e, f;','u8 e; {{u8||bool||char}} f; void setf(int x) { f = x; }')
go(0x495dd4,HE+'struct It24 { char p[24]; };\n'+L('M_','12 void* heap','16 It24* list','20 {{int||u32}} n','24 int cur'),V1,'M->list = 0; M->n = 0; M->cur = 0; if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; {{int||u32}} n = IV(a); {{u32 s = n * 24; if (n) { M->list = (It24*)fn_00031c3c(h, s, 16, 0); M->n = n; M->cur = 0; fn_00bc2f30(M->list, 0, s); }||if (!n) return 1; M->list = (It24*)fn_00031c3c(h, n * sizeof(It24), 16, 0); M->n = n; M->cur = 0; fn_00bc2f30(M->list, 0, sizeof(It24) * n);||if (n) { u32 s = n * 24; It24* p = (It24*)fn_00031c3c(h, s, 16, 0); M->list = p; M->n = n; M->cur = 0; fn_00bc2f30(M->list, 0, s); }||if (n) { u32 s = n * 24; M->list = (It24*)get(h, s); M->n = n; M->cur = 0; fn_00bc2f30(M->list, 0, s); }||if (n > 0) { u32 s = n * 24; M->list = (It24*)get(h, s); M->n = n; M->cur = 0; fn_00bc2f30(M->list, 0, s); } }} return 1;')
go(0x4b2218,HE+'struct It148 { char p[148]; };\n'+L('Rec','28 u16 n','32 It148* list',size=36)+L('M_','0 int k','8 void* heap','12 int n','16 int cur','20 Rec* recs'),V1,'if (M->recs && M->n && M->heap) { void* h = fn_0037a39c(M->heap, 0); if (h) { Rec* r = &M->recs[M->cur]; {{int||u32}} n = IV(a); if (n) { r->n = n; {{u32 s = n * 148; r->list = (It148*)get(h, s); if (r->list) fn_00bc2f30(r->list, 0, s);||u32 s = n * 148; It148* p = (It148*)get(h, s); r->list = p; if (p) fn_00bc2f30(p, 0, s);||u32 s = n * 148; r->list = (It148*)get(h, s); if (r->list and s) fn_00bc2f30(r->list, 0, s);||u32 s = n * 148; r->list = (It148*)get(h, s); if (s and r->list) fn_00bc2f30(r->list, 0, s);}} M->k = 0; return 1; } } } return 0;')
