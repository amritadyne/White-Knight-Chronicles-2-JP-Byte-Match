#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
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
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct Tf { hkV c[4]; }; struct Sh; struct Wb : hkReferencedObject { u32 w[2]; const Sh* m_16; u32 a; void* m_24; u32 b; s8 m_32; u8 z[103]; Wb(const Sh* s, int t) __asm__("._ZN11WO_00e1feacC2EPK27hkReferencedObject_00e1feaci"); virtual ~Wb(); }; struct Ar { void* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} }; struct AA { u32 d; int n; int c; AA() : d(0), n(0), c(0x80000000) {} }; struct Ph : Wb { AA m_136; Ar m_148; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); }; struct Qu { V4 q; Qu(const Tf& t) { se(t); } void se(const Tf& t) __asm__("fn_00c8ac04"); }; struct Ms { u32 z[44]; Ms() {} Ms(const Tf& t) { in(t.c[3], Qu(t)); } void in(const hkV& p, const Qu& q) __asm__("fn_01056c24"); } __attribute__((aligned(16))); struct SP : Ph { Ms m_160; SP(const Sh* s, const Tf& t); virtual ~SP(); }; SP::SP(const Sh* s, const Tf& t) : Ph(s) { m_160.in(t.c[3], Qu(t)); m_24 = &m_160; }
// as ._ZN2SPC1EPK2ShRK2Tf 00e030f8
// as ._ZN2SPC2EPK2ShRK2Tf 00e03348
