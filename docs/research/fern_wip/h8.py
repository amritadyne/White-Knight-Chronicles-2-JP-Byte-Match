import h7; from h7 import *
import fam
AVS={'a':fam.AVP,
'b':'bool at(const T& x) { if (n < cap) { T* q = d + n; if (q) new (q) T(x); n++; return true; } return false; } void push(const T& x) { if (!at(x)) { rsv(n + 4); at(x); } } ',
'c':'bool at(const T& x) { if (n < cap) { new (&d[n]) T(x); n++; return true; } return false; } bool push(const T& x) { if (at(x)) return true; rsv(n + 4); return at(x); } ',
'd':'bool at(const T& x) { if (n >= cap) return false; new (&d[n]) T(x); n++; return true; } bool push(const T& x) { if (at(x)) return true; rsv(n + 4); return at(x); } ',
'e':'bool at(const T& x) { if (n < cap) { T* q = &d[n]; new (q) T(x); ++n; return true; } return false; } void push(const T& x) { if (at(x)) return; rsv(n + 4); at(x); } ',
'f':'void add(const T& x) { new (&d[n]) T(x); n++; } void push(const T& x) { if (n < cap) { add(x); return; } rsv(n + 4); if (n < cap) add(x); } ',
'g':'T* at(const T& x) { if (n < cap) { T* q = new (&d[n]) T(x); n++; return q; } return 0; } T* push(const T& x) { T* q = at(x); if (!q) { rsv(n + 4); q = at(x); } return q; } ',
'h':'int at(const T& x) { if (n < cap) { new (&d[n]) T(x); return n++; } return -1; } int push(const T& x) { int k = at(x); if (k < 0) { rsv(n + 4); k = at(x); } return k; } ',
'i':'bool at(const T& x) { if (n < cap) { new (&d[n]) T(x); n++; return true; } return false; } bool push(const T& x) { if (n >= cap) { rsv(n + 4); return at(x); } return at(x); } ',
'j':'bool at(const T& x) { if (n < cap) { new (&d[n]) T(x); n = n + 1; return true; } return false; } void push(const T& x) { if (n < cap) { new (&d[n]) T(x); n++; } else { rsv(n + 4); at(x); } } '}
if __name__=='__main__':
    flags(['-O3'])
    x='00c785b4'; s=F[x][0][1]; assert fam.AVP in s
    go(x,[(k,s.replace(fam.AVP,v)) for k,v in AVS.items()],20,45)
    x='00c6ffa0'; print([l for l,_ in F[x]]); 
    go(x,[(l+k,s.replace(fam.AVP,v)) for l,s in F[x] if l in '1235' for k,v in AVS.items()],20,45)
    x='00aef484'; V=[]
    for l,s in F[x]:
        V.append((l,s)); V.append((l+'r',s.replace('Op c, d; u8 e;','Op c; Op d; u8 e;').replace('T::T() : e(1)','T::T() : d(0), c(0), e(1)')))
    a=F[x][0][1]
    V.append(('P',a.replace('Op c, d; u8 e;','struct P2 { Op a, b; } c; u8 e;')))
    V.append(('Q',a.replace('Op c, d; u8 e; T()','Op c, d; u8 e; void in() { h = new H(this); } T()').replace('h = new H(this); }\n//','in(); }\n//')))
    V.append(('B',a.replace('u8 e;','bool e;').replace('e(1)','e(true)')))
    V.append(('L',a.replace('struct T : L1 { Op c, d; u8 e;','struct L2 : L1 { Op c, d; virtual ~L2() {} };\nstruct T : L2 { u8 e;')))
    V.append(('M',a.replace('Ar<Op> a, b; L1() : h(0) {}','Ar<Op> a, b; u32 pad_[2]; u8 e; L1() : h(0), e(1) {}').replace('Op c, d; u8 e;','Op c, d;').replace('T::T() : e(1)','T::T()')))
    go(x,V,30,40)
