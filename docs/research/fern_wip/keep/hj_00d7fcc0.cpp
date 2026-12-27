#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct Pt { hkV p, n; u32 a, b, c, d; float w() const { return ((const float*)&n)[3]; } Pt(const Pt& o) : p(o.p), n(o.n), a(o.a), b(o.b), c(o.c), d(o.d) {} void operator=(const Pt& o) { p = o.p; n = o.n; a = o.a; b = o.b; c = o.c; d = o.d; } }; struct Cm { }; struct Ar { Pt* d; int n; int c; }; struct AC { u32 z[4]; Ar m_16; void so(); }; extern "C" void fn_00d7f5c8(Pt* a, int l, int h, Cm c); static void qr(Pt* a, int l, int h, Cm c) { for (;;) { int j = h, i = l; const Pt m = a[(l + h) >> 1]; do { while (a[i].w() < m.w()) i++; while (m.w() < a[j].w()) j--; if (i <= j) { if (i != j) { const Pt t = a[j]; a[j] = a[i]; a[i] = t; } j--; i++; } } while (i <= j); if (l < j) fn_00d7f5c8(a, l, j, c); if (i < h) { l = i; } else break; } } void AC::so() { Ar& r = m_16; Pt* d = r.d; if (1 < r.n) { Cm c; qr(d, 0, r.n - 1, c); } }
// as ._ZN2AC2soEv 00d7fcc0