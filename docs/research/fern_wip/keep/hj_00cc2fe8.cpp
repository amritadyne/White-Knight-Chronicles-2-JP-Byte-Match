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
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct Fr { void* h; int n; }; struct Mm { u32 z[9]; int m_36; Fr r[17]; void sl(int k, void* p, int c) __asm__("fn_00c8e590"); void fr(int k, void* p, int c) { if (r[k].n < m_36) { Fr& f = r[k]; f.n++; *(void**)p = f.h; f.h = p; } else sl(k, p, c); } }; struct MO; extern __thread void* tms __asm__("tls_00bdd1b0_0"); struct T2 { void* al(int n, int c) __asm__("fn_00c8fe78"); }; template<class T> struct __attribute__((aligned(16))) Pd { void operator=(T v) { p = v; } T& v() { return p; } operator T() const { return p; } T p; u8 z[16 - sizeof(T)]; }; struct MO { Pd<char*> m_0, m_16, m_32, m_48; Pd<hkBool> m_64; void rs(int n); };
void MO::rs(int n) { if (m_32.p - m_0.p == n) return; if (n > 0) { if (m_0.p && m_64.p.m_bool) TM->freeStack(m_0.p); m_64.p = true; m_0 = (char*)((T2*)TM)->al(n, 28); m_16 = m_0; m_32 = m_0 + n; m_48 = m_32 - 32; } else { if (m_0.p && m_64.p.m_bool) TM->freeStack(m_0.p); { void* p = tms; if (p) ((Mm*)TM)->fr(5, p, 28); } tms = 0; } }
// as ._ZN2MO2rsEi 00cc2fe8