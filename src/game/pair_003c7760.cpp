#include "wkc2.h"

// Stops the sound the object plays, if its state is still "playing" (5 or 6).
extern "C" {
int fn_00035700(u32 handle);
int fn_00035ad4(u32 handle);
}

struct Voice {
    char pad_0[24];
    u32 handle;

    // The answer goes through a flag: with an early `return false`, GCC puts
    // the function's end last instead of behind the first test.
    inline bool valid() { return handle != -1; }
    inline bool playing() {
        bool on = false;
        if (valid())
            on = fn_00035700(handle) == 5 || fn_00035700(handle) == 6;
        return on;
    }
    inline void stop() {
        if (handle == -1)
            return;
        fn_00035ad4(handle);
        handle = -1;
    }
};
struct Owner {
    char pad_0[124];
    Voice voice;
};

extern "C" int fn_003c7760(Owner* a) {
    if (!a->voice.playing()) return 0;
    a->voice.stop();
    return 1;
}

