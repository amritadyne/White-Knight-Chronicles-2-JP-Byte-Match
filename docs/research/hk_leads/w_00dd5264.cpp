// 00dd5264: 88.4%: three registers in the vertex copies.
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } };
template <class T> struct hkArray { T* d; int n; int cap; const T& operator[](int i) const { return d[i]; } };
struct Triangle { int a, b, c; u16 weld; }; struct hkpSimpleMeshShape { char z[24]; hkArray<hkVector4> vertices; hkArray<Triangle> triangles; hkArray<u8> mats; float radius; u8 weldingType; };
struct hkBaseObject { virtual ~hkBaseObject(); }; struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() : count(1) {} };
struct hkpShape : hkReferencedObject { u32 userData; int type; hkpShape(int t) : userData(0), type(t) {} }; struct hkpSphereRepShape : hkpShape { hkpSphereRepShape(int t) : hkpShape(t) {} };
struct hkpConvexShape : hkpSphereRepShape { float radius; hkpConvexShape(int t, float r) : hkpSphereRepShape(t), radius(r) {} virtual ~hkpConvexShape(); };
struct hkpTriangleShape : hkpConvexShape { u16 weldingInfo; u8 weldingType; u8 extruded; hkVector4 v0, v1, v2, extrusion; hkpTriangleShape(float r, u16 wi, u8 wt) : hkpConvexShape(3, r), weldingInfo(wi), weldingType(wt), extruded(0) { extrusion.setZero4(); } virtual ~hkpTriangleShape(); void* operator new(__SIZE_TYPE__, void* p) { return p; } void setVertex(int i, const hkVector4& v) { (&v0)[i] = v; } };
struct Buf { char b[256]; } __attribute__((aligned(16)));
extern "C" const hkpShape* fn_00dd5264(const hkpSimpleMeshShape* t, u32 key, Buf& b) { const hkArray<Triangle>& tr = t->triangles; const hkArray<hkVector4>& ve = t->vertices; hkpTriangleShape* s = new (&b) hkpTriangleShape(t->radius, tr[key].weld, t->weldingType); s->setVertex(0, ve[tr[key].a]); s->setVertex(1, ve[tr[key].b]); s->setVertex(2, ve[tr[key].c]); return s; }
