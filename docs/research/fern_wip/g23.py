exec(open(__import__('os').environ['S']+'/fam.py').read())
SZ['float']=4
HE='extern "C" void* fn_0037a3c4(void*, int);\n'
TAB='extern "C" int fn_0003f3ec(char*, char*);\n'
E_='extern M_* M;\n'
P3='if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; '
W='struct W { u64 bad : 1, z : 63; };\n'
for a,c,f in ((0x1a2180,'001a098c',(36,)),):
 go1(a,L('Q',*[f'{o} int f{o}' for o in f])+'struct W { u64 bad : 1, z : 63; {{bool||u8||int||u32}} isBad() const { return {{bad||bad != 0||bad ? true : false}}; } };\nstruct M_ { int z; };\n','Value* a, int n, int k','Q* q = stub_0019fd0c(k); W* w = stub_0019fd14(k); {{bool||int||u8||u32}} b = w->isBad(); if (b) return 0; if (!stub_%s(w, IV(a))) { w->bad = 1; return 0; } q->f36 = 0; return 1;'%c,st('0019fd14','int k','W*')+st('0019fd0c','int k','Q*')+st(c,'W* w, int v','bool'))
for a,o1 in ((0x4856f4,384),(0x485a34,344)):
  go1(a,TAB+'struct Rec { int a, b; u8 c; };\n'+L('M_',f'{o1} void* ok',f'{o1+4} Rec* recs',f'{o1+8} u32 n',f'{o1+12} u32 cur'),V1,P3+'if (M->cur >= M->n) return 0; int x = IV(a++); char* s = fn_00041bd0(a); {{Rec* r = &M->recs[M->cur]; r->a = x; r->b = fn_0003f3ec(s, s); r->c = 0; M->cur++;||M->recs[M->cur].a = x; M->recs[M->cur].b = fn_0003f3ec(s, s); M->recs[M->cur].c = 0; M->cur++;||Rec* r = &M->recs[M->cur]; r->a = x; r->b = fn_0003f3ec(s, s); r->c = 0; M->cur = M->cur + 1;}} return 1;')
for a,o,o2,A in ((0x42f410,4,0,'int'),(0x42f9e8,40,0,'float'),(0x49912c,56,0,'int')):
  rd='IV' if A=='int' else 'fn_00041b94'
  flds=U+f'union Af {{ {A} i; char c[4]; }};\n'+('struct Rec { int x; {{Af||%s}} y; {{Af||%s}} z; };\n'%(A,A) if a!=0x49912c else 'struct Rec { int x, y; Any z; };\n')
  mm=L('M_','0 {{void*||int}} ok',f'{o} Rec* recs',f'{o+4} int n',f'{o+8} int cur')
  s={0x42f410:('z','y'),0x42f9e8:('y','z'),0x49912c:('y','z')}[a]
  ty='float' if A=='float' else 'int'
  g1=f'*({ty}*)&r->{s[0]} = y; *({ty}*)&r->{s[1]} = z; '
  go1(a,flds,V1,'') if 0 else go1(a,flds+mm,V1,P3+f'{{{{Rec* r = &M->recs[M->cur]; ||}}}}int x = IV(a++); {ty} y = {rd}(a++); {ty} z = {rd}(a); {{{{Rec* r = &M->recs[M->cur]; r->x = x; {g1}||Rec* r = &M->recs[M->cur]; {g1}r->x = x;||r->x = x; {g1}||{g1}r->x = x;}}}} M->cur++; return 1;')
M3=L('M_','28 void* ok','32 Rec* recs','36 {{int||void*}} n','40 int cur')
go1(0x4945c0,L('Rec','144 int a','148 u8 b','149 u8 c',size=152)+M3,V2,P3+'Rec* r = &M->recs[M->cur]; int x = IV(a++); int y = IV(a++); {{int z = n > 2 ? IV(a) : 0; r->a = x; r->b = y; r->c = z;||r->c = n > 2 ? IV(a) : 0; r->a = x; r->b = y;||if (n > 2) r->c = IV(a); else r->c = 0; r->a = x; r->b = y;||if (n > 2) r->c = IV(a); else r->c = 0; r->b = y; r->a = x;}} return 1;')
go1(0x4946d0,U+L('Rec','120 u8 a','121 u8 b','122 u8 c','124 {{int||Any}} d',size=152)+M3,V1,P3+'Rec* r = &M->recs[M->cur]; int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a); {{r->a = x; r->b = y; r->c = z; *(int*)&r->d = w;||*(int*)&r->d = w; r->a = x; r->b = y; r->c = z;||r->a = x; *(int*)&r->d = w; r->b = y; r->c = z;}} return 1;')
P_='struct Sub { char p[11]; u8 a; float b; };\n'+L('Rec','48 Sub* list','52 u16 n','54 u16 cur',size=80)
go1(0x44cd18,'extern "C" float fn_00041b94(Value*);\n'+P_+M2+E_+CUR,V1,W2('if (r->list && r->n > r->cur) { r->list[r->cur].a = IV(a++); r->list[r->cur].b = fn_00041b94(a); }'))
go1(0x7e9580,'struct Rec { u8 a, b, c; };\n'+L('Set','4 Rec* recs',size=12)+'struct G_ { char p[64]; Set sets[7]; char q[4]; int cur; };\nextern G_ GG;\nextern int K;\nstruct M_ { int z; };\n',V1,'{{GG.sets[GG.cur].recs[K].a = IV(a++); GG.sets[GG.cur].recs[K].b = IV(a++); GG.sets[GG.cur].recs[K].c = IV(a);||GG.sets[GG.cur].recs[K].a = IV(&a[0]); GG.sets[GG.cur].recs[K].b = IV(&a[1]); GG.sets[GG.cur].recs[K].c = IV(&a[2]);}} K++; return 0;')
go1(0x46687c,'extern "C" { int fn_00bc2f00(char*); void fn_00bc2f10(void*, char*, u32); }\n'+L('Rec','20 char s[8]',size=40)+L('M_','164 Rec* recs','172 int cur'),V1,'Rec* r = {{&M->recs[M->cur]||M->recs + M->cur}}; if (!r) return 0; char* s = fn_00041bd0(a); {{if (s) { u32 n = fn_00bc2f00(s); if (n < 7) { fn_00bc2f10(r->s, s, n); r->s[n] = 0; } } return 1;||if (!s) return 0; u32 n = fn_00bc2f00(s); if (n > 6) return 1; fn_00bc2f10(r->s, s, n); r->s[n] = 0; return 1;||if (!s) return 1; u32 n = fn_00bc2f00(s); if (n > 6) return 1; fn_00bc2f10(r->s, s, n); r->s[n] = 0; return 1;}}')
LO='for (int i = 0; i < 3; i++) q->%s[i] = fn_00041b94(%s); '
go1(0x52361c,'extern "C" float fn_00041b94(Value*);\n'+L('Q','400 int on','6644 float a[4]','6660 float b[4]','6676 float c[4]').replace('SZ','')+'struct T_ { Q* q; };\nstruct M_ { int z; };\n','Value* a, int n, T_* t','Q* q = t->q; {{'+''.join(LO%(x,'a++') for x in 'abc')+'q->on = IV(a) ? -1 : 0;||'+''.join(LO%(x,'a++') for x in 'abc')+'q->on = -(IV(a) != 0);||'+LO%('a','&a[i]')+LO%('b','&a[3 + i]')+LO%('c','&a[6 + i]')+'q->on = IV(&a[9]) ? -1 : 0;}} return 0;')
