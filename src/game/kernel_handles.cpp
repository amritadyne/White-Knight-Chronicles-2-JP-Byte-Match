// Closes a kernel object once.
#include "wkc2.h"

struct kernel_handle {
    void* id;
    bool open;

    static int destroy(void* id) {
        register unsigned long long r3 __asm__("3") = (u32)id;
        register unsigned long long r11 __asm__("11") = 91;
        __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr",
                          "cr0", "cr1", "cr5", "cr6", "cr7", "memory");
        return r3;
    }

    int close() {
        int r = 0;
        if (open) r = destroy(id);
        open = false;
        return r;
    }
};

extern "C" {



void fn_00b37ff0(kernel_handle* s) {
    s->close();
}

void fn_00b38098(kernel_handle* s) {
    s->close();
}

void fn_00b385ac(kernel_handle* s) {
    s->close();
}

}
