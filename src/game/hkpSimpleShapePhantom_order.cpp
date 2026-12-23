// hkpSimpleShapePhantom::ensureDeterministicOrder. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; }
  int indexOf(const T& t) const { for (int i = 0; i < n; i++) { if (d[i] == t) return i; } return -1; }
  void removeAt(int i) { n--; d[i] = d[n]; } };
struct hkBool { char v; hkBool() {} hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Handle { u32 id; s8 type; s8 ownerOffset; s8 q; s8 q2; void* getOwner() const { return (char*)this + ownerOffset; } };
struct hkpPhantom; struct hkpEntity;
struct hkpCollidable { const void* shape; u32 key; const void* motion; const void* parent; s8 ownerOffset; s8 pad[3]; Handle bp; void* getOwner() const { return (char*)this + ownerOffset; } };
struct Detail { hkpCollidable* c; };
struct Order { inline hkBool operator()(const Detail& a, const Detail& b) { return a.c->bp.id < b.c->bp.id; } };
template <class T, class L> void quickSortRecursive(T* a, int d, int h, L less);
typedef hkpCollidable* CP_;
template <class T, class L> void quickSortRecursive(T* a, int d, int h, L less) { int i, j;
begin: i = h; j = d; { T m = a[(d + h) >> 1];
  do { while (less(a[j], m)) j++; while (less(m, a[i])) i--; if (i >= j) { if (i != j) { T e = a[i]; a[i] = a[j]; a[j] = e; } i--; j++; } } while (j <= i); }
  if (d < i) quickSortRecursive(a, d, i, less); if (j < h) { d = j; goto begin; } }
template <class T, class L> static inline void quickSort(T* a, int n, L less) { if (n > 1) quickSortRecursive(a, 0, n - 1, less); }
struct hkpSimpleShapePhantom { int z[84]; hkArray<Detail> overlapping; hkBool orderDirty; };
extern "C" void fn_00e04c00(hkpSimpleShapePhantom* t) { hkBool& f = t->orderDirty; if (f) { hkArray<Detail>& o = t->overlapping; quickSort(o.d, o.n, Order()); f = false; } }
