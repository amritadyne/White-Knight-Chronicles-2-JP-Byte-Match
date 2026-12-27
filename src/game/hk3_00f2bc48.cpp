// hkpGroupCollisionFilter::isCollisionEnabled, two shape containers. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
// The other overloads stand in front as placeholders: their declarations set
// the order of the operands here.
#include "wkc2.h"
struct hkBool { char v; hkBool() {} hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct hkpCollidable { int z[7]; u32 filterInfo; }; struct hkpWorldRayCastInput { int z[9]; u32 filterInfo; }; struct hkpShapeRayCastInput { int z[8]; u32 filterInfo; };
struct hkpCdBody { const void* shape; u32 key; const void* motion; const hkpCdBody* parent; };
struct hkpShapeContainer { virtual ~hkpShapeContainer(); virtual int a() const; virtual u32 b() const; virtual u32 c(u32) const; virtual u32 getCollisionFilterInfo(u32 key) const; };
struct hkpGroupCollisionFilter { int z[12]; hkBool noGroupCollisionEnabled; u32 groups[32];
hkBool isCollisionEnabled(u32 a, u32 b) const __asm__("fn_00f2bc48");
hkBool e1(const hkpCollidable& a, const hkpCollidable& b) const __asm__("fn_00f2c3d0");
hkBool e2(const hkpWorldRayCastInput& a, const hkpCollidable& b) const __asm__("fn_00f2c76c");
hkBool e3(const hkpShapeRayCastInput& a, const void* s, const hkpShapeContainer& c, u32 key) const __asm__("fn_00f2cb08");
hkBool e4(const void* in, const hkpCdBody& a, const hkpCdBody& b, const hkpShapeContainer& ca, const hkpShapeContainer& cb, u32 ka, u32 kb) const __asm__("fn_00f2cefc");
hkBool e5(const void* in, const hkpCdBody& a, const hkpCdBody& b, const hkpShapeContainer& c, u32 key) const __asm__("fn_00f2d330"); };
hkBool hkpGroupCollisionFilter::isCollisionEnabled(u32 a, u32 b) const {
  if (a == 0 || b == 0) return noGroupCollisionEnabled;
  u32 f = 0;
  if (a & 0x000000ff) {f |= ((a & 0x00000001) ? groups[0] : 0); f |= ((a & 0x00000002) ? groups[1] : 0); f |= ((a & 0x00000004) ? groups[2] : 0); f |= ((a & 0x00000008) ? groups[3] : 0); f |= ((a & 0x00000010) ? groups[4] : 0); f |= ((a & 0x00000020) ? groups[5] : 0); f |= ((a & 0x00000040) ? groups[6] : 0); f |= ((a & 0x00000080) ? groups[7] : 0); }
  if (a & 0x0000ff00) {f |= ((a & 0x00000100) ? groups[8] : 0); f |= ((a & 0x00000200) ? groups[9] : 0); f |= ((a & 0x00000400) ? groups[10] : 0); f |= ((a & 0x00000800) ? groups[11] : 0); f |= ((a & 0x00001000) ? groups[12] : 0); f |= ((a & 0x00002000) ? groups[13] : 0); f |= ((a & 0x00004000) ? groups[14] : 0); f |= ((a & 0x00008000) ? groups[15] : 0); }
  if (a & 0x00ff0000) {f |= ((a & 0x00010000) ? groups[16] : 0); f |= ((a & 0x00020000) ? groups[17] : 0); f |= ((a & 0x00040000) ? groups[18] : 0); f |= ((a & 0x00080000) ? groups[19] : 0); f |= ((a & 0x00100000) ? groups[20] : 0); f |= ((a & 0x00200000) ? groups[21] : 0); f |= ((a & 0x00400000) ? groups[22] : 0); f |= ((a & 0x00800000) ? groups[23] : 0); }
  if (a & 0xff000000) {f |= ((a & 0x01000000) ? groups[24] : 0); f |= ((a & 0x02000000) ? groups[25] : 0); f |= ((a & 0x04000000) ? groups[26] : 0); f |= ((a & 0x08000000) ? groups[27] : 0); f |= ((a & 0x10000000) ? groups[28] : 0); f |= ((a & 0x20000000) ? groups[29] : 0); f |= ((a & 0x40000000) ? groups[30] : 0); f |= ((a & 0x80000000) ? groups[31] : 0); }
  return (f & b) != 0; }
hkBool hkpGroupCollisionFilter::e1(const hkpCollidable& a, const hkpCollidable& b) const { return isCollisionEnabled(a.filterInfo, b.filterInfo); }
hkBool hkpGroupCollisionFilter::e2(const hkpWorldRayCastInput& a, const hkpCollidable& b) const { return isCollisionEnabled(a.filterInfo, b.filterInfo); }
hkBool hkpGroupCollisionFilter::e3(const hkpShapeRayCastInput& a, const void* s, const hkpShapeContainer& c, u32 key) const { u32 i = c.getCollisionFilterInfo(key); return isCollisionEnabled(a.filterInfo, i); }
hkBool hkpGroupCollisionFilter::e4(const void* in, const hkpCdBody& a, const hkpCdBody& b, const hkpShapeContainer& ca, const hkpShapeContainer& cb, u32 ka, u32 kb) const { u32 i = ca.getCollisionFilterInfo(ka); u32 j = cb.getCollisionFilterInfo(kb); return isCollisionEnabled(i, j); }
hkBool hkpGroupCollisionFilter::e5(const void* in, const hkpCdBody& a, const hkpCdBody& b, const hkpShapeContainer& c, u32 key) const { u32 i = c.getCollisionFilterInfo(key); const hkpCdBody* r = &a; while (r->parent) r = r->parent; return isCollisionEnabled(reinterpret_cast<const hkpCollidable*>(r)->filterInfo, i); }
