from nb import *
E=[]
A='static inline void sw$(Q$* q, void* p)'; s=src('00b590c4')[1]; print(A in s.replace('00b590c4','00b585a0'))
for ty in ['u8','int','u32']:
  for sm in ['k','(u8)k']:
    x=[('void fn_00b78d88(void*, Sm$*)','void fn_00b78ec0_(void*, u8, Sm$*) __asm__("fn_XX")')]
    E.append((ty,sm))
