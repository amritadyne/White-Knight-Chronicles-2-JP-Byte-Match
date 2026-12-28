#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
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
  ~hkArray() { if ((0x80000000 & m_capacityAndFlags) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct CF_L0 : hkBaseObject { virtual ~CF_L0(); CF_L0() : hkBaseObject() {} template <class A0> CF_L0(A0 a0) : hkBaseObject(a0) {} template <class A0, class A1> CF_L0(A0 a0, A1 a1) : hkBaseObject(a0, a1) {} template <class A0, class A1, class A2> CF_L0(A0 a0, A1 a1, A2 a2) : hkBaseObject(a0, a1, a2) {} template <class A0, class A1, class A2, class A3> CF_L0(A0 a0, A1 a1, A2 a2, A3 a3) : hkBaseObject(a0, a1, a2, a3) {} template <class A0, class A1, class A2, class A3, class A4> CF_L0(A0 a0, A1 a1, A2 a2, A3 a3, A4 a4) : hkBaseObject(a0, a1, a2, a3, a4) {} template <class A0, class A1, class A2, class A3, class A4, class A5> CF_L0(A0 a0, A1 a1, A2 a2, A3 a3, A4 a4, A5 a5) : hkBaseObject(a0, a1, a2, a3, a4, a5) {} }; struct CF : CF_L0 { u16 m_4, m_6; virtual ~CF() {} virtual void c0(); void operator delete(void* p) { TM->deallocateChunk(p, static_cast<CF*>(p)->m_4, 4); } }; struct CM : hkBaseObject { virtual ~CM() {} virtual void m0(); }; struct NM : CM { }; struct NF : CF { NM m_8; virtual ~NF(); virtual void n0(); };
__attribute__((always_inline)) inline NF::~NF() {}
void f(u64 self) { NF* x_ = (NF*)(u32)self; NF::operator delete(x_); x_->NF::~NF(); }
// as ._Z1fy 00e0c9f0
