exec(open(__import__('os').environ['S']+'/m67.py').read().split("fs=[];nm=[]")[0])
SET=O[0];fs=[];nm=[]
anyx=G[4:G.index(') return')]
LP={'and':'while (!(ANY) && Pb::init(c)) { %s } return 0;','for':'for (; !(ANY) && Pb::init(c); ) { %s } return 0;','w2':'while (1) { if (ANY) return 0; while (Pb::init(c)) { %s } return 0; }','fnc':'while (ok(c)) { %s } return 0;','fnn':'while (!nok(c)) { %s } return 0;','w3':'do { if (ANY) return 0; while (Pb::init(c)) { %s } return 0; } while (1);','fn2':'while (ok(c)) { %s } return 0;'}
C1={0:sep+' return 1;',1:br+' return 1;',2:'if (%s) return 1; destroy(); break;'%' && '.join(X),3:'if (%s) { destroy(); break; } return 1;'%' || '.join('!'+x for x in X),4:'if (%s) { destroy(); return 0; } return 1;'%' || '.join('!'+x for x in X),5:'if (%s) { return 1; } destroy(); return 0;'%' && '.join(X)}
for lp,ck,rt,st,dz in itertools.product(LP,C1,('int','bool'),range(2),range(4)):
    a2=al
    if dz&1: a2=a2.replace('a_ = (void*)','a_ = ')
    if dz&2: a2=al.replace('a_ = (void*)fn_0002b9a0(K(c->tag), c->n * 16, 0)','a_ = AL(c, 16)')
    x=base0[:g0]+(LP[lp].replace('ANY',anyx)%(a2+C1[ck]))+tail
    ok={'fnc':'bool ok(const Cfg* c) { return !(%s) && Pb::init(c); } '%anyx,'fnn':'bool nok(const Cfg* c) { return (%s) || !Pb::init(c); } '%anyx,'fn2':'int ok(const Cfg* c) { if (%s) return 0; return Pb::init(c); } '%anyx}.get(lp,'')
    x=x.replace('int chk() {',ok+'int chk() {',1)
    x=x.replace('int init(','%s init('%rt)
    if st: x=x.replace('set(c); return 1;','%s return 1;'%SET)
    fs.append(x); nm.append((lp,ck,rt,st,dz))
R=rk(fs,nm); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]])
