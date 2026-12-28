exec(open(__import__('os').environ['S']+'/m68.py').read().split("LP={")[0])
C=open(S+'/m68.py').read(); exec(C[C.index('C1={'):C.index('for lp,ck')])
A2=' && '.join('!'+x for x in X); A3=' && '.join(x+' == 0' for x in X); SQ=' '.join('if (%s) return 0;'%x for x in X)
HE={'not':'bool he() const { return !(%s); } '%anyx,'and':'bool he() const { return %s; } '%A2,'and0':'bool he() const { return %s; } '%A3,'seq':'bool he() const { %s return 1; } '%SQ,'seqi':'int he() const { %s return 1; } '%SQ,'iff':'bool he() const { if (%s) return 0; return 1; } '%anyx,'int':'int he() const { return %s; } '%A2,'two':'bool hx() const { return %s; } bool he() const { return !hx(); } '%anyx,'nc':'bool he() { return %s; } '%A2}
LP={'a':'while (he() && Pb::init(c)) { %s } return 0;','b':'while (he()) { if (!Pb::init(c)) return 0; %s } return 0;','c':'while (he()) { if (!Pb::init(c)) break; %s } return 0;','d':'while (1) { if (!he()) return 0; while (Pb::init(c)) { %s } return 0; }','e':'while (he()) { while (Pb::init(c)) { %s } return 0; } return 0;','f':'while (he() && Pb::init(c) && (gets(c), 1)) { %s } return 0;','g':'if (he() && Pb::init(c)) { %s } return 0;','h':'do { if (!he()) break; while (Pb::init(c)) { %s } } while (0); return 0;','i':'for (; he(); ) for (; Pb::init(c); ) { %s } return 0;','j':'do { %s } while (0); return 0;','k':'while (Pb::init(c) && he()) { %s } return 0;'}
DE={'self':('P* self = this; ','self->destroy();'),'selfB':('Pb* self = this; ','self->destroy();'),'u':('u32 u = (u32)this; ','((P*)u)->destroy();'),'ub':('u32 u = (u32)this; ','((Pb*)u)->destroy();'),'ref':('P& r = *this; ','r.destroy();'),'refb':('Pb& r = *this; ','r.destroy();'),'g':('G g(this); ','g.p->destroy();'),'g2':('G g(this); ','g.kill();'),'gu':('Gu g(this); ','((P*)g.p)->destroy();'),'ul':('u64 u = (u32)this; ','((P*)(u32)u)->destroy();'),'gd':('Gd g(this); ',''),'gdo':('Gd g(this); ','')}
for de,h,lp,ck,mv in itertools.product(DE,('not','int'),('a','d','h','e','b','g','c'),(0,1,5),(0,1)):
    cc=C1[ck].replace('destroy();',DE[de][1])
    if de=='gd': cc=cc.replace('return 1;','g.p = 0; return 1;')
    if de=='gdo': cc=cc.replace('return 1;','g.ok(); return 1;')
    if mv: x=base0[:g0]+LP[lp]%(DE[de][0]+al+cc)+tail
    else: x=base0[:g0]+DE[de][0]+LP[lp]%(al+cc)+tail
    x=x.replace('int chk() {',HE[h]+' int chk() {',1)
    x=x.replace('struct P : Pb','struct G { Pb* p; G(Pb* q) : p(q) { } void kill() { p->destroy(); } };\nstruct Gu { u32 p; Gu(Pb* q) : p((u32)q) { } };\nstruct Gd { Pb* p; Gd(Pb* q) : p(q) { } void ok() { p = 0; } ~Gd() { if (p) p->destroy(); } };\nstruct P : Pb',1)
    fs.append(x); nm.append((de,h,lp,ck,mv))
R=rk(fs,nm,0); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]])
for w in (0,1,2,3,4):
  seen={}
  for r in R: seen.setdefault((nm[r[1]][w]),(r[0],nm[r[1]],r[3]))
  for k,v in seen.items(): print(k,v)
