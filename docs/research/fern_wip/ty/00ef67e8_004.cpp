// flags: -O3 -fno-strict-aliasing -fno-exceptions
// hkpCharacterProxy::phantomRemovedCallback. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } const T& operator[](u16 i) const { return d[i]; }
  int indexOf(const T& t0_) const { const T& t = t0_; for (int i = 0; i < n; i++) { if (t == d[i]) return i; } return -1; }
  void removeAt(int i) { n--; d[i] = d[n]; } };
struct hkBool { char v; hkBool() {} hkBool(int b) : v(b) {} operator bool() const { return v != 0; } };
struct Handle { int* id; s8 type; s8 ownerOffset; s8 q; s8 q2; void* getOwner() const { return (char*)this + ownerOffset; } };
struct hkpPhantom; struct hkpEntity;
struct hkpCollidable { const void* shape; u32 key; const void* motion; const void* parent; s8 ownerOffset; s8 pad[3]; Handle bp; void* getOwner() const { return (char*)this + ownerOffset; } };
#include <altivec.h>
struct hkVector4 { vector float v; hkVector4() {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } };
struct hkpRootCdPoint { struct CP { hkVector4 pos, normal; } cp; const hkpCollidable* bodyA; u32 keyA; const hkpCollidable* bodyB; float* keyB; };
struct hkpCharacterProxy { int z[29]; hkArray<hkpRootCdPoint> manifold; hkArray<void*> bodies; hkArray<hkpPhantom*> phantoms; };
extern "C" void fn_00e017d0(hkpPhantom*, void*);
static inline hkpPhantom* hkGetPhantom(const hkpCollidable* c0_) { u32 h33530_ = (u32)(c0_); u32 h33521_ = (u32)((const hkpCollidable*)h33530_); return ((const hkpCollidable*)h33521_)->bp.type == 1 ? static_cast<hkpPhantom*>(((const hkpCollidable*)h33521_)->getOwner()) : 0; }
extern "C" void fn_00ef67e8(hkpCharacterProxy* t0_, hkpPhantom* p0_) { hkpCharacterProxy* t = t0_; hkpPhantom* p = p0_;
  fn_00e017d0(p, (char*)t + 8);
  hkArray<hkpRootCdPoint>& m = t->manifold; for (int i = m.n - 1; i >= 0; i--) { if (hkGetPhantom(m[i].bodyB) == p) m.removeAt(i); }
  hkArray<hkpPhantom*>& o = t->phantoms; int k = o.indexOf(p); o.removeAt(k); }
