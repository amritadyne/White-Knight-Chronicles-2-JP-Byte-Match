// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"

extern "C" {

struct hkBool { char m_bool; hkBool(bool b) { m_bool = b; } };
struct hkClassEnum { char d[20]; };
struct hkClassMember { char d[24]; };
struct hkClass {
    const char* m_name;
    const hkClass* m_parent;
    int m_objectSize;
    int m_numImplementedInterfaces;
    const hkClassEnum* m_declaredEnums;
    int m_numDeclaredEnums;
    const hkClassMember* m_declaredMembers;
    int m_numDeclaredMembers;
};
static inline int nm(const hkClass* c) { int n = c->m_numDeclaredMembers; for (const hkClass* p = c->m_parent; p; p = p->m_parent) n += p->m_numDeclaredMembers; return n; } static inline int nm2(const hkClass* c) { int n = 0; while (c) { n += c->m_numDeclaredMembers; c = c->m_parent; } return n; }
const hkClassMember* fn_00c93590(const hkClass* a0, int a1) { int n = a0->m_numDeclaredMembers; for (const hkClass* p = a0->m_parent; p; p = p->m_parent) n += p->m_numDeclaredMembers; int local = a1 - n; const hkClass* c = a0; do { local += c->m_numDeclaredMembers; if (local >= 0) { return &c->m_declaredMembers[local]; } c = c->m_parent; } while (c); return &a0->m_declaredMembers[0]; }
}
