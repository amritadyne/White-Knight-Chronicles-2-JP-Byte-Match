// hkpPhantomBroadPhaseListener::removeCollisionPair. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; }
  int indexOf(const T& t) const { for (int i = 0; i < n; i++) { if (d[i] == t) return i; } return -1; }
  void removeAt(int i) { n--; d[i] = d[n]; } };
struct hkBool { char v; hkBool() {} hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Handle { u32 id; s8 type; s8 ownerOffset; s8 q; s8 q2; void* getOwner() const { return (char*)this + ownerOffset; } };
struct hkpPhantom; struct hkpEntity;
struct hkpCollidable { const void* shape; u32 key; const void* motion; const void* parent; s8 ownerOffset; s8 pad[3]; Handle bp; void* getOwner() const { return (char*)this + ownerOffset; } };
struct hkpPhantom { virtual ~hkpPhantom(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual void s9(); virtual void removeOverlappingCollidable(hkpCollidable*); };
struct Pair { Handle* a; Handle* b; };
extern "C" void fn_00e6d290(void* t, Pair& p) {
  if (p.a->type == 2) { hkpCollidable* c = static_cast<hkpCollidable*>(p.b->getOwner()); hkpPhantom* ph = static_cast<hkpPhantom*>(static_cast<hkpCollidable*>(p.a->getOwner())->getOwner()); ph->removeOverlappingCollidable(c); }
  if (p.b->type == 2) { hkpCollidable* c = static_cast<hkpCollidable*>(p.a->getOwner()); hkpPhantom* ph = static_cast<hkpPhantom*>(static_cast<hkpCollidable*>(p.b->getOwner())->getOwner()); ph->removeOverlappingCollidable(c); } }
