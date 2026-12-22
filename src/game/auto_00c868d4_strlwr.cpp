#include "wkc2.h"

extern "C" {

inline char toLower(char c) { return (c >= 'A' && c <= 'Z') ? c - 'A' + 'a' : c; }
char* fn_00c87188(char* a0) {
    for (int i = 0; a0[i] != 0; ++i) {
        a0[i] = toLower(a0[i]);
    }
    return a0;
}

}
