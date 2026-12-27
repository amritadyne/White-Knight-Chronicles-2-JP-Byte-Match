from gt import *
g=open(S+'/g23.py').read().split("import itertools")[0].split('from gt import *',1)[1]; exec(g)
import itertools
a=H.index('struct hkpCdPointCollector {'); b=H.index('struct hkpCollisionInput;',a)
O=[]
VS=['struct V4 { vector float q; void sw(float f) { ((UF*)this)->f[3] = f; } };','struct V4 { vector float q; void sw(float f) { ((UF*)&q)->f[3] = f; } };','struct V4 { union { vector float q; float f_[4]; }; void sw(float f) { f_[3] = f; } };','struct V4 { vector float q; void sw(float f) { ((Q4*)this)->w = f; } };','struct V4 { vector float q; float& operator()(int i) { return ((UF*)&q)->f[i]; } void sw(float f) { (*this)(3) = f; } };']
for vs,rs,dd in itertools.product(VS,['hit = false; cp.sd(3.40282e+38f); earlyOut = 3.40282e+38f;','earlyOut = 3.40282e+38f; hit = false; cp.sd(3.40282e+38f);'],['','virtual ~ClosestCollector() {}']):
    h=H[:a]+'union UF { vector float q; float f[4]; }; struct Q4 { float x, y, z, w; }; '+vs+' struct CP { V4 pos, normal; void sd(float d) { normal.sw(d); } }; struct hkpCdPointCollector { float earlyOut; virtual ~hkpCdPointCollector() {} virtual void addCdPoint(const void*); void reset() { earlyOut = 3.40282e+38f; } };\nstruct ClosestCollector : hkpCdPointCollector { hkBool hit; CP cp; ClosestCollector() { reset(); } %s virtual void addCdPoint(const void*); void reset() { %s } };\n'%(dd,rs)+H[b:]
    O.append(L_(h)+D(nb(l)).replace('const hkpCollisionInput&','const LInput&'))
V('00dcd51c',O,show=1800)
