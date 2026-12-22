#include "wkc2.h"

extern "C" {

inline char toUpper(char c) { return (c >= 'a' && c <= 'z') ? c - 'a' + 'A' : c; }
char* fn_00c877d8(char* a0) {
    for (int i = 0; a0[i] != 0; ++i) {
        a0[i] = toUpper(a0[i]);
    }
    return a0;
}

}
