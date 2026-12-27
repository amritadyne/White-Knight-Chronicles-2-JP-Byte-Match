#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject_L0 : hkBaseObject { virtual ~hkReferencedObject_L0() {} }; struct hkReferencedObject_L1 : hkReferencedObject_L0 { virtual ~hkReferencedObject_L1() {} }; struct hkReferencedObject : hkReferencedObject_L1 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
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
struct Ca { char* d; int n; int c; void rr(int k_, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (o < k) { const int c2 = o * 2; rr(k < c2 ? c2 : k, 1); } } }; static inline void* ga(int n, int c) { hkThreadMemory* t = TM; void* p = t->allocateChunk(n, c); ((hkReferencedObject*)p)->m_memSizeAndFlags = n; return p; } struct AW_L0 : hkReferencedObject { virtual ~AW_L0() {} }; struct AW_L1 : AW_L0 { virtual ~AW_L1() {} }; struct AW : AW_L1 { Ca* m_8; int m_12; int m_16; void* operator new(unsigned int n) { return ga(n, 27); } AW(Ca* a) : m_8(a), m_12(a->n), m_16(1) { m_8->rv(m_8->n + 1); m_8->d[m_8->n] = 0; } virtual ~AW(); }; struct OA : hkReferencedObject { hkReferencedObject* m_8; char m_12; OA(Ca* a, char b); virtual ~OA(); };
__attribute__((always_inline)) inline OA::OA(Ca* a, char b) : m_12(b) { m_8 = new AW(a); }
void f(OA* self, u64 a, char b) { ::new ((void*)(self)) OA((Ca*)(u32)a, b); }
// as ._Z1fP2OAyc 00c9fa44
