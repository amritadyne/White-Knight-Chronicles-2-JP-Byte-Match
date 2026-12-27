#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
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
typedef const void* VT; extern "C" void fn_010572f4(void* a, int s); struct Du; typedef Du* It; struct Mp { struct E { u32 k; VT v; }; E* m_0; int m_4; volatile int m_8; It gi() const { int i; for (i = 0; i <= m_8; i++) { if (m_0[i].k != 0xffffffff) break; } return (It)(long)i; } It gn(It it) const { int i = (int)(long)it; for (i += 1; i <= m_8; i++) { if (m_0[i].k != 0xffffffff) break; } return (It)(long)i; } hkBool ok(It it) const { const int& i = (int)(long)it; return i <= m_8; } const VT& gv(It it) const { const int& i = (int)(long)it; return m_0[i].v; }  }; static inline void pb(hkArray<const void*>& a, const void* v) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_010572f4(&a, 4); a.m_data[a.m_size++] = v; } struct Vr : hkReferencedObject { Mp m_8; void gc(hkArray<const void*>& a) const; }; void Vr::gc(hkArray<const void*>& a) const { { int i = (int)m_8.gi(); while (m_8.ok((It)i)) { pb(a, m_8.gv((It)i)); i = (int)m_8.gn((It)i); } } }
// as ._ZNK2Vr2gcER7hkArrayIPKvE 00fd3cf0