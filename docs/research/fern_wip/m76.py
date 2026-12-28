from k3 import *
import os
S=os.environ['S']
print('-----')
SW=['static inline void sw(E& x, E& y) { E t = x; x = y; y = t; }\n','static inline bool sw(E& x, E& y) { E t = x; x = y; y = t; return 1; }\n']
E={'00c236ac':'struct E { union { u8 k; u16 w; }; u16 a, b; };\n','00c238b0':'struct E { union { u32 k; float f; }; u32 v; };\n'}
LT={'r':'static inline bool lt(const E& x, const E& y) { return x.k < y.k; }\n','i':'static inline int lt(const E& x, const E& y) { if (x.k < y.k) return 1; return 0; }\n','ii':'static inline bool lt(const E& x, const E& y) { if (x.k < y.k) return true; else return false; }\n','t':'static inline bool lt(const E& x, const E& y) { return x.k < y.k ? true : false; }\n','p':'static inline bool lt(E& x, E& y) { return !(x.k >= y.k); }\n','m':'static inline bool cs(E& x, E& y) { if (x.k < y.k) return false; sw(x, y); return true; }\n','m2':'static inline bool cs(E& x, E& y) { if (x.k >= y.k) { sw(x, y); return true; } return false; }\n','m3':'static inline void cs(E& x, E& y, bool& s) { if (x.k < y.k) return; sw(x, y); s = 1; }\n'}
IF={'a':'if (!lt(X, Y)) { sw(X, Y); s = 1; }','b':'if (lt(X, Y)) ; else { sw(X, Y); s = 1; }','c':'if (lt(X, Y)) continue; sw(X, Y); s = 1;','d':'if (lt(X, Y) == 0) { s = 1; sw(X, Y); }','e':'bool z = lt(X, Y); if (!z) { sw(X, Y); s = 1; }','f':'s |= cs(X, Y);','g':'if (cs(X, Y)) s = 1;','h':'cs(X, Y, s);'}
FW=['E* p = a; E* q = a + 1; for (int j = i + 1; j <= n; ++j, p = q, ++q) { IF }','E* p = a; E* q = a + 1; for (int j = i + 1; j <= n; ++j, p = q++) { IF }','E* p = a; for (int j = i + 1; j <= n; ++j) { E& x = *p; ++p; IG }','E* p = a; for (int j = i + 1; j <= n; ++j, ++p) { IH }']
BW=['E* p = e; E* q = e - 1; for (int j = n - 1; j >= i; --j, p = q, --q) { IF }','E* p = e; E* q = e - 1; for (int j = n - 1; j >= i; --j, p = q--) { IF }','E* p = e; for (int j = n - 1; j >= i; --j) { E& x = *p; --p; IG }','E* p = e; for (int j = n - 1; j >= i; --j, --p) { IH }']
OUT=['int i = 0; E* e = a + n - 2; --n; bool s; do { s = 0; FW if (!s) break; s = 0; --n; BW ++i; ++a; --e; } while (s);',
 'E* e = a + n - 2; --n; for (int i = 0; ; ++i, ++a, --e) { bool s = 0; FW if (!s) break; s = 0; --n; BW if (!s) break; }']
if __name__=='__main__':
 for wh in ('00c238b0',):
    fs=[];nm=[]
    for sw,l,f,b,o,c in itertools.product(range(2),LT,range(4),range(4),range(2),IF):
        if (l[0]=='m')!=(c in 'fgh') or (l=='m3')!=(c=='h'): continue
        if f!=b: continue
        def I(t,fw):
            if 'IF' in t: X,Y=('*p','*q') if fw else ('*q','*p')
            elif 'IG' in t: X,Y=('x','*p') if fw else ('*p','x')
            else: X,Y=('p[0]','p[1]') if fw else ('p[-1]','p[0]')
            z=IF[c].replace('X',X).replace('Y',Y)
            return '{ '+t.replace('IF',z).replace('IG',z).replace('IH',z)+' }'
        bd=OUT[o].replace('FW',I(FW[f],1)).replace('BW',I(BW[b],0))
        if wh=='00c236ac': s='extern "C" void @(void*, E* a, int n) { %s }\n'%bd
        else: s='extern "C" int @(void*, E* a, int n) { if (a == 0) return 0; if (n == 0) return 0; %s return 1; }\n'%bd
        fs.append(E[wh]+(SW[sw]+LT[l])+s); nm.append((sw,l,f,b,o,c))
    r=G(wh,fs,D=70,th=3); print(nm[r[1]])
    if r[0]==0: open(S+'/q3/sg_%s.cpp'%wh,'w').write('// Cocktail sort, smallest key first.\n'+r[3])
