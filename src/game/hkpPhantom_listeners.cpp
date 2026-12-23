// the listener calls of hkpPhantom. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
template <class T> struct hkArray { T* d; int n; int cap; int getSize() const { return n; } T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } void removeAtAndCopy(int k) { n--; for (int i = k; i < n; i++) d[i] = d[i + 1]; } };
struct hkpPhantom; struct hkpPhantomListener { virtual ~hkpPhantomListener(); virtual void shapeSet(hkpPhantom*); virtual void removed(hkpPhantom*); virtual void added(hkpPhantom*); };
struct hkpPhantom { char z[148]; hkArray<hkpPhantomListener*> listeners; void clean() { hkArray<hkpPhantomListener*>& l = listeners; for (int i = l.n - 1; i >= 0; i--) { if (l[i] == 0) l.removeAtAndCopy(i); } } };
template <class T> static inline void clean(T& l) { for (int i = l.n - 1; i >= 0; i--) { if (l[i] == 0) l.removeAtAndCopy(i); } }
extern "C" void fn_00e01b80(hkpPhantom* t) { hkArray<hkpPhantomListener*>& l = t->listeners; for (int i = l.getSize() - 1; i >= 0; i--) { if (l[i]) l[i]->shapeSet(t); } t->clean(); }
extern "C" void fn_00e01ef8(hkpPhantom* t) { hkArray<hkpPhantomListener*>& l = t->listeners; for (int i = l.getSize() - 1; i >= 0; i--) { if (l[i]) l[i]->removed(t); } t->clean(); }
extern "C" void fn_00e02048(hkpPhantom* t) { hkArray<hkpPhantomListener*>& l = t->listeners; for (int i = l.getSize() - 1; i >= 0; i--) { if (l[i]) l[i]->added(t); } t->clean(); }
