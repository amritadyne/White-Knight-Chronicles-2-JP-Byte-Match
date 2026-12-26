from ng5 import *
F.clear()
from mam import main
from nd6 import SC
# 00b7578c atomic job queue, 00b755b4 detach, 00b76498 insert
H=SA+'''typedef long long s64;
static inline u64 ldarx(volatile u64* p) { u64 r; __asm__ volatile ("ldarx %0,0,%1" : "=r"(r) : "r"(p) : "memory"); return r; }
static inline bool stdcx(volatile u64* p, u64 v) { u64 r; __asm__ volatile ("stdcx. %1,0,%2" : "=r"(r) : "r"(v), "r"(p) : "cc", "memory"); return r; }
'''
