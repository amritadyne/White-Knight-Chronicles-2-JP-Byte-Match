// The C++ library's string errors: one original file.
#define GS_LIB
#define GS_AI inline __attribute__((always_inline))
#include "wkc2_gstring.h"

void Xb::xlen() { throw std::length_error("string too long"); }
void Xb::xran() { throw std::out_of_range("invalid string position"); }
