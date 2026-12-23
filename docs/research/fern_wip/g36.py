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
GS='struct Rec { u8 a, b, c; };\nstruct Set { int id; u16 w, h; Rec* recs; };\n'
bd='{{G.sets[G.cur].recs[G.k].a = IV(a++); G.sets[G.cur].recs[G.k].b = IV(a++); G.sets[G.cur].recs[G.k].c = IV(a); G.k++;||Rec* r = &G.sets[G.cur].recs[G.k]; r->a = IV(a++); r = &G.sets[G.cur].recs[G.k]; r->b = IV(a++); r = &G.sets[G.cur].recs[G.k]; r->c = IV(a); G.k++;}} return 0;'
for n,d,g in (('ptr','struct G_ { u16 k; char p[58]; Set sets[7]; char q[8]; u16 cur; };\nextern G_ GG;\n','(*(G_*)&GG)'),
 ('nest','struct T_ { char p[56]; Set sets[7]; char q[8]; u16 cur; };\nstruct G_ { u16 k; u16 k2; T_ t; };\nextern G_ GG;\n',None),
 ('in','struct G_ { u16 k; char p[58]; Set sets[7]; char q[8]; u16 cur; Set& s() { return sets[cur]; } };\nextern G_ GG;\n','GG'),
 ('byte','struct G_ { u16 k; char p[150]; u16 cur; Rec* r() { return *(Rec**)((char*)this + cur * 12 + 68); } };\nextern G_ GG;\n','GG'),
 ('w12','struct Set2 { char p[60]; int id; u16 w, h; Rec* recs; };\nstruct G_ { u16 k; char p[150]; u16 cur; };\nextern G_ GG;\n','GG')):
  b=bd
  if n=='nest': b=b.replace('G.sets','GG.t.sets').replace('G.cur','GG.t.cur').replace('G.k','GG.k')
  else:
    if n=='in': b=b.replace('G.sets[G.cur]','G.s()')
    if n=='byte': b=b.replace('G.sets[G.cur].recs','G.r()')
    if n=='w12': b=b.replace('G.sets[G.cur].recs','((Set2*)((char*)&GG + GG.cur * 12))->recs')
    b=re.sub(r'\bG\.',g+'.',b)
  print(n,end=' '); go1(0x7e9580,GS+d+'struct M_ { int z; };\n',V1,b)
S4=L('Rec','4 int s')+L('M_','0 int state')
go(0x460038,'struct P2 { u16 a, b; };\nstruct Q2 { u8 a, b; };\n'+S4,V1,'Rec* r = stub_0045e6f8(M); if (!r) return 0; int x = IV(a++); int y = IV(a++); int z = IV(a); P2* p = 0; Q2* q = 0; switch (M->state) { case 11: p = (P2*)((char*)r + 56); q = (Q2*)((char*)r + 76); break; case 14: p = (P2*)((char*)r + 62); q = (Q2*)((char*)r + 86); break; } if (p) { p->a = x; p->b = y; } if (q) { q->a = 0; q->b = z; } return 1;',st('0045e6f8','M_* m','Rec*'))
go(0x46fb44,L('Obj','0 int a','4 int b','8 int c','12 u8 d','60 u8 e')+L('M_','0 Obj* o','28 {{u8||bool}} st'),V2,'if (!stub_0046f168()) return 0; if (n < 5) return 0; M_* m = M; {{m->o->a = IV(a++); m->o->b = IV(a++); m->o->c = IV(a++); m->o->d = IV(a++); m->o->e = IV(a++);||Obj* o = m->o; o->a = IV(a++); o = m->o; o->b = IV(a++); o = m->o; o->c = IV(a++); o = m->o; o->d = IV(a++); o = m->o; o->e = IV(a++);}} m->st = 0; return 1;',st('0046f168','','bool'))
B8=HE+F3+'struct Rec { int a; {{u32||void*}} b; };\n'+L('M_','0 void* heap','28 Rec* recs','32 int n','36 int cur')
W='int x = IV(a++); char* s = fn_00041bd0(a); r->a = x; r->b = {{fn||*(void**)&}}'
W='int x = IV(a++); char* s = fn_00041bd0(a); r->a = x; r->b = fn_000343e0(h, s, 0, 0, 0); M->cur++; '
B8=B8.replace('{{u32||void*}}','u32')
go(0x42faf8,B8,V1,'{{int ret = 0; if (M->heap && M->recs && M->n) { void* h = fn_0037a3c4(M->heap, 1); if (h) { Rec* r = &M->recs[M->cur]; '+W+' ret = 1; } } return ret;||if (M->heap && M->recs && M->n) { void* h = fn_0037a3c4(M->heap, 1); if (h) { Rec* r = &M->recs[M->cur]; '+W+' return 1; } } return 0;||if (!M->heap or !M->recs or !M->n) return 0; void* h = fn_0037a3c4(M->heap, 1); if (!h) return 0; Rec* r = &M->recs[M->cur]; '+W+'return 1;||if (!M->heap) return 0; if (!M->recs) return 0; if (M->n == 0) return 0; void* h; if (!(h = fn_0037a3c4(M->heap, 1))) return 0; Rec* r = &M->recs[M->cur]; '+W+' return 1;}}')
HG='if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; if (!fn_0037a39c(M->heap, 0)) return 0; int x = IV(a++); int y = IV(a++); int z = IV(a); Rec* r = &M->recs[M->cur]; r->a = x; r->b = y; r->c = z; '
D5=L('Rec','0 int a','4 int b','8 u16 c','10 u16 f','12 u16 e','14 {{u8||bool}} h','16 int g','20 int d','24 int i',size=28)+L('M_','320 void* heap','324 int n','328 int cur','332 Rec* recs')
go(0x475e10,D5,V1,HG+'{{'+'||'.join(' '.join('r->%s = 0;'%c for c in o) for o in ('gihefd','dgihef','gihefd'[::-1],'gidhef','gihdef','ighefd','fehgid','efhgid','hefgid','gidefh','igdefh','dgihfe','fehigd','digfeh','gdifeh','gdihfe','giefhd','fhegid','defhgi','gdihef'))+'}} return 1;')
D6=L('Rec','0 int a','4 int b','8 u16 c','10 u16 f','12 u16 e','16 int g','20 int d',size=28)+L('M_','128 void* heap','132 int n','136 int cur','140 Rec* recs')
import itertools
go(0x4761dc,D6,V1,HG+'{{'+'||'.join(' '.join('r->%s = 0;'%c for c in o) for o in itertools.permutations('gdef'))+'}} return 1;')
go(0x499c28,TAB.replace('int fn','void* fn')+'struct Rec { int a; void* b; int c; };\n'+L('M_','0 void* ok','20 Rec* recs','24 int n','28 int cur'),V1,'if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; Rec* r = {{(Rec*)(M->cur * 12 + (u32)M->recs)||&M->recs[M->cur]}}; int x = IV(a++); char* s = fn_00041bd0(a++); int y = IV(a); r->a = x; {{r->b = fn_0003f3ec(s, s); r->c = y;||void* t = fn_0003f3ec(s, s); r->c = y; r->b = t;||r->c = y; r->b = fn_0003f3ec(s, s);}} M->cur++; return 1;')
