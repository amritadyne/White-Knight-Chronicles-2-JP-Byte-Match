#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) : m_bool(b) {}  operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject_L0 : hkBaseObject { virtual ~hkReferencedObject_L0() {} }; struct hkReferencedObject_L1 : hkReferencedObject_L0 { virtual ~hkReferencedObject_L1() {} }; struct hkReferencedObject_L2 : hkReferencedObject_L1 { virtual ~hkReferencedObject_L2() {} }; struct hkReferencedObject : hkReferencedObject_L2 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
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
struct SRd : hkReferencedObject { SRd() {} virtual void sr(); }; struct SKR : SRd {  SKR() {} virtual void sk(); };
extern "C" int fn_00bcc110(const char*, const char*);
struct Bo { s8 v; Bo() {} Bo(bool b) { v = b; } void st(bool b) { v = b; } void operator=(bool b) { v = b; } }; struct Be { u8 v; Be() {} Be(bool b) : v(b) {} void operator=(bool b) { v = b; } }; struct SS : SKR { int m_8; volatile int m_h; Bo m_ok; void op(const char* n) { m_h = fn_00bcc110(n, "rb"); m_ok = m_h != 0; } SS(const char* n); virtual void ss(); }; SS::SS(const char* n) : m_ok(true) { m_8 = -1; m_h = fn_00bcc110(n, "rb"); if (m_h == 0) m_ok = false; }
// as ._ZN2SSC1EPKc 00ca48ec
