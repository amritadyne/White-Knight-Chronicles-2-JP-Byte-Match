from qt import *; import sys,time
def rp(s,*p):
    for a,b in p:
        assert a in s,a; s=s.replace(a,b)
    return s
B=frm('do','x')
NU={'base':B,'ji':rp(B,('int i, j;','int j, i;')),'jd':rp(B,('i = h; j = d;','j = d; i = h;')),'cm':rp(B,('T m = a','const T m = a')),
'y':frm('do','y'),'mfirst':rp(B,('i = h; j = d; { T m = a[(d + h) >> 1];','{ T m = a[(d + h) >> 1]; i = h; j = d;')),
'dh':rp(B,('while (j < h)','while (d < h)')),'eo':rp(B,('int i, j;','int i, j; T e;'),('T e = x;','e = x;')),'mo':rp(B,('int i, j;','int i, j; T m;'),('{ T m = a','{ m = a')),
'pp':rp(B,('j++;','++j;'),('i--;','--i;')),'in':rp(B,('int i, j;',''),('i = h; j = d;','int i = h; int j = d;'),('while (j < h)','while (d < h)')),'jin':rp(B,('int i, j;',''),('i = h; j = d;','int j = d; int i = h;'),('while (j < h)','while (d < h)')),
'mr':rp(B,('T m = a[(d + h) >> 1];','const T& mm = a[(d + h) >> 1]; T m = mm;')),'ce':rp(B,('T e = x','const T e = x'))}
def mo(b): return rp(b,('int i, j;','int i, j; T m;'),('{ T m = a','{ m = a'))
for l_ in ('do','goto'):
    for w_ in ('pl','x'): NU[l_[0]+w_]=frm(l_,w_); NU['m'+l_[0]+w_]=mo(frm(l_,w_))
NU['meo']=rp(mo(frm('do','pl')),('T m;','T m; T e;'),('T e = a[i]','e = a[i]'))
NU['mswf']='template <class T> static inline void sw(T& a, T& b) { T e = a; a = b; b = e; }\n'+rp(mo(frm('do','pl')),(E,'sw(a[i], a[j]);'))
NU['mswg']='template <class T> static inline void sw(T* a, int i, int j) { T e = a[i]; a[i] = a[j]; a[j] = e; }\n'+rp(mo(frm('do','pl')),(E,'sw(a, i, j);'))
for k_ in list(NU):
    if 'T m;' in NU[k_]: NU['a'+k_]=NU[k_].replace('T m;','T m __attribute__((aligned(16)));')
def full(a,op,b,lo=0,hi=1021,st=1):
    p,_=build(a,op,'do','x')
    with contextlib.redirect_stdout(io.StringIO()): r,R=sweep(a,[(p,b+Q)],lo,hi,st,0)
    k=min(range(len(r)),key=lambda i:r[i]); return r[k],lo+k*st,p
if __name__=='__main__':
    a,op=sys.argv[1],int(sys.argv[2])
    for n in sys.argv[3:]:
        t=time.time(); s,k,p=full(a,op,NU[n]); print(a,op,n,s,k,'%.0fs'%(time.time()-t),flush=True)
        if s==0:
            open(S+'/qs_%s.txt'%a,'w').write('%d,%s %d\n'%(op,n,k)); break
