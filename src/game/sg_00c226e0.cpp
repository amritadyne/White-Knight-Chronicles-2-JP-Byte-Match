// flags: -O2
#include "wkc2_gstring.h"

// std::string::string(const char*).
extern "C" void fn_00c226e0(Ss* s, const char* q) { s->tidy(); s->assign(q); }
