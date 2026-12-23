// hkpSimpleMeshShape::getFirstKey and getNextKey. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
#include "wkc2_vmath.h"
#define hkBool hkBoolS
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } }; struct hkBool { char v; operator bool() const { return v != 0; } };
template <class T> struct hkArray { T* d; int n; int cap; const T& operator[](int i) const { return d[i]; } }; extern float C_tol; extern "C" hkBool fn_00d9fc18(const hkVector4&, const hkVector4&, const hkVector4&, float);
struct Triangle { int a, b, c; u16 weld; }; struct hkpSimpleMeshShape { char z[24]; hkArray<hkVector4> vertices; hkArray<Triangle> triangles; hkArray<u8> mats; float radius; u8 weldingType; u32 getNextKey(u32 k) const; };
extern "C" u32 fn_00dd5140(const hkpSimpleMeshShape* t) { const hkArray<Triangle>& tr = t->triangles; for (int i = 0; i < tr.n; i++) { const Triangle& q = tr[i]; if (!fn_00d9fc18(t->vertices[q.a], t->vertices[q.b], t->vertices[q.c], C_tol)) return i; } return 0xffffffff; }
extern "C" u32 fn_00dd5380(const hkpSimpleMeshShape* t, u32 key) { const hkArray<Triangle>& tr = t->triangles; for (int i = key + 1; i < tr.n; i++) { const Triangle& q = tr[i]; if (!fn_00d9fc18(t->vertices[q.a], t->vertices[q.b], t->vertices[q.c], C_tol)) return i; } return 0xffffffff; }
struct hkpTriangleShape;
