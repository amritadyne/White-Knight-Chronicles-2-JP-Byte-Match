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
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (0x3fffffff & m_capacityAndFlags) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { void fn_00c8e590(void*, int, void*, int); void* fn_00c8e418(void*, int, int); } struct No { No* n; }; struct FL { No* h; int n; void put(void* p) { n++; ((No*)p)->n = h; h = (No*)p; } No* get() { No* p = h; if (p) { n--; h = p->n; } return p; } }; struct TM4 { u32 z[9]; int m_36; FL m_40[17]; void fr(int r, void* p, int c) { if (m_40[r].n < m_36) m_40[r].put(p); else fn_00c8e590(this, r, p, c); } void* al(int r, int c) { return 0; } }; template <class T> struct Pd { T m; operator T() const { return m; } T operator->() const { return m; } void operator=(T t) { m = t; } } __attribute__((aligned(16))); extern __thread void* tms __asm__("tls_00bdd1b0_0"); static inline void fx() { if (tms) ((TM4*)TM)->fr(5, tms, 28); tms = 0; } static inline void fy(void*& s) { if (s) ((TM4*)TM)->fr(5, s, 28); s = 0; } struct St { Pd<char*> m_0, m_16, m_32, m_48; Pd<bool> m_64; void sm(void* p, int n); void qt() { if (m_64 && m_32 != m_0) { if (m_0) TM->freeStack(m_0); void*& s = tms; s = 0; if (s) ((TM4*)TM)->fr(5, s, 28); } } }; void St::sm(void* p, int n) { qt(); m_64 = false; m_0 = (char*)p; m_16 = (char*)p; m_32 = m_0 + n; m_48 = m_32 - 32; }
// as ._ZN2St2smEPvi 00cc3194