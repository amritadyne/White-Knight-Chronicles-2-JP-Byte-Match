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
D5=L('Rec','0 int a','4 int b','8 u16 c','10 u16 f','12 u16 e','14 bool h','16 int g','20 int d','24 int i',size=28)+L('M_','320 void* heap','324 int n','328 int cur','332 Rec* recs')
go(0x475e10,D5,V1,HG+'{{'+'||'.join(' '.join('r->%s = 0;'%c for c in o) for o in itertools.permutations('gdefhi'))+'}} return 1;')
S4=L('Rec','4 int s')+L('M_','0 int state')
T='struct Rec { u8 a, b, c; };\nstruct Set { int id; u16 w, h; Rec* recs; };\n'
D=T+'struct G_ { u16 k; char p[58]; Set sets[7]; char q[8]; %s cur; };\nextern G_ GG;\nstruct M_ { int z; };\n'
for ty in ('u16','short'):
 for k,e in (('int','GG.sets[(int)GG.cur]'),('u32','GG.sets[(u32)GG.cur]'),('u16','GG.sets[(u16)GG.cur]'),('ptr','(*(GG.sets + GG.cur))'),('amp','(*(&GG.sets[0] + GG.cur))'),('addr','(*(Set*)((char*)&GG.sets[0] + GG.cur * 12))'),('ll','GG.sets[(long long)GG.cur]')):
  print(ty,k,end=' '); go1(0x7e9580,D%ty,V1,('X.recs[GG.k].a = IV(a++); X.recs[GG.k].b = IV(a++); X.recs[GG.k].c = IV(a); GG.k++; return 0;').replace('X.',e+'.'))
