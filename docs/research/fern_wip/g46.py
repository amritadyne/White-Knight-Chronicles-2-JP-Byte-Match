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
HE=HE+"extern \"C\" void* fn_00031c3c(void*, u32, int, int);\nstatic inline void* get(void* h, u32 s) { if (s == 0) return 0; return fn_00031c3c(h, s, 16, 0); }\n"
D2='extern "C" void* fn_00275a00(void*);\n'
D2='extern "C" void* fn_00275a00(void*);\n'
A5='{{int x = IV(a++);||}} '
OP5='if (n > %d) r->%s = IV(a++); '
# 437b68 / 437cb4
IT="struct It { int a, b, c, d; u8 e, f; };\n"
RR=L('Sub','48 void* q','52 u16 m','54 u16 j','56 u16 n','58 u16 k','60 It* list',size=80)+'struct Rec { char p[12]; u16 n, k; Sub* list; };\n'+L('M_','4 void* ok','12 int cur','16 Rec* recs')
go(0x434cb0,HE+'struct It20 { char p[20]; };\n'+IT+RR.replace('It* list','It20* list'),V1,'Rec* o = &M->recs[M->cur]; if (!o->list) return 0; if (!o->n) return 0; Sub* r = &o->list[o->k]; r->n = IV(a); r->k = 0; r->list = 0; void* h = fn_0037a39c(M->ok, 0); if (!h) return 0; if (!r->n) return 1; {{u32 s = r->n * sizeof(It20); if (s) { r->list = (It20*)fn_00031c3c(h, s, 16, 0); if (!r->list) return 0; fn_00bc2f30(r->list, 0, s); } else r->list = 0; return 1;||u32 s = r->n * 20; r->list = (It20*)fn_00031c3c(h, s, 16, 0); if (!r->list) return 0; fn_00bc2f30(r->list, 0, s); return 1;}}')
go(0x4b2218,HE+'struct It148 { char p[148]; };\n'+L('Rec','28 u16 n','32 It148* list',size=36)+L('M_','0 int k','8 void* heap','12 int n','16 int cur','20 Rec* recs'),V1,'if (!M->recs) return 0; if (!M->n) return 0; if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; Rec* r = &M->recs[M->cur]; {{int||u32}} n = IV(a); if (!n) return 0; r->n = n; {{u32 s = n * 148; r->list = (It148*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s);||u32 s = n * 148; It148* p = (It148*)fn_00031c3c(h, s, 16, 0); r->list = p; if (p) fn_00bc2f30(p, 0, s);||u32 s = n * 148; r->list = (It148*)fn_00031c3c(h, s, 16, 0); if (r->list and s) fn_00bc2f30(r->list, 0, s);}} M->k = 0; return 1;')
go(0x495dd4,HE+'struct It24 { char p[24]; };\n'+L('M_','12 void* heap','16 It24* list','20 int n','24 int cur'),V1,'M->list = 0; M->n = 0; M->cur = 0; if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; {{int||u32}} n = IV(a); if (n) { {{M->list = (It24*)fn_00031c3c(h, n * 24, 16, 0); M->n = n; M->cur = 0; fn_00bc2f30(M->list, 0, n * 24);||u32 s = n * 24; M->list = (It24*)fn_00031c3c(h, s, 16, 0); M->n = n; M->cur = 0; fn_00bc2f30(M->list, 0, s);}} } return 1;')
go(0x420fc8,HE+L('Rec','4 int a','8 int* list','12 int n',size=44)+L('M_','8 void* heap','12 Rec* recs','20 int cur','28 int k'),V1,'if (!stub_00420a80(M, 1)) return 0; void* h = fn_0037a39c(M->heap, 0); Rec* r = &M->recs[M->cur]; {{int||u32}} n = IV(a++); int* p = (int*)fn_00031c3c(h, n * 4, 16, 0); if (!p) return 0; fn_00bc2f30(p, 0, n * 4); {{r->n = n; r->list = p; r->a = IV(a);||r->list = p; r->n = n; r->a = IV(a);}} M->k = 0; return 1;',st('00420a80','M_* m, int k','bool'))
exec(open(os.environ['S']+'/g45x.py').read())
