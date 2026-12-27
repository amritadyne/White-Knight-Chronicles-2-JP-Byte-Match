from gt import *
G='/home/user/land/src/game/'
def lin(ad,this,E=[]):
    t=open(G+'hkpBvTreeAgent_closest.cpp').read()
    t=t.replace('struct hkVector4 { float v[4]; } __attribute__((aligned(16)));','struct hkVector4 { vector float v; }; typedef __vector unsigned char VB; extern const VB g_01215f60, g_01215f70;')
    t=t.replace('struct hkTransform { hkVector4 c[4]; hkTransform() {} };','struct hkTransform { hkVector4 c[4]; hkTransform() {} const hkVector4& col(int i) const { return c[i]; } }; static inline vector float z4() { const vector float z = {0,0,0,0}; return z; } static inline vector float ri(const hkTransform& t, vector float v) { vector float a = t.col(0).v, b = t.col(1).v, c = t.col(2).v; vector float h = vec_mergeh(a, c); vector float l = vec_mergel(a, c); vector float r0 = vec_mergeh(h, b); vector float r1 = vec_perm(h, b, g_01215f70); vector float r2 = vec_perm(l, b, g_01215f60); vector float x = vec_madd(vec_splat(v, 0), r0, z4()); x = vec_madd(vec_splat(v, 1), r1, x); return vec_madd(vec_splat(v, 2), r2, x); }')
    t=t.replace('struct hkAabb { hkVector4 lo, hi; };','struct hkAabb { hkVector4 lo, hi; };')
    t=t.replace('typedef void (*Func)(','struct LInput; typedef void (*LFunc)(const hkpCdBody&, const hkpCdBody&, const LInput&, Coll&, Coll*); typedef void (*Func)(').replace('Func linear;','LFunc linear;')
    t=t.replace('Func getPen(int a','LFunc getLin(int a, int b) const { return entries[types[a][b]].linear; } Func getPen(int a')
    t=t.replace('const Filter* filter; };','const Filter* filter; }; struct LInput : hkpCollisionInput { char w[92]; hkVector4 path; };')
    t=t.replace('fn_00dab4c8(void* t, ','fn_%s(%s'%(ad,'void* t, ' if this else '')).replace('const hkpCollisionInput& in, Coll& o) {','const LInput& in, Coll& o, Coll* st) {').replace('getClosest(ta, ch->type)(a, n, in, o)','getLin(ta, ch->type)(a, n, in, o, st)')
    t=t.replace('in.tolerance, aabb); }','in.tolerance, aabb); }\n  { @EXP@ }')
    X=['vector float d = ri(*(const hkTransform*)b.motion, in.path.v); vector float z = z4(); vector float mx = vec_max(d, z); vector float mn = vec_min(d, z); aabb.hi.v = vec_add(aabb.hi.v, mx); aabb.lo.v = vec_add(aabb.lo.v, mn);','vector float d = ri(*(const hkTransform*)b.motion, in.path.v); vector float z = z4(); vector float mn = vec_min(d, z); vector float mx = vec_max(d, z); aabb.lo.v = vec_add(aabb.lo.v, mn); aabb.hi.v = vec_add(aabb.hi.v, mx);']
    return [t.replace('@EXP@',x) for x in X]
if __name__=='__main__':
    s=lin('00da58d0',0); V('00da58d0',s,show=2500); V('00dac3a8',lin('00dac3a8',1),show=300)
