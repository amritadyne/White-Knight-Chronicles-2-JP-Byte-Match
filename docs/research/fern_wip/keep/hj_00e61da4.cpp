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
struct CB; extern "C" { void fn_00e551d4(struct AI* a, void* d); } struct AI { u32 a, b; void* m_8; AI(hkFinishLoadedObjectFlag f) { if (f.m_finishing) fn_00e551d4(this, m_8); } }; struct SS { SS(hkFinishLoadedObjectFlag f) __asm__("fn_00e643c8"); u32 z[4]; }; struct CB : hkReferencedObject { u32 m_8; CB(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {} virtual void c0(); }; struct GD_L0 : CB { virtual ~GD_L0(); template <class A0> GD_L0(A0 a0) : CB(a0) {} template <class A0, class A1> GD_L0(A0 a0, A1 a1) : CB(a0, a1) {} template <class A0, class A1, class A2> GD_L0(A0 a0, A1 a1, A2 a2) : CB(a0, a1, a2) {} template <class A0, class A1, class A2, class A3> GD_L0(A0 a0, A1 a1, A2 a2, A3 a3) : CB(a0, a1, a2, a3) {} template <class A0, class A1, class A2, class A3, class A4> GD_L0(A0 a0, A1 a1, A2 a2, A3 a3, A4 a4) : CB(a0, a1, a2, a3, a4) {} template <class A0, class A1, class A2, class A3, class A4, class A5> GD_L0(A0 a0, A1 a1, A2 a2, A3 a3, A4 a4, A5 a5) : CB(a0, a1, a2, a3, a4, a5) {} }; struct GD : GD_L0 { AI m_12; SS m_24; GD(hkFinishLoadedObjectFlag f); virtual void c0(); };
GD::GD(hkFinishLoadedObjectFlag f) : GD_L0(f), m_12(f), m_24(f) { if (f.m_finishing) fn_00e551d4(&m_12, this); }
// as ._ZN2GDC1E24hkFinishLoadedObjectFlag 00e61da4