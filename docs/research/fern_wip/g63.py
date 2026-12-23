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
B='Rec* r = &M->recs[M->cur]; r->a = IV(a++); r->c = IV(a++); r->b = IV(a++); r->d = IV(a++); r->f = IV(a++) != 0; char* s = fn_00041bd0(a++); r->t = 0; if (s) r->t = fn_0003f3ec(s, s); r->n = fn_00041bd0(a++); M->cur++; '
go(0x45c43c,TAB+'struct Rec { char* n; int t; int a, b; u16 c, d; u32 f : 1, g : 31; };\n'+L('M_','0 {{int||void*}} ok','4 Rec* recs','10 u16 cur'),V1,'{{int ret = 0; if (M->ok) { '+B+'ret = 1; } return ret;||if (M->ok) { '+B+'return 1; } return 0;||if (!M->ok) return 0; '+B+'return 1;}}')
go(0x43c92c,TAB+'struct Rec { u8 a, b; {{u8||bool}} c; int d; int e; {{void set(u8 v) { c = v != 0; }||void set(long long v) { c = v != 0; }||void set(unsigned long long v) { c = v != 0; }||void set(bool v) { c = v; }}} };\n'.replace('}}} };','} }} };')+L('M_','48 Rec* recs','56 int cur'),V2,'Rec* r = &M->recs[M->cur]; r->a = IV(a++); r->b = IV(a++); r->d = IV(a++); r->e = 0; {{if (n > 3) r->set((u8)IV(a++)); else r->c = 0;||if (n > 3) { u8 t = IV(a++); r->set(t); } else r->set(0);||r->set(n > 3 ? (u8)IV(a++) : 0);||u8 t = 0; if (n > 3) t = IV(a++); r->set(t);||if (n > 3) r->c = (long long)(u8)IV(a++) != 0; else r->c = 0;||if (n > 3) r->c = (unsigned long long)(u8)IV(a++) > 0; else r->c = 0;}} if (n > 4) { char* s = fn_00041bd0(a); if (s) r->e = fn_0003f3ec(s, s); } stub_0043b948(M); return 1;',st('0043b948','M_* m','void'))
