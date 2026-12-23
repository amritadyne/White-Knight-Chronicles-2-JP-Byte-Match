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
import itertools
HG='if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; if (!fn_0037a39c(M->heap, 0)) return 0; int x = IV(a++); int y = IV(a++); int z = IV(a); Rec* r = &M->recs[M->cur]; r->a = x; r->b = y; r->c = z; '
D5=L('Rec','0 int a','4 int b','8 u16 c','10 u16 f','12 u16 e','14 u8 h','16 int g','20 int d','24 int i',size=28)+L('M_','320 void* heap','324 int n','328 int cur','332 Rec* recs')
go(0x475e10,D5,V1,HG+'{{'+'||'.join(' '.join('r->%s = 0;'%c for c in o) for o in itertools.permutations('gdefhi'))+'}} return 1;')
S4=L('Rec','4 int s')+L('M_','0 int state')
go(0x460038,'struct P2 { u16 a, b; {{||void set(int x, int y) { a = x; b = y; }}} };\nunion U1 { char c; };\nstruct Q2 { u8 a, b; };\nstruct Q3 { char a; bool b; };\nstruct Q4 { {{bool a; u8 b;||bool a; char b;||U1 a; U1 b;||char a, b;}} };\n'.replace('{{||void set(int x, int y) { a = x; b = y; }}}','')+S4,V1,'Rec* r = stub_0045e6f8(M); if (!r) return 0; int x = IV(a++); int y = IV(a++); int z = IV(a); P2* p = 0; Q4* q = 0; switch (M->state) { case 11: p = (P2*)((char*)r + 56); q = (Q4*)((char*)r + 76); break; case 14: p = (P2*)((char*)r + 62); q = (Q4*)((char*)r + 86); break; } if (p) { p->a = x; p->b = y; } if (q) { {{*(char*)&q->a = 0; *(char*)&q->b = z;||*(char*)&q->b = z; *(char*)&q->a = 0;||*(u16*)q = (u8)z;||*(u8*)&q->b = z; *(u8*)&q->a = 0;}} } return 1;',st('0045e6f8','M_* m','Rec*'))
for s,f in ((64,'u16 w, h; Rec* recs; int id;'),(68,'Rec* recs; int id; u16 w, h;'),(60,'int id; Rec* recs; int z;'),(56,'int z; int id; u16 w, h; Rec* recs;')):
  print(s,end=' '); go1(0x7e9580,'struct Rec { u8 a, b, c; };\nstruct Set { %s };\nstruct G_ { u16 k; char p[%d]; Set sets[%d]; char q[%d]; u16 cur; };\nextern G_ GG;\nstruct M_ { int z; };\n'%(f,s-2,6,152-s-6*(16 if s==56 else 12)) if s!=56 else 'struct Rec { u8 a, b, c; };\nstruct Set { int id; u16 w, h; Rec* recs; };\nstruct G_ { u16 k; char p[58]; Set sets[1]; char q[80]; u16 cur; };\nextern G_ GG;\nstruct M_ { int z; };\n',V1,bd.replace('G.','GG.') if 0 else 'GG.sets[GG.cur].recs[GG.k].a = IV(a++); GG.sets[GG.cur].recs[GG.k].b = IV(a++); GG.sets[GG.cur].recs[GG.k].c = IV(a); GG.k++; return 0;')
B8=HE+F3+'struct Rec { int a; u32 b; };\n'+L('M_','0 void* heap','28 Rec* recs','32 int n','36 int cur')
W='Rec* r = &M->recs[M->cur]; int x = IV(a++); char* s = fn_00041bd0(a); r->a = x; r->b = fn_000343e0(h, s, 0, 0, 0); M->cur++; '
go(0x42faf8,B8,V1,'void* h; {{if (M->heap && M->recs && M->n && (h = fn_0037a3c4(M->heap, 1))) { '+W+' return 1; } return 0;||int ret = 0; if (M->heap && M->recs && M->n && (h = fn_0037a3c4(M->heap, 1))) { '+W+' ret = 1; } return ret;||void* p = M->heap; if (!p) return 0; if (!M->recs) return 0; if (!M->n) return 0; h = fn_0037a3c4(p, 1); if (!h) return 0; '+W+'return 1;||if (!M->heap or !M->recs or !M->n or !(h = fn_0037a3c4(M->heap, 1))) return 0; '+W+'return 1;}}')
