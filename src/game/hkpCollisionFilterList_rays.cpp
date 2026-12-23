// hkpCollisionFilterList::isCollisionEnabled, for rays. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; }
  int indexOf(const T& t) const { for (int i = 0; i < n; i++) { if (d[i] == t) return i; } return -1; }
  void removeAt(int i) { n--; d[i] = d[n]; } };
struct hkBool { char v; hkBool() {} hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Handle { u32 id; s8 type; s8 ownerOffset; s8 q; s8 q2; void* getOwner() const { return (char*)this + ownerOffset; } };
struct hkpPhantom; struct hkpEntity;
struct hkpCollidable { const void* shape; u32 key; const void* motion; const void* parent; s8 ownerOffset; s8 pad[3]; Handle bp; void* getOwner() const { return (char*)this + ownerOffset; } };
struct hkpCollisionFilter { virtual ~hkpCollisionFilter(); virtual void stats(void*, const void*) const; virtual void f3(); virtual void f4(); virtual void f5(); virtual void f6(); virtual void f7(); virtual void f8();  virtual hkBool isEnabled(const void*, const void*) const; };
struct hkpCollisionFilterList { int z[12]; hkArray<const hkpCollisionFilter*> filters; };
extern "C" hkBool fn_00dd3ab0(const hkpCollisionFilterList* t, const void* a, const void* b) {
  const hkArray<const hkpCollisionFilter*>& f = t->filters; for (int i = f.n - 1; i >= 0; i--) { if (!f[i]->isEnabled(a, b)) return false; } return true; }
