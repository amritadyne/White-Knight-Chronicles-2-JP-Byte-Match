#include "wkc2.h"
struct T_; struct hkRO;
struct Node { void* (*m_0)(); Node* m_4; void** m_8; Node(void** b, void* (*a)()) { m_0 = a; m_8 = b; m_4 = head; head = this; } static Node* head; };
extern T_* inst_00fd3bc4;
T_* create_00fd3bc4();
struct S_00fd3bc4 { static T_* s_inst; };
Node n_00fd3bc4((void**)&S_00fd3bc4::s_inst, (void*(*)())create_00fd3bc4);
