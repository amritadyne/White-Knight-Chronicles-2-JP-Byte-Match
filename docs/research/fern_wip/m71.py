exec(open(__import__('os').environ['S']+'/m68.py').read().split("LP={")[0])
C=open(S+'/m68.py').read(); exec(C[C.index('C1={'):C.index('for lp,ck')])
A2=' && '.join('!'+x for x in X); A3=' && '.join(x+' == 0' for x in X); SQ=' '.join('if (%s) return 0;'%x for x in X)
HE={'not':'bool he() const { return !(%s); } '%anyx,'and':'bool he() const { return %s; } '%A2,'and0':'bool he() const { return %s; } '%A3,'seq':'bool he() const { %s return 1; } '%SQ,'seqi':'int he() const { %s return 1; } '%SQ,'iff':'bool he() const { if (%s) return 0; return 1; } '%anyx,'int':'int he() const { return %s; } '%A2,'two':'bool hx() const { return %s; } bool he() const { return !hx(); } '%anyx,'nc':'bool he() { return %s; } '%A2}
LP={'a':'while (he() && Pb::init(c)) { %s } return 0;','b':'while (he()) { if (!Pb::init(c)) return 0; %s } return 0;','c':'while (he()) { if (!Pb::init(c)) break; %s } return 0;','d':'while (1) { if (!he()) return 0; while (Pb::init(c)) { %s } return 0; }','e':'while (he()) { while (Pb::init(c)) { %s } return 0; } return 0;','f':'while (he() && Pb::init(c) && (gets(c), 1)) { %s } return 0;','g':'if (he() && Pb::init(c)) { %s } return 0;','h':'do { if (!he()) break; while (Pb::init(c)) { %s } } while (0); return 0;','i':'for (; he(); ) for (; Pb::init(c); ) { %s } return 0;','j':'do { %s } while (0); return 0;','k':'while (Pb::init(c) && he()) { %s } return 0;'}
DE={'v':'destroy();','fB':'failB();','fP':'failP();','kt':'kill(this);','kP':'killP(this);','rB':'return failrB();','rP':'return failrP();','self':'self->destroy();','selfB':'selfb->destroy();','cB':'((Pb*)this)->destroy();','u':'((P*)u)->destroy();'}
for de,h,lp,ck in itertools.product(DE,('not','int','two','seq'),('a','d','h','e'),(0,4,6,7)):
    if ck==6: cc=' '.join('if (!chk(%s)) return 0;'%y for y in X)+' return 1;'
    elif ck==7: cc='return chkall();'
    else: cc=C1[ck]
    d=DE[de]
    if d.startswith('return'): cc=cc.replace('destroy(); return 0;',d)
    else: cc=cc.replace('destroy();',d)
    x=base0[:g0]+{'self':'P* self = this; ','selfB':'Pb* selfb = this; ','u':'u32 u = (u32)this; '}.get(de,'')+LP[lp]%(al+cc)+tail
    if ck>5 and de in('self','selfB','u'): continue
    ds=(d+' return 0;') if not d.startswith('return') else d
    x=x.replace('int chk() {',HE[h]+'void failP() { destroy(); } int failrP() { destroy(); return 0; } int chk(void* p) { if (!p) { %s } return 1; } int chkall() { %s } int chk() {'%(ds,sep.replace('destroy(); return 0;',ds)+' return 1;'),1)
    x=x.replace('void set(','void failB() { destroy(); } int failrB() { destroy(); return 0; } void set(',1)
    x=x.replace('struct P : Pb','static void killP(Pb* p) { p->destroy(); }\nstruct P : Pb',1)
    if 'void kill(' not in x: x=x.replace('static void killP','template <class T> inline void kill(T* p) { p->destroy(); }\nstatic void killP')
    fs.append(x); nm.append((de,h,lp,ck))
R=rk(fs,nm,0); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]])
for w in (0,1,2,3):
  seen={}
  for r in R: seen.setdefault((nm[r[1]][w]),(r[0],nm[r[1]],r[3]))
  for k,v in seen.items(): print(k,v)
