from gt import *
g=open(S+'/g22.py').read().split("HF=[]")[0].split('from gt import *',1)[1]; exec(g)
import itertools
a=H.index('struct hkpCdPointCollector {'); b=H.index('struct hkpCollisionInput;',a)
O=[]
for bc,bd,dd,vo,rs,cp in itertools.product(['','hkpCdPointCollector() { reset(); }','hkpCdPointCollector() { earlyOut = 3.40282e+38f; }'],['virtual ~hkpCdPointCollector() {}','virtual ~hkpCdPointCollector();'],['','virtual ~ClosestCollector() {}'],[0],['hit = false; cp.sd(3.40282e+38f); earlyOut = 3.40282e+38f;','earlyOut = 3.40282e+38f; hit = false; cp.sd(3.40282e+38f);','hkpCdPointCollector::reset(); hit = false; cp.sd(3.40282e+38f);'],['void sd(float d) { normal.sw(d); }','void sd(float d) { (&normal.x)[3] = d; }','void sd(float d) { normal.w = d; }']):
    h=H[:a]+'struct CP { Vec pos, normal; %s }; struct hkpCdPointCollector { float earlyOut; %s %s virtual void addCdPoint(const void*); void reset() { earlyOut = 3.40282e+38f; } };\nstruct ClosestCollector : hkpCdPointCollector { hkBool hit; CP cp; ClosestCollector() { reset(); } %s virtual void addCdPoint(const void*); void reset() { %s } };\n'%(cp,bc,bd,dd,rs)+H[b:]
    h=h.replace('float x, y, z, w; }','float x, y, z, w; void sw(float f) { float* p = &x; p[3] = f; } }')
    O.append(L_(h)+D(nb(l)).replace('const hkpCollisionInput&','const LInput&'))
V('00dcd51c',O,show=1800)
