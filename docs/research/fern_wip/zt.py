import bat
H='''struct Nm { const char* s; u32 h; }; struct V { void* a; void* b; void* c; s64 d; void* e; }; extern V nv __asm__("lbl_0153d210"); extern "C" { u32 fn_00aceee0(const char*); void g(void*); }
'''
T={
'agg':'struct Nm2 : Nm { Nm2() { s = 0; h = fn_00aceee0(0); } }; struct V2 : V { V2() { a = nv.a; b = nv.b; c = nv.c; d = nv.d; e = nv.e; } }; struct R { int ty, er; Nm2 nm; V2 v; s64 a, b, c, d; const char* p; u16 k; }; int f(int n, const char* q) { R r = { 0 }; g(&r); r.ty = 10; r.nm.s = q; r.nm.h = fn_00aceee0(q); g(&r); return 0; }',
'val':'struct Nm2 : Nm { Nm2() { s = 0; h = fn_00aceee0(0); } }; struct V2 : V { V2() { a = nv.a; b = nv.b; c = nv.c; d = nv.d; e = nv.e; } }; struct R { int ty, er; Nm2 nm; V2 v; s64 a, b, c, d; const char* p; u16 k; }; int f(int n, const char* q) { R r = R(); g(&r); r.ty = 10; r.nm.s = q; r.nm.h = fn_00aceee0(q); g(&r); return 0; }',
'bas':'struct RB { int ty, er; Nm nm; V v; s64 a, b, c, d; const char* p; u16 k; }; struct R : RB { R() : RB() { nm.s = 0; nm.h = fn_00aceee0(0); v = nv; } }; int f(int n, const char* q) { R r; g(&r); r.ty = 10; r.nm.s = q; r.nm.h = fn_00aceee0(q); g(&r); return 0; }',
'bas2':'struct Nm2 : Nm { Nm2() { s = 0; h = fn_00aceee0(0); } }; struct V2 : V { V2() { a = nv.a; b = nv.b; c = nv.c; d = nv.d; e = nv.e; } }; struct RB { int ty, er; Nm2 nm; V2 v; s64 a, b, c, d; const char* p; u16 k; }; struct R : RB { R() : RB() { } }; int f(int n, const char* q) { R r; g(&r); r.ty = 10; r.nm.s = q; r.nm.h = fn_00aceee0(q); g(&r); return 0; }',
'mem':'struct Nm2 : Nm { Nm2() { s = 0; h = fn_00aceee0(0); } }; struct V2 : V { V2() { a = nv.a; b = nv.b; c = nv.c; d = nv.d; e = nv.e; } }; struct RB { int ty, er; Nm2 nm; V2 v; s64 a, b, c, d; const char* p; u16 k; }; struct R { RB r; R() : r() { } }; int f(int n, const char* q) { R r; g(&r); r.ty = 10; r.nm.s = q; r.nm.h = fn_00aceee0(q); g(&r); return 0; }',
}
for k,v in T.items():
    src=H+v+'\n// as ._Z1fiPKc 00ab8688\n'
    r=bat.score([src],0x00ab8688,None,['-O2']) if 0 else None
    from ce import err
    import bat as b, subprocess
    open('build/try/zt.cpp','w').write(b.PRE+src)
    q=subprocess.run(['python3','tools/try.py','build/try/zt.cpp','-d','-O2'],capture_output=True,text=True)
    print('==',k,(q.stdout+q.stderr)[:2600] if k=='agg' else '')
