// Sets one value of a table of bytes, four rows, or of the first three at once.
#include "wkc2.h"

extern "C" {



struct byte_table_0039a494 {
    char pad_0[12];
    u8 v[800];
};

void fn_0039a494(byte_table_0039a494* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[144 + i] = value;
        s->v[148 + i] = value;
        s->v[152 + i] = value;
    } else {
        s->v[144 + i + row * 4] = value;
    }
}

struct byte_table_0039a6ec {
    char pad_0[8];
    u8 v[800];
};

void fn_0039a6ec(byte_table_0039a6ec* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[160 + i] = value;
        s->v[164 + i] = value;
        s->v[168 + i] = value;
    } else {
        s->v[160 + i + row * 4] = value;
    }
}

struct byte_table_0039a944 {
    char pad_0[4];
    u8 v[800];
};

void fn_0039a944(byte_table_0039a944* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[176 + i] = value;
        s->v[180 + i] = value;
        s->v[184 + i] = value;
    } else {
        s->v[176 + i + row * 4] = value;
    }
}

struct byte_table_0039e3b0 {
    char pad_0[14];
    u8 v[800];
};

void fn_0039e3b0(byte_table_0039e3b0* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[704 + i] = value;
        s->v[708 + i] = value;
        s->v[712 + i] = value;
    } else {
        s->v[704 + i + row * 4] = value;
    }
}

struct byte_table_0039e608 {
    char pad_0[10];
    u8 v[800];
};

void fn_0039e608(byte_table_0039e608* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[720 + i] = value;
        s->v[724 + i] = value;
        s->v[728 + i] = value;
    } else {
        s->v[720 + i + row * 4] = value;
    }
}

struct byte_table_0039e860 {
    char pad_0[6];
    u8 v[800];
};

void fn_0039e860(byte_table_0039e860* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[736 + i] = value;
        s->v[740 + i] = value;
        s->v[744 + i] = value;
    } else {
        s->v[736 + i + row * 4] = value;
    }
}

struct byte_table_0039eab8 {
    char pad_0[2];
    u8 v[800];
};

void fn_0039eab8(byte_table_0039eab8* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[752 + i] = value;
        s->v[756 + i] = value;
        s->v[760 + i] = value;
    } else {
        s->v[752 + i + row * 4] = value;
    }
}

}
