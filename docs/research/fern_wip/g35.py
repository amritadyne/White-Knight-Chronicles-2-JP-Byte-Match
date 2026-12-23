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
B=V['v']
for p,c in (('void* a_','Value* a = (Value*)a_; '),('int a_','Value* a = (Value*)a_; '),('u32 a_','Value* a = (Value*)a_; ')):
  print(p,end=' '); go1(0x4855cc,H+ty,p,c+V['late'])
  print(p,end=' '); go1(0x4855cc,H+ty,p,V['late'].replace('int x',c+'int x'))
# member function of manager / inline body
print('inl',end=' '); go1(0x4855cc,H+ty+'static inline int body(M_* m, Value* a) { '+V['late'].replace('M->','m->').replace('IV','fn_00041b4c')+' }\n',V1,'return body(M, a);')
print('inl2',end=' '); go1(0x4855cc,H+ty+'static inline bool add(M_* m, int x, int y, char* s) { Rec* r = &m->recs[m->cur]; r->a = x; r->b = y; r->c = fn_0003f3ec(s, s); r->d = 0; m->cur++; return true; }\n',V1,G+I+'add(M, x, y, s); return 1;')
print('inl3',end=' '); go1(0x4855cc,H+ty+'static inline Rec* add(M_* m) { if (!m->recs) return 0; if (!m->n) return 0; if (m->cur >= m->n) return 0; return &m->recs[m->cur]; }\n',V1,'if (!M->ok) return 0; if (!add(M)) return 0; '+I+S_+'return 1;')
print('inl4',end=' '); go1(0x4855cc,H+ty+'static inline bool full(M_* m) { return m->cur >= m->n; }\n',V1,'if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; if (full(M)) return 0; '+I+S_+'return 1;')
print('inl5',end=' '); go1(0x4855cc,H+ty+'static inline int read(Value* a, int* x, int* y, char** s) { *x = fn_00041b4c(a++); *y = fn_00041b4c(a++); *s = fn_00041bd0(a++); return 1; }\n',V1,G+'int x, y; char* s; read(a, &x, &y, &s); '+S_+'return 1;')
print('goto',end=' '); go1(0x4855cc,H+ty,V1,V['late'].replace('return 0;','goto fail;')+' fail: return 0;')
print('ret0',end=' '); go1(0x4855cc,H+ty,V1,'int ret = 0; '+V['late'].replace('return 0;','return ret;'))
print('ret1',end=' '); go1(0x4855cc,H+ty,V1,'int ret = 0; '+V['late'].replace('return 0;','goto out;').replace('return 1;','ret = 1; out: return ret;').replace('int x = ','int x, y; char* s; Rec* r; x = ').replace('int y =','y =').replace('char* s = fn','s = fn').replace('Rec* r = &','r = &'))
