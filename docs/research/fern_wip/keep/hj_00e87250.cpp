#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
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
struct Sh { u32 z[3]; int m_12; }; struct In { const void* const* m_0; u32 a[3]; const Sh* const* m_16; u32 b[15]; u32 m_80; }; struct Ou { u8 a, b, m_2; }; struct Hd { u8 a, b, c, d; int sz() const { return (((c * 4 + (a + b)) * 2 + 31) & ~15); } }; struct Mf { u8 z[11]; u8 fa : 3; u8 fb : 1; u8 fc : 4; Hd m_12; Hd& hd() { return m_12; } void rs() { *(u32*)&hd() = 0; } }; extern "C" void fn_00eaff00(Mf& m, const void* a, const Sh* b, const u32& c); extern "C" void fn_00eb021c(Mf& m, const void* a, const Sh* b, const u32& c);
char* f(const In& i, Ou* o, u64 m_) { Mf* m = (Mf*)(u32)m_; const Sh* s = *i.m_16; const void* a = *i.m_0; if (s->m_12 == 3) fn_00eb021c(*m, a, s, i.m_80); else fn_00eaff00(*m, a, s, i.m_80); o->m_2 = 0; m->fb = 0; Hd* h = &m->m_12; *(u32*)h = 0; return (char*)m + h->sz(); }
// as ._Z1fRK2InP2Ouy 00e87250
