/* Runs an initialiser once, guarded by a lock. */
typedef unsigned long long u64; typedef unsigned int u32;
struct lwmutex { u32 word[6]; };
int sys_lwmutex_lock(struct lwmutex*, u64);
int sys_lwmutex_unlock(struct lwmutex*);
void fn_00b8fb88(void) __attribute__((noreturn));
static struct lwmutex g_015526b8 __attribute__((aligned(8)));
void fn_00b9c544(int* once, void (*init)(void)) {
    if (*once == 0) {
        if (sys_lwmutex_lock(&g_015526b8, 0)) fn_00b8fb88();
        if (*once == 0) {
            init();
            *once = 2;
        }
        if (sys_lwmutex_unlock(&g_015526b8)) fn_00b8fb88();
    }
}
