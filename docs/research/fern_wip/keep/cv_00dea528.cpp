#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct B0 { virtual ~B0() {} }; struct RO : B0 { u16 size; s16 refs; void rr() const __asm__("fn_00c922e8"); void ar() const __asm__("fn_00c91ca4"); void operator delete(void* p) { TM->deallocateChunk(p, ((RO*)p)->size, 44); } }; template <class T> struct Hk { T* d; int n; int cap; int sz() const { return n; } T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) TM->deallocateChunk(d, (cap & 0x3fffffff) * sizeof(T), 24); } }; struct Mo { u16 m_0; u16 y[7]; u16 m_16; Mo* m_20; int ty() const { return m_0; } Mo* nx() const { return m_20; } void operator delete(void* p) { TM->deallocateChunk(p, ((Mo*)p)->m_16, 44); } }; struct Rf { void removeReference() const __asm__("fn_00c922e8"); }; struct SA { void** d; u16 n; u16 c; ~SA() { if ((short)c >= 0) TM->deallocateChunk(d, (c & 0x3fff) * 4, 24); } }; extern "C" void fn_00df0110(struct CI& c); static inline void dw(Mo* f) { for (Mo* m = f; m->ty() > 22; ) { Mo* const n = m; m = n->m_20; delete m; } } struct CI : RO { u32 z; Rf* m_12; Mo* volatile m_16; Rf* m_20; Rf* m_24; u32 y; SA m_32; virtual ~CI(); };
CI::~CI() { fn_00df0110(*this); if (m_20) m_20->removeReference(); if (m_24) m_24->removeReference(); if (m_16) dw(m_16); if (m_12) m_12->removeReference(); }
// as ._ZN2CID0Ev 00dea528