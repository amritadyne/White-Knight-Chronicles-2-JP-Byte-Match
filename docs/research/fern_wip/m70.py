exec(open(__import__('os').environ['S']+'/m68.py').read().split("LP={")[0])
C=open(S+'/m68.py').read(); exec(C[C.index('C1={'):C.index('for lp,ck')])
A2=' && '.join('!'+x for x in X); A3=' && '.join(x+' == 0' for x in X); SQ=' '.join('if (%s) return 0;'%x for x in X)
HE={'not':'bool he() const { return !(%s); } '%anyx,'and':'bool he() const { return %s; } '%A2,'and0':'bool he() const { return %s; } '%A3,'seq':'bool he() const { %s return 1; } '%SQ,'seqi':'int he() const { %s return 1; } '%SQ,'iff':'bool he() const { if (%s) return 0; return 1; } '%anyx,'int':'int he() const { return %s; } '%A2,'two':'bool hx() const { return %s; } bool he() const { return !hx(); } '%anyx,'nc':'bool he() { return %s; } '%A2}
LP={'a':'while (he() && Pb::init(c)) { %s } return 0;','b':'while (he()) { if (!Pb::init(c)) return 0; %s } return 0;','c':'while (he()) { if (!Pb::init(c)) break; %s } return 0;','d':'while (1) { if (!he()) return 0; while (Pb::init(c)) { %s } return 0; }','e':'while (he()) { while (Pb::init(c)) { %s } return 0; } return 0;','f':'while (he() && Pb::init(c) && (gets(c), 1)) { %s } return 0;','g':'if (he() && Pb::init(c)) { %s } return 0;','h':'do { if (!he()) break; while (Pb::init(c)) { %s } } while (0); return 0;','i':'for (; he(); ) for (; Pb::init(c); ) { %s } return 0;','j':'do { %s } while (0); return 0;','k':'while (Pb::init(c) && he()) { %s } return 0;'}
for h,lp,ck,dz in itertools.product(HE,LP,(0,1,4),(0,2)):
    a2=al
    if dz&2: a2=al.replace('a_ = (void*)fn_0002b9a0(K(c->tag), c->n * 16, 0)','a_ = AL(c, 16)')
    if lp=='f': x=LP[lp]%C1[ck]
    elif lp=='j': x=LP[lp]%('if (!he() || !Pb::init(c)) break; '+a2+C1[ck])
    else: x=LP[lp]%(a2+C1[ck])
    x=base0[:g0]+x+tail
    x=x.replace('int chk() {',HE[h]+'void gets(const Cfg* c) { %s } int chk() {'%a2,1)
    fs.append(x); nm.append((h,lp,ck,dz))
R=rk(fs,nm,0); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]])
for w in (0,1):
  seen={}
  for r in R: seen.setdefault((nm[r[1]][w]),(r[0],nm[r[1]],r[3]))
  for k,v in seen.items(): print(k,v)
