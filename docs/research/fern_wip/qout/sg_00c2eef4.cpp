// flags: -O2
#include "wkc2_gstring.h"

// std::string::_Tidy.
extern "C" void fn_00c2eef4(Ss* s, bool built, u32 n) { s->tidy(built, n); }
