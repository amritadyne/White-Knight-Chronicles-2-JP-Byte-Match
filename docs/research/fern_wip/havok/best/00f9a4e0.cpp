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
static inline int mx(int a, int b) { return a > b ? a : b; } struct Ar0 { void re(int k, int s) __asm__("fn_010571c4"); }; struct Aq : Ar0 { u8* d; int n; int c; Aq() : d(0), n(0), c(0x80000000) {} int cp() const { return c & 0x3fffffff; } void rs(int k) { if (cp() < k) { re(mx(2 * cp(), k), 1); } } void ss(int k, u8 v) { const int o = n; if (k > o) { if (k > cp()) { int q = 2 * cp(); if (k >= q) q = k; re(q, 1); } for (int i = o; i < k; i++) d[i] = v; } n = k; } }; struct An { u32 z[4]; int m_16, m_20; }; struct Bi { u32 a; An* m_4; }; struct Lm { virtual ~Lm(); virtual void a(); }; struct AC : hkReferencedObject { int m_8; float m_12; Aq m_16, m_28; const Bi* m_40; Aq m_44; float m_56; AC(const Bi* b); virtual ~AC(); }; AC::AC(const Bi* b) : m_40(b) { m_8 = 0; m_56 = 1.0f; m_12 = 1.0f;  if (b) { m_16.rs(16); m_16.ss(m_40->m_4->m_16, 0xff); m_28.rs(16); m_28.ss(m_40->m_4->m_20, 0xff); } }
// as ._ZN2ACC1EPK2Bi 00f9a4e0