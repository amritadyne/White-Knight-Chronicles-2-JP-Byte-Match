#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
extern "C" void fn_00dd30dc(); extern "C" void fn_00dd30d4(); extern "C" void fn_00dd30d0(); extern "C" void fn_00dd30d8(); extern "C" void fn_00d77a58(); extern "C" void fn_00d77a6c(); extern "C" void fn_00d77a68(); typedef void (*Fn)(); struct T3 { u8 a, b, c; }; struct R0 { Fn a, b, c, d; hkBool m_16, m_17; }; struct R1 { Fn m_0, m_4; u32 m_8, m_12, m_16, m_20, m_24, m_28, m_32, m_36, m_40; Fn m_44; u32 m_48; u32 m_52; }; struct CD { u32 z[100]; u32 m_400; u32 z1[3]; u8 m_416[32][32]; u8 m_1440[32][32]; R0 m_2464; u8 z2[1260]; u32 m_3744; u32 z3[3]; u8 m_3760[32][32]; u8 m_4784[32][32]; R1 m_5808; u8 z4[1720]; hkBool m_7584; u8 z5[12]; T3* m_7600; T3* m_7604; T3* m_7608; T3* m_7612; __attribute__((always_inline)) void fw_it(); void r2() __asm__("fn_00d7cc68"); };
inline void CD::fw_it()  { m_400 = 1; m_3744 = 1; for (int i = 0; i < 32; i++) for (int j = 0; j < 32; j++) { if (m_7600) { m_7600[32 * i + j].c = 100; m_7604[32 * i + j].c = 100; m_7608[32 * i + j].c = 100; m_7612[32 * i + j].c = 100; } m_4784[i][j] = 0; m_416[i][j] = 0; m_3760[i][j] = 0; m_1440[i][j] = 0; } { R0& r = m_2464; r.a = fn_00dd30dc; r.b = fn_00dd30d4; r.c = fn_00dd30d0; r.d = fn_00dd30d8; r.m_16 = false; r.m_17 = true; } { R1& r = m_5808; r.m_0 = fn_00d77a58; r.m_44 = fn_00d77a6c; r.m_4 = fn_00d77a68; r.m_52 = 0; r.m_8 = 0; r.m_12 = 0; r.m_16 = 0; r.m_20 = 0; r.m_24 = 0; r.m_28 = 0; r.m_40 = 0; r.m_32 = 0; r.m_36 = 0; } r2(); m_7584 = false; if (m_7608) for (int i = 0; i < 32; i++) for (int j = 0; j < 32; j++) { m_7608[32 * i + j].c = 100; m_7612[32 * i + j].c = 100; } }
void f(u32 self) { ((CD*)self)->fw_it(); }
// as ._Z1fj 00d77ec8
