// Script commands that hand back a value of the saved game: the value of the
// command's first or of its second argument, set as the result.
#include "wkc2.h"

struct save_file {
    char pad_0[264];
    void* f_108;
};

struct save_owner {
    char pad_0[8];
    save_file* file;
};

struct save_state {
    char pad_0[108];
    save_owner* owner;
};

struct save_holder {
    save_state* state;
};

struct command_result {
    u8 f_0;
};

struct script_command {
    u32 kind;
    u32 f_4;
    command_result result;
};

extern "C" {

extern save_holder g_save_holder;
void* fn_0003f9e4(script_command*);
void* fn_0003faac(script_command*);
void fn_0003fab4(void*, int);
int fn_003d92bc(void*, void*);
int fn_003dddb0(void*, void*);
int fn_003d8fbc(void*, void*);
int fn_003de174(void*, void*);
int fn_003d95c0(void*, void*);
int fn_003de2bc(void*, void*);
int fn_003d8dac(void*, void*);
int fn_003de09c(void*, void*);
int fn_003d90c4(void*, void*);
int fn_003de508(void*, void*);
int fn_003d8eb4(void*, void*);
int fn_003dcb6c(void*, void*);
int fn_003d8938(void*, void*);
int fn_003dd5f8(void*, void*);
int fn_003d8648(void*, void*);
int fn_003dca38(void*, void*);
int fn_003d8cac(void*, void*);
int fn_003de1c8(void*, void*);
int fn_003d8448(void*, void*);
int fn_003de004(void*, void*);
int fn_003d8748(void*, void*);
int fn_003ddf54(void*, void*);
int fn_003d8548(void*, void*);
int fn_003de8c0(void*, void*);
int fn_003e122c(void*, void*);
int fn_003e1440(void*, void*);
int fn_003e1494(void*, void*);
int fn_003e14d0(void*, void*);
int fn_003dee9c(void*, void*);
int fn_003deed8(void*, void*);
int fn_003df0b8(void*, void*);
int fn_003df0f4(void*, void*);
int fn_003df308(void*, void*);
int fn_003df344(void*, void*);
int fn_003df738(void*, void*);
int fn_003df774(void*, void*);
int fn_003d9bd8(void*, void*);
int fn_003dd1fc(void*, void*);
int fn_003d98d8(void*, void*);
int fn_003de268(void*, void*);
int fn_003d9edc(void*, void*);
int fn_003de214(void*, void*);
int fn_003d99e0(void*, void*);
int fn_003de734(void*, void*);
int fn_003d97d0(void*, void*);
int fn_003de55c(void*, void*);

int fn_00339c98(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = (short)fn_003dddb0(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = (short)fn_003d92bc(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033a97c(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = (short)fn_003de174(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = (short)fn_003d8fbc(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033b1f4(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = (short)fn_003de2bc(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = (short)fn_003d95c0(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033b718(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = (short)fn_003de09c(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = (short)fn_003d8dac(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033bfc0(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = (short)fn_003de508(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = (short)fn_003d90c4(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033c994(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = (short)fn_003dcb6c(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = (short)fn_003d8eb4(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_003399d0(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003dd5f8(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003d8938(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033a758(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003dca38(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003d8648(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033b0f4(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003de1c8(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003d8cac(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033b4f4(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003de004(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003d8448(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033bd9c(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003ddf54(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003d8748(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033c894(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003de8c0(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003d8548(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033a228(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    u8 v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003e1440(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003e122c(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033adc4(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    u8 v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003e14d0(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003e1494(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033b3f4(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    u8 v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003deed8(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003dee9c(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033bb60(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    u8 v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003df0f4(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003df0b8(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033c408(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    u8 v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003df344(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003df308(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033cddc(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    u8 v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = fn_003df774(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = fn_003df738(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_00339f60(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = (u8)fn_003dd1fc(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = (u8)fn_003d9bd8(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033aba0(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = (u8)fn_003de268(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = (u8)fn_003d98d8(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033b2f4(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = (u8)fn_003de214(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = (u8)fn_003d9edc(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033c1e4(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = (u8)fn_003de734(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = (u8)fn_003d99e0(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

int fn_0033cbb8(script_command* a, int count) {
    if (count != 2) return 0;
    save_owner* owner = g_save_holder.state->owner;
    if (!owner) return 0;
    if (!owner->file) return 0;
    void* save = owner->file->f_108;
    if (!save) return 0;
    int v;
    command_result* r;
    if (a->kind == 2) {
        r = &a->result;
        v = (u8)fn_003de55c(save, fn_0003faac(a));
    } else {
        r = &a->result;
        v = (u8)fn_003d97d0(save, fn_0003f9e4(a));
    }
    fn_0003fab4(r, v);
    return 1;
}

}
