#include "wkc2.h"
struct T_; struct hkRO;
struct Node { void* (*m_0)(); Node* m_4; void** m_8; Node(void** b, void* (*a)()) { m_0 = a; m_8 = b; m_4 = head; head = this; } static Node* head; };
extern T_* inst_00fd372c;
T_* create_00fd372c();
struct S_00fd372c { static T_* s_inst; };
Node n_00fd372c((void**)&S_00fd372c::s_inst, (void*(*)())create_00fd372c);
