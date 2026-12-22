#include "wkc2.h"
struct T_; struct hkRO;
struct Node { void* (*m_0)(); Node* m_4; void** m_8; Node(void** b, void* (*a)()) { m_0 = a; m_8 = b; m_4 = head; head = this; } static Node* head; };
extern T_* inst_00cf3040;
T_* create_00cf3040();
struct S_00cf3040 { static T_* s_inst; };
Node n_00cf3040((void**)&S_00cf3040::s_inst, (void*(*)())create_00cf3040);
