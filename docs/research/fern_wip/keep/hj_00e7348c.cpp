#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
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
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size++] = t; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
union U { V4 q; struct { float x, y, z, w; }; int i[4]; }; struct hkV { V4 q; hkV() {} hkV(V4 v) : q(v) {} hkV(const hkV& o) : q(o.q) {} void operator=(const hkV& o) { q = o.q; } }; struct Sc { int a0, m_4, m_8, m_12; void add(int a, int b, int c) { m_4 = m_4 + a; m_8 = m_8 + b; m_12 = m_12 + c; } hkArray<hkV> m_16; hkArray<int> m_28; int av(const hkV& v) { int i = m_16.m_size; m_16.pushBack(v); return i; } int aw(hkV v) { int i = m_16.m_size; m_16.pushBack(v); return i; } }; struct CK { u32 a; Sc* m_s; int f(int id, float w, float h); };
int CK::f(int id, float w, float h) { m_s->m_28.pushBack(17); m_s->m_28.pushBack((u8)id); U r; r.x = w; r.y = h; r.z = 0; r.w = 0; int ix = m_s->m_16.m_size; hkV v = {r.q}; m_s->m_16.pushBack(v); m_s->add(48, 1, 1); return ix; }
// as ._ZN2CK1fEiff 00e7348c