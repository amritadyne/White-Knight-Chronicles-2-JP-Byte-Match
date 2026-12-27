#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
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
struct Cl { const char* nm() const __asm__("fn_00c92978"); const Cl* pa() const __asm__("fn_00c92980"); int nn() const __asm__("fn_00c92b90"); const void* mb(int i) const __asm__("fn_00c92b9c"); }; struct Mb { u32 z; const Cl* m_4; const Cl& cl() const __asm__("fn_00c94ab0"); }; struct SM { u32 z[3]; u32 gk(const char* k) const __asm__("fn_01056af4"); hkBool iv(u32 i) const __asm__("fn_01056ad4"); void in(const char* k, u32 v) __asm__("fn_01056a84"); }; struct S2 : SM { S2(void*) __asm__("fn_01056a94"); ~S2() __asm__("fn_01056ae4"); }; struct CR; extern "C" int fn_00cf31c0(CR& r, const Cl& c, int k); extern "C" bool fn_00cf32e0(CR& r, const Cl& c, SM& m, int (*f)(CR&, const Cl&, int), int k); struct CR { u32 z[3]; SM m_12; void rec(const Cl& c, const char* n); }; static inline int go(CR& r, const Cl& c, SM& m) { if (fn_00cf31c0(r, c, 0) == 1) return 1; m.in(c.nm(), 1); if (c.pa()) if (fn_00cf32e0(r, *c.pa(), m, fn_00cf31c0, 0) == 1) return 1; for (int i = 0; i < c.nn(); i++) { const Mb* b = (const Mb*)c.mb(i); if (b->m_4) if (fn_00cf32e0(r, b->cl(), m, fn_00cf31c0, 0) == 1) return 1; } return 0; }
void CR::rec(const Cl& c, const char* n) { if (!n) n = c.nm(); m_12.in(n, (u32)&c); S2 m(&m); if (!m.iv(m.gk(c.nm()))) go(*this, c, m); }
// as ._ZN2CR3recERK2ClPKc 00cf4500