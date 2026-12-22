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
hkBool fn_00c931ac(const hkClass* a0) {
    const hkClass* c = a0;
    while (c->m_parent) {
        c = c->m_parent;
    }
    return c->m_numImplementedInterfaces != 0;
}

}
