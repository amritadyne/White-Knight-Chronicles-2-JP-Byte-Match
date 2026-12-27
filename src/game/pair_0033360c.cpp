#include "wkc2.h"
struct S { char p[8]; u16 k; };
extern "C" const char* fn_0033360c(S* s) { switch (s->k) { case 0: return "NONE"; case 1: return "SETUP"; case 2: return "RUN"; case 3: return "STOP"; default: return "???"; } }
