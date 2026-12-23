// Clears three bytes and the high bits of the fourth.
#include "wkc2.h"

struct byte_flags {
    u8 f_0;
    u8 f_1;
    u8 f_2;
    u8 high : 5;
    u8 low : 3;
};

extern "C" {



void fn_0099cecc(byte_flags* s) {
    s->f_0 = 0;
    s->f_1 = 0;
    s->f_2 = 0;
    s->high = 0;
}

void fn_0099cef4(byte_flags* s) {
    s->f_0 = 0;
    s->f_1 = 0;
    s->f_2 = 0;
    s->high = 0;
}

}
