// the wheel output of a vehicle ray that hit nothing. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } float& operator()(int i) { return ((float*)&v)[i]; }
  void setNeg4(const hkVector4& a) { v = vec_sub((vf4){0.0f,0.0f,0.0f,0.0f}, a.v); } void setXYZ(const hkVector4& a) { v = vec_sel(a.v, v, VM_W); } void setNeg3(const hkVector4& a) { v = vec_sel(vec_sub((vf4){0.0f,0.0f,0.0f,0.0f}, a.v), v, VM_W); } };
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } };
struct hkContactPoint { hkVector4 position, normal; void setPosition(const hkVector4& p) { position = p; } void setNormal(const hkVector4& n) { normal.setXYZ(n); } void setDistance(float d) { normal(3) = d; } };
struct WheelParams { hkVector4 a, b; float length; int z[3]; }; struct hkpVehicleSuspension { char z[8]; hkArray<WheelParams> wheelParams; };
struct WheelInfo { char z[96]; hkVector4 rayEnd; hkVector4 pad; hkVector4 suspensionDirection; char zz[80]; };
struct Vehicle { char z[52]; hkpVehicleSuspension* suspension; char zz[16]; hkArray<WheelInfo> wheelsInfo; };
struct WheelOutput { hkContactPoint contactPoint; float contactFriction; void* contactBody; int keys[8]; float suspensionLength; float closingSpeed; float scaling; };
extern "C" void fn_00f59478(void* t, const Vehicle* v, u8 i, WheelOutput& o) { float len = v->suspension->wheelParams[i].length; const WheelInfo& w = v->wheelsInfo[i]; o.suspensionLength = len; o.contactBody = 0; o.closingSpeed = 0.0f; o.contactPoint.setPosition(w.rayEnd); hkVector4 n; n.setNeg4(w.suspensionDirection); o.contactPoint.setNormal(n); o.contactFriction = 0.0f; o.scaling = 1.0f; o.contactPoint.setDistance(len);  }
extern "C" void fn_00f5b34c(void* t, const Vehicle* v, u8 i, WheelOutput& o) { float len = v->suspension->wheelParams[i].length; const WheelInfo& w = v->wheelsInfo[i]; o.suspensionLength = len; o.contactBody = 0; o.closingSpeed = 0.0f; o.contactPoint.setPosition(w.rayEnd); hkVector4 n; n.setNeg4(w.suspensionDirection); o.contactPoint.setNormal(n); o.contactFriction = 0.0f; o.scaling = 1.0f; o.contactPoint.setDistance(len);  }
