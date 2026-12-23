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
T='struct Rec { u8 a, b, c; };\nstruct Set { int id; u16 w, h; Rec* recs; };\n'
Bd='X.recs[Y.k].a = IV(a++); X.recs[Y.k].b = IV(a++); X.recs[Y.k].c = IV(a); Y.k++; return 0;'
E_='\nstruct M_ { int z; };\n'
def t(n,d,x='GG.sets[GG.cur]',y='GG',b=Bd): print(n,end=' '); go1(0x7e9580,T+d+E_,V1,b.replace('X.',x+'.').replace('Y.',y+'.'))
b='struct G_ { u16 k; char p[58]; Set sets[7]; char q[8]; u16 cur; }'
t('def',b+'; G_ GG;'); t('al16',b+' __attribute__((aligned(16))); extern G_ GG;'); t('al8',b+' __attribute__((aligned(8))); extern G_ GG;'); t('arr',b+'; extern G_ GG[];','GG[0].sets[GG[0].cur]','GG[0]')
t('nestk','struct K_ { u16 k; u16 z; }; struct G_ { K_ k; char p[56]; Set sets[7]; char q[8]; u16 cur; }; extern G_ GG;','GG.sets[GG.cur]','GG.k')
t('sizes','struct Set1 { Rec* recs; int id; u16 w, h; }; struct G_ { u16 k; char p[66]; Set1 sets[7]; u16 cur; }; extern G_ GG;')
t('int',b+'; extern G_ GG;',b='int i = Y.cur; X.recs[Y.k].a = IV(a++); i = Y.cur; X.recs[Y.k].b = IV(a++); i = Y.cur; X.recs[Y.k].c = IV(a); Y.k++; return 0;'.replace('X.','GG.sets[i].'))
t('inlr',b+'; extern G_ GG; static inline Rec* rr(int i, int j) { return &GG.sets[i].recs[j]; }',b='rr(GG.cur, GG.k)->a = IV(a++); rr(GG.cur, GG.k)->b = IV(a++); rr(GG.cur, GG.k)->c = IV(a); GG.k++; return 0;')
t('mem','struct G_ { u16 k; char p[58]; Set sets[7]; char q[8]; u16 cur; Rec* rr(int i, int j) { return &sets[i].recs[j]; } }; extern G_ GG;',b='GG.rr(GG.cur, GG.k)->a = IV(a++); GG.rr(GG.cur, GG.k)->b = IV(a++); GG.rr(GG.cur, GG.k)->c = IV(a); GG.k++; return 0;')
t('memp','struct G_ { u16 k; char p[58]; Set sets[7]; char q[8]; u16 cur; Set* rr(int i) { return &sets[i]; } }; extern G_ GG;',b='GG.rr(GG.cur)->recs[GG.k].a = IV(a++); GG.rr(GG.cur)->recs[GG.k].b = IV(a++); GG.rr(GG.cur)->recs[GG.k].c = IV(a); GG.k++; return 0;')
t('2d','struct Rec2 { u8 v[3]; }; struct Set3 { int id; u16 w, h; u8 (*recs)[3]; }; struct G_ { u16 k; char p[58]; Set3 sets[7]; char q[8]; u16 cur; }; extern G_ GG;',b='X.recs[Y.k][0] = IV(a++); X.recs[Y.k][1] = IV(a++); X.recs[Y.k][2] = IV(a); Y.k++; return 0;')
t('soa','struct Set4 { u32 w[3]; }; struct G_ { u16 k; char p[58]; u32 sets[7][3]; char q[8]; u16 cur; }; extern G_ GG;',b='((Rec*)GG.sets[GG.cur][2])[GG.k].a = IV(a++); ((Rec*)GG.sets[GG.cur][2])[GG.k].b = IV(a++); ((Rec*)GG.sets[GG.cur][2])[GG.k].c = IV(a); GG.k++; return 0;')
