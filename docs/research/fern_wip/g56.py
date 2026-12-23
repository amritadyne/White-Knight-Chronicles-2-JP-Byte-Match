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
R='struct Rec { int a, b; void* c; bool d; };\n'
G='if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; if (M->cur >= M->n) return 0; '
ty=TAB.replace('int fn','void* fn')+R+L('M_','384 void* ok','400 Rec* recs','404 u32 n','408 u32 cur')
S_='Rec* r = &M->recs[M->cur]; r->a = x; r->b = y; r->c = fn_0003f3ec(s, s); r->d = 0; M->cur++; '
I='int x = IV(a++); int y = IV(a++); char* s = fn_00041bd0(a); '
N='if (M->ok && M->recs && M->n && M->cur < M->n) { '
V={'v':'Value* v = a; '+G+I.replace('(a','(v')+S_+'return 1;',
'vafter':G+'Value* v = a; '+I.replace('(a','(v')+S_+'return 1;',
'ret':'int ret = 0; Value* v = a; '+N+I.replace('(a','(v')+S_+'ret = 1; } return ret;',
'pre':G+'int x = IV(a); int y = IV(++a); char* s = fn_00041bd0(++a); '+S_+'return 1;',
'pre2':G+'int x = IV(a); a++; int y = IV(a); a++; char* s = fn_00041bd0(a); '+S_+'return 1;',
'idx':G+'int i = 0; int x = IV(&a[i++]); int y = IV(&a[i++]); char* s = fn_00041bd0(&a[i++]); '+S_+'return 1;',
'cur':G+'Value* b = a + 1; int x = IV(a); int y = IV(b); char* s = fn_00041bd0(b + 1); '+S_+'return 1;',
'curpre':'Value* b = a + 1; '+G+'int x = IV(a); int y = IV(b); char* s = fn_00041bd0(b + 1); '+S_+'return 1;',
'late':G+'int x = IV(a++); int y = IV(a++); char* s = fn_00041bd0(a++); '+S_+'return 1;',
'rd':G+'int x = RD(a); int y = RD(a); char* s = RS(a); '+S_+'return 1;',
'rdp':G+'int x = RP(&a); int y = RP(&a); char* s = RSP(&a); '+S_+'return 1;',
'cls':G+'Rd q; q.p = a; int x = q.i(); int y = q.i(); char* s = q.s(); '+S_+'return 1;',
'cls0':'Rd q; q.p = a; '+G+'int x = q.i(); int y = q.i(); char* s = q.s(); '+S_+'return 1;',
}
H='extern "C" { int fn_00041b4c(Value*); char* fn_00041bd0(Value*); }\nstatic inline int RD(Value*& p) { return fn_00041b4c(p++); }\nstatic inline char* RS(Value*& p) { return fn_00041bd0(p++); }\nstatic inline int RP(Value** p) { Value* q = *p; *p = q + 1; return fn_00041b4c(q); }\nstatic inline char* RSP(Value** p) { Value* q = *p; *p = q + 1; return fn_00041bd0(q); }\nstruct Rd { Value* p; int i() { return fn_00041b4c(p++); } char* s() { return fn_00041bd0(p++); } };\n'
ty=ty+'extern M_* M;\n'
B=G+'int x = fn_00041b4c(a++); int y = fn_00041b4c(a++); char* s = fn_00041bd0(a++); '+S_+'return 1;'
B2='if (M->ok) { if (M->recs) { if (M->n) { if (M->cur < M->n) { int x = fn_00041b4c(a++); int y = fn_00041b4c(a++); char* s = fn_00041bd0(a++); '+S_+'return 1; } } } } return 0;'
for t in ('int','bool','long long','u32','short','u8'):
  print(t,end=' '); go1(0x4855cc,H+ty+f'static inline {t} body(Value* a) {{ {B} }}\n',V1,'return body(a);')
  print(t,'nest',end=' '); go1(0x4855cc,H+ty+f'static inline {t} body(Value* a) {{ {B2} }}\n',V1,'return body(a);')
print('if',end=' '); go1(0x4855cc,H+ty+f'static inline bool body(Value* a) {{ {B} }}\n',V1,'if (body(a)) return 1; return 0;')
print('nest',end=' '); go1(0x4855cc,H+ty,V1,B2)
print('and',end=' '); go1(0x4855cc,H+ty,V1,'if (M->ok && M->recs && M->n && M->cur < M->n) { int x = fn_00041b4c(a++); int y = fn_00041b4c(a++); char* s = fn_00041bd0(a++); '+S_+'return 1; } else return 0;')
print('enum',end=' '); go1(0x4855cc,H+ty+'enum R { NG, OK };\n',V1,B.replace('return 0','return NG').replace('return 1','return OK'))
print('add',end=' '); go1(0x4855cc,H+ty+'static inline Rec* get() { if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; if (M->cur >= M->n) return 0; return &M->recs[M->cur]; }\n',V1,'if (!get()) return 0; int x = fn_00041b4c(a++); int y = fn_00041b4c(a++); char* s = fn_00041bd0(a++); '+S_+'return 1;')
print('chk',end=' '); go1(0x4855cc,H+ty+'static inline bool ok() { if (!M->ok) return false; if (!M->recs) return false; if (!M->n) return false; return M->cur < M->n; }\n',V1,'if (!ok()) return 0; int x = fn_00041b4c(a++); int y = fn_00041b4c(a++); char* s = fn_00041bd0(a++); '+S_+'return 1;')
print('extra',end=' '); go1(0x4855cc,H+ty,V1,'int ret = 0; '+B.replace('return 0;','return ret;').replace('return 1;','ret = 1; return ret;'))
