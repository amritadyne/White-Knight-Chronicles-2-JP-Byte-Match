exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
hh='extern "C" { extern const u16* g_01435078_[]; int fn_00bcb570(const char*, char**, int); int fn_00aa809c(char**, const char*, int); extern const char g_01205590_[]; }\n'+stub('u32','stub_00aa82f4','const char*, char*, int, const char*')
IS='static inline int num(const char* b) { for (; *b; b++) { int c = *b; if (!(g_01435078_[0][c] & 32) && c != 45 && c != 43 && c != 46) return 0; } return 1; }\nstatic inline int num2(const char* b) { while (*b) { if (!(g_01435078_[0][(int)*b] & 32) && *b != 45 && *b != 43 && *b != 46) return 0; b++; } return 1; }\nstatic inline int val(char** t, const char* b, int d) { if (num2(b)) return fn_00bcb570(b, 0, 10); return fn_00aa809c(t, b, d); }\n'
H0='char b[32]; u32 r = stub_00aa82f4(s, b, 32, g_01205590_); '
F1='const char* q = b; while (*q) { int c = *q; if (!(g_01435078_[0][c] & 32) && c != 45 && c != 43 && c != 46) goto x; q++; }'
for nm in ('num','num2'):
 O.append((hh+IS,H0+'if (b[0]) { if (NUM(b)) { if (o) *o = fn_00bcb570(b, 0, 10); } else if (o) *o = fn_00aa809c(t, b, d); } else if (o) *o = d; return r;'.replace('NUM',nm)))
 O.append((hh+IS,H0+'if (b[0] != 0) { int k = NUM(b); if (o) *o = k ? fn_00bcb570(b, 0, 10) : fn_00aa809c(t, b, d); } else { if (o) *o = d; } return r;'.replace('NUM',nm)))
 O.append((hh+IS,H0+'if (!b[0]) goto y; if (!NUM(b)) goto x; if (o) *o = fn_00bcb570(b, 0, 10); return r; y: if (o) *o = d; return r; x: if (o) *o = fn_00aa809c(t, b, d); return r;'.replace('NUM',nm)))
O.append((hh,H0+'if (!b[0]) goto y; %s if (o) *o = fn_00bcb570(b, 0, 10); return r; y: if (o) *o = d; return r; x: if (o) *o = fn_00aa809c(t, b, d); return r;'%F1))
O.append((hh+IS,H0+'if (o) *o = val(t, b, d); return r;'))
O.append((hh,H0+'int* p = o; int v = d; if (b[0]) { const char* q = b; do { int c = *q; if (!(g_01435078_[0][c] & 32) && c != 45 && c != 43 && c != 46) { if (p) *o = fn_00aa809c(t, b, d); return r; } q++; } while (*q); if (p) *o = fn_00bcb570(b, 0, 10); return r; } if (o) *o = v; return r;'))
A('00aa85ec','const char* s, int* o, char** t, int d','PKcPiPPci',O,'u32',1000)
