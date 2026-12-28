exec(open('build/menu/hand.py').read())
P=lambda n: 'static char pad_@A[%d]; extern "C" void* stub_pad_@A() { return pad_@A; } '%n
F=('-O2','-O2 -fno-tree-ter','-O2 -fno-strict-aliasing','-O2 -fno-tree-pre')
S='extern "C" { u32 fn_000769b4(const char*, const char*, int, int, int, int); u32 fn_00bc86f0(const char*, const char*, int, int, int, int); extern char g_@A_9[]; } '
def h(n,fn='fn_000769b4'): return '%s(g_@A_9, "%s", 0, -1, 0, 0)'%(fn,n)
def tab(names,fn='fn_000769b4'): return '{'+', '.join(h(x,fn) for x in names)+'}'
B='fn_00bc86f0'
KK='struct KK { u32 a, b, c, d; }; extern "C" { extern KK g_@A_1; int fn_00bc8710(const char*); } inline int len(const char* s) { @{return s ? fn_00bc8710(s) : 0;@|if (!s) return 0; return fn_00bc8710(s);@} } inline int slen(const char* s) { return __builtin_strlen(s); } '
AR=KK+'struct K2 { const char* n; int t; int a; int b; KK k; K2(const char* x, int y) @{{ n = x; b = 0; t = y; a = 0; k = g_@A_1; }@|{ n = x; b = 0; a = 0; t = y; k = g_@A_1; }@|: n(x), t(y), a(0), b(0), k(g_@A_1) {}@} K2(const char* x) @{: n(x), t(len(x)), a(0), b(0), k(g_@A_1) {}@|{ n = x; b = 0; t = len(x); a = 0; k = g_@A_1; }@|{ n = x; b = 0; a = 0; t = len(x); k = g_@A_1; }@|{ t = len(n = x); b = 0; a = 0; k = g_@A_1; }@} }; '
# argument table of the text formatter: {name, length of the name, type, value} x N + four colours
AT='struct KK { u32 a, b, c, d; }; extern "C" { extern KK g_@A_1; } struct A { const char* n; int len; int ty; int v; A(const char* x, int l, int y) @{: n(x), len(l), ty(y), v(0) {}@|{ n = x; len = l; ty = y; v = 0; }@|{ v = 0; n = x; len = l; ty = y; }@} }; template<int N> struct AT { A a[N]; KK k; }; '
FMT='extern "C" { void fn_0007a2cc(void*, const void*, void*, int, int, char, char, char); void fn_00bc8780(void*, const void*, void*, int, int, char, char, char); } '
# n bytes of read-only data before the function's own constants
PC=lambda n: 'static const u32 padc_@A[%d] = {1, 2, 3, 4}; extern "C" const void* stub_padc_@A() { return padc_@A; } '%(n//4)
