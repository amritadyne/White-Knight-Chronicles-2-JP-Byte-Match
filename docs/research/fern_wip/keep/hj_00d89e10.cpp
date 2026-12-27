#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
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
struct Cd { u32 z[4]; V4 m_16; u32 m_32, m_36; }; struct Sh : hkReferencedObject { u32 m_8; int m_12; Sh(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) { } virtual void a0(); }; struct BB : Sh { hkBool m_16; BB(hkFinishLoadedObjectFlag f) : Sh(f) { if (f.m_finishing) { m_16 = false; m_12 = 8; } } virtual void a1(); }; struct Co { virtual void c0(); }; struct Sc : Co { u32 m_4; Sc(hkFinishLoadedObjectFlag f) {} virtual void c0(); }; struct BX : BB { BX(hkFinishLoadedObjectFlag f) : BB(f) {} virtual void a5(); }; struct BM : BX { const Cd* m_20; u32 m_24, m_28; V4 m_32; BM(hkFinishLoadedObjectFlag f) : BX(f) {} virtual void a2(); }; struct MB : BM {  Sc m_48; MB(hkFinishLoadedObjectFlag f); virtual void a3(); };
MB::MB(hkFinishLoadedObjectFlag f) : BM(f), m_48(f) { if (f.m_finishing == 1) { m_12 = 10; m_32 = m_20->m_16; m_24 = m_20->m_32; m_28 = m_20->m_36; } }
// as ._ZN2MBC1E24hkFinishLoadedObjectFlag 00d89e10