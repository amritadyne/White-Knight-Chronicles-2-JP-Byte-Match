// Copies a list of strings.
#include "wkc2.h"

extern "C" {

char* fn_00bc31f0(char*, const char*);

struct string_list_0064755c {
    char pad_0[146];
    u16 count;
    char text[8][128];
};

void fn_0064755c(string_list_0064755c* s, const char** text, u16 count) {
    s->count = count;
    for (int i = 0; i < s->count; i++) fn_00bc31f0(s->text[i], text[i]);
}

struct string_list_0072c0fc {
    char pad_0[150];
    u16 count;
    char text[8][128];
};

void fn_0072c0fc(string_list_0072c0fc* s, const char** text, u16 count) {
    s->count = count;
    for (int i = 0; i < s->count; i++) fn_00bc31f0(s->text[i], text[i]);
}

}
