exec(open(__import__('os').environ['S']+'/m67.py').read().split("fs=[];nm=[]")[0])
SET=O[0];fs=[];nm=[]
anyx=G[4:G.index(') return')]
LP={'n1':'if (ANY) goto l0; while (Pb::init(c)) { %s } l0: return 0;','ng':'bool any = ANY; while (!any && Pb::init(c)) { %s } return 0;','bn':'for (bool f = ANY; !f && Pb::init(c); ) { %s } return 0;','hf':'while (!hf() && Pb::init(c)) { %s } return 0;','he':'while (he() && Pb::init(c)) { %s } return 0;','hp':'while (!hp() && Pb::init(c)) { %s } return 0;','and':'while (!(ANY) && Pb::init(c)) { %s } return 0;','for':'for (; !(ANY) && Pb::init(c); ) { %s } return 0;','w2':'while (1) { if (ANY) return 0; while (Pb::init(c)) { %s } return 0; }','fnc':'while (ok(c)) { %s } return 0;','fnn':'while (!nok(c)) { %s } return 0;','w3':'do { if (ANY) return 0; while (Pb::init(c)) { %s } return 0; } while (1);','fn2':'while (ok(c)) { %s } return 0;'}
C1={0:sep+' return 1;',1:br+' return 1;',2:'if (%s) return 1; destroy(); break;'%' && '.join(X),3:'if (%s) { destroy(); break; } return 1;'%' || '.join('!'+x for x in X),4:'if (%s) { destroy(); return 0; } return 1;'%' || '.join('!'+x for x in X),5:'if (%s) { return 1; } destroy(); return 0;'%' && '.join(X)}
for lp,ck,rt,st,dz in itertools.product(LP,C1,('int','bool'),range(2),range(4)):
    a2=al
    if dz&1: a2=a2.replace('a_ = (void*)','a_ = ')
    if dz&2: a2=al.replace('a_ = (void*)fn_0002b9a0(K(c->tag), c->n * 16, 0)','a_ = AL(c, 16)')
    x=base0[:g0]+(LP[lp].replace('ANY',anyx)%(a2+C1[ck]))+tail
    ok={'hf':'bool hf() const { return ANY; } '.replace('ANY',anyx),'he':'bool he() const { return !(ANY); } '.replace('ANY',anyx),'hp':'int hp() const { if (ANY) return 1; return 0; } '.replace('ANY',anyx),'fnc':'bool ok(const Cfg* c) { return !(%s) && Pb::init(c); } '%anyx,'fnn':'bool nok(const Cfg* c) { return (%s) || !Pb::init(c); } '%anyx,'fn2':'int ok(const Cfg* c) { if (%s) return 0; return Pb::init(c); } '%anyx}.get(lp,'')
    x=x.replace('int chk() {',ok+'int chk() {',1)
    x=x.replace('int init(','%s init('%rt)
    if st: x=x.replace('set(c); return 1;','%s return 1;'%SET)
    fs.append(x); nm.append((lp,ck,rt,st,dz))
R=rk(fs,nm,0); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]])
seen={}
for r in R: seen.setdefault((nm[r[1]][0]),(r[0],nm[r[1]]))
for k,v in seen.items(): print(k,v)
