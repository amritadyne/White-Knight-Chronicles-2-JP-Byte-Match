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
const hkClassEnum* fn_00c92a38(const hkClass* a0, int a1) {
    int n = a0->m_numDeclaredEnums;
    for (const hkClass* p = a0->m_parent; p; p = p->m_parent) n += p->m_numDeclaredEnums;
    int local = a1 - n;
    const hkClass* c = a0;
    while (c) {
        local += c->m_numDeclaredEnums;
        if (local >= 0) {
            return &c->m_declaredEnums[local];
        }
        c = c->m_parent;
    }
    return &a0->m_declaredEnums[0];
}

}
