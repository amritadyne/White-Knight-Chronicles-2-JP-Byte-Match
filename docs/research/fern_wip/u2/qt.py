from qs3 import *
import io,contextlib,itertools
E='T e = a[i]; a[i] = a[j]; a[j] = e;'
def frm(loop,sw):
    s={'pl':E,'x':'T& x = a[i]; T e = x; x = a[j]; a[j] = e;','y':'T& y = a[j]; T e = a[i]; a[i] = y; y = e;'}[sw]
    h,t={'do':('do { i = h; j = d; {','d = j; } while (j < h); }'),'goto':('begin: i = h; j = d; {','if (j < h) { d = j; goto begin; } }')}[loop]
    return '''template <class T, class L> void quickSortRecursive(T* a, int d, int h, L less) { int i, j;
%s T m = a[(d + h) >> 1];
  do { while (less(a[j], m)) j++; while (less(m, a[i])) i--; if (i >= j) { if (i != j) { %s } i--; j++; } } while (j <= i); }
  if (d < i) quickSortRecursive(a, d, i, less); %s
'''%(h,s,t)
OP=['bool operator()(D a, D b)','bool operator()(const D& a, const D& b) const','hkBool operator()(D a, D b) const'];OP=['hkBool operator()(const D& a, const D& b)','hkBool operator()(D a, D b)','bool operator()(const D& a, const D& b)','hkBool operator()(const D& a, const D& b) const']
OP=OP+['bool operator()(D a, D b)','bool operator()(const D& a, const D& b) const','bool operator()(D a, D b) const']
FP='struct C5 { u32 z[5]; u32 k; };\n'
X={
'00e045b8':(FP+'typedef C5* D;\n','return a->k < b->k;'),
'00e00a60':(FP+'typedef C5* D;\n','return a->k < b->k;'),
'00d31e38':('struct C5 { u32 z[14]; int k; };\ntypedef C5* D;\n','return a->k < b->k;'),
'00dfa410':('struct D { u32 k, v; };\n','return a.k < b.k;'),
'00e6be80':(FP+'struct D { u32 v; C5* p; };\n','return a.p->k < b.p->k;'),
'00e8a9f0':('struct D { u16 k, v; };\n','return a.k < b.k;'),
'00da65c8':('typedef u32 D;\n','return a > b;'),
'00fc4598':('typedef float D;\n','return a > b;'),
'00da08e8':('struct D { float a, b, k; };\n','return a.k < b.k;'),
'00d32830':('struct D { u32 a; float k; };\n','return a.k - b.k > 0.0f;'),
'00d33038':('struct D { u32 a, b; float k; };\n','return a.k - b.k < 0.0f;'),
'00e75698':('struct D { u32 k; u32 v; };\n','return a.k < b.k || (a.k == b.k && a.v < b.v);'),
'00e8c270':('struct D { u16 k; u16 v; };\n','return a.k < b.k || (a.k == b.k && a.v < b.v);'),
}
BM='struct hkB2 { bool v; hkB2() {} hkB2(bool b) : v(b) {} operator bool() const { return v; } };\n#define hkBool hkB2\n'
OP+=['bool operator()(const C5* a, const C5* b)','hkBool operator()(const C5* a, const C5* b)','hkBool operator()(const C5* a, const C5* b) const']
def build(a,op,loop,sw):
    d,e=X[a]
    if op>=10: d=BM+d; op-=10
    return (d+'struct O { inline %s { %s } };\n'%(OP[op],e),frm(loop,sw)+Q)
OPS=[int(x) for x in os.environ.get('OPS','').split(',') if x]
if __name__=='__main__':
    import sys
    st=int(sys.argv[1])
    for a in sys.argv[2:]:
        c=list(itertools.product(OPS or range(len(OP)),('do','goto'),('pl','x')))
        with contextlib.redirect_stdout(io.StringIO()): r,R=sweep(a,[build(a,*x) for x in c],0,256,st,0)
        k=len(range(0,256,st)); B=[]
        for i,x in enumerate(c):
            q=min(range(i*k,i*k+k),key=lambda z:r[z]); B.append((r[q],x,(q-i*k)*st,len(R[q][1]) if r[q]<9999 else R[q][:200]))
        B.sort(key=lambda z:z[0]); print(a,len(bat.target(a)),B[:4],flush=True)
