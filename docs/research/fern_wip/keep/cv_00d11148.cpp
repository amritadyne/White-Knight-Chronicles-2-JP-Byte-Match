#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
typedef void (*Ff)(void* p); struct En { char* k; const char* v; }; struct It; struct Mp { En* d; int n; int m; It* fi() const { int i; for (i = 0; i <= m; ++i) if ((int)d[i].k != -1) break; return (It*)i; } It* ni(It* t) const { int i = (int)t; for (++i; i <= m; ++i) if ((int)d[i].k != -1) break; return (It*)i; } bool va(const It* t_c) const { It* t = (It*)t_c; return (u32)t <= m; } char* ke(It* t) const { return d[(int)t].k; } const char* vl(It* t) const { return d[(int)t].v; } void cl() __asm__("fn_00cb8300"); void* gt(int i) const { return d[i].k; } int nx(int i) const { for (++i; i <= m; ++i) if ((int)d[i].k != -1) break; return i; } int fs() const { int i = 0; while (i <= m && (int)d[i].k == -1) ++i; return i; } bool ok(int i) const { return i <= m; } }; struct Ti { u32 z[2]; Ff m_8; }; struct Tr { u32 z[3]; const Ti* gt(const char* n, const Ti* d) const __asm__("fn_01056a54"); void cl() __asm__("fn_01056b04"); }; struct PD : hkReferencedObject { int m_8; u32 m_12; Mp m_16; Tr m_28; u32 y[2]; u32 m_48; void ds(); };
void PD::ds() { if (m_48 && (int)m_28.z[1] > 0) { for (int i = m_16.fs(); m_16.va((It*)i); i = m_16.nx(i)) { const Ti* t = m_28.gt(m_16.vl((It*)i), 0); if (t && t->m_8) t->m_8(m_16.ke((It*)i)); } } m_8 = 0; m_16.cl(); m_28.cl(); }
// as ._ZN2PD2dsEv 00d11148