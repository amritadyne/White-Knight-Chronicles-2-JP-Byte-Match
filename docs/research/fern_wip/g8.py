from gt import *
G='/home/user/land/src/game/'
t=open(G+'hkpGroupCollisionFilter_shapes.cpp').read(); i=t.index('extern "C" hkBool stub_00f2c3d0'); H=t[:i]
i0=H.index('struct hkpGroupCollisionFilter {'); B=H[H.index('inline hkBool hkpGroupCollisionFilter::'):]
HD=H[:i0]
C='''struct hkpGroupCollisionFilter { int z[12]; hkBool noGroupCollisionEnabled; u32 groups[32];
hkBool isCollisionEnabled(u32 a, u32 b) const __asm__("fn_00f2bc48");
hkBool e1(const hkpCollidable& a, const hkpCollidable& b) const __asm__("fn_00f2c3d0");
hkBool e2(const hkpWorldRayCastInput& a, const hkpCollidable& b) const __asm__("fn_00f2c76c");
hkBool e3(const hkpShapeRayCastInput& a, const void* s, const hkpShapeContainer& c, u32 key) const __asm__("fn_00f2cb08");
hkBool e4(const void* in, const hkpCdBody& a, const hkpCdBody& b, const hkpShapeContainer& ca, const hkpShapeContainer& cb, u32 ka, u32 kb) const __asm__("fn_00f2cefc");
hkBool e5(const void* in, const hkpCdBody& a, const hkpCdBody& b, const hkpShapeContainer& c, u32 key) const __asm__("fn_00f2d330"); };
'''
F1='hkBool hkpGroupCollisionFilter::e1(const hkpCollidable& a, const hkpCollidable& b) const { return isCollisionEnabled(a.filterInfo, b.filterInfo); }\n'
F2='hkBool hkpGroupCollisionFilter::e2(const hkpWorldRayCastInput& a, const hkpCollidable& b) const { return isCollisionEnabled(a.filterInfo, b.filterInfo); }\n'
F3='hkBool hkpGroupCollisionFilter::e3(const hkpShapeRayCastInput& a, const void* s, const hkpShapeContainer& c, u32 key) const { %s }\n'
F4='hkBool hkpGroupCollisionFilter::e4(const void* in, const hkpCdBody& a, const hkpCdBody& b, const hkpShapeContainer& ca, const hkpShapeContainer& cb, u32 ka, u32 kb) const { %s }\n'
F5='hkBool hkpGroupCollisionFilter::e5(const void* in, const hkpCdBody& a, const hkpCdBody& b, const hkpShapeContainer& c, u32 key) const { %s }\n'
v3=['u32 i = c.getCollisionFilterInfo(key); return isCollisionEnabled(a.filterInfo, i);','return isCollisionEnabled(a.filterInfo, c.getCollisionFilterInfo(key));']
v4=['u32 i = ca.getCollisionFilterInfo(ka); u32 j = cb.getCollisionFilterInfo(kb); return isCollisionEnabled(i, j);','return isCollisionEnabled(ca.getCollisionFilterInfo(ka), cb.getCollisionFilterInfo(kb));']
v5=['u32 i = c.getCollisionFilterInfo(key); const hkpCdBody* r = &a; while (r->parent) r = r->parent; return isCollisionEnabled(reinterpret_cast<const hkpCollidable*>(r)->filterInfo, i);','const hkpCdBody* r = &a; while (r->parent) r = r->parent; return isCollisionEnabled(reinterpret_cast<const hkpCollidable*>(r)->filterInfo, c.getCollisionFilterInfo(key));']
srcs=[]
for b in [B.replace('inline ','',1),B.replace('inline ','',1).replace('(f & b) != 0','f & b ? true : false')]:
    for x in v3:
        for y in v4:
            for z in v5: srcs.append(HD+C+b+F1+F2+F3%x+F4%y+F5%z)
if __name__=='__main__':
    for a in ['00f2bc48','00f2c3d0','00f2c76c','00f2cb08','00f2cefc','00f2d330']: V(a,srcs,show=500,save=False)
