# hd.py ADDR...: Havok disassembly with call names, TOC constants and vtable owners inline (run in the main dir)
import sys,re,struct,os; sys.path.insert(0,'tools'); sys.path.insert(0,os.environ['S'])
import bat
from classgen import *
from unitof import unit
L=os.environ.get('WKC2_ROOT','.')+'/'
o=Original(); fs=load_functions(); T=toc_bases(o)
N={}
for f in ('symbols_hk.txt','symbols_cls.txt','symbols_gen.txt','symbols.txt'):
    for l in open(L+'config/'+f):
        p=l.split()
        if len(p)>=2 and len(p[0])==8: N[int(p[0],16)]=(p[-1] if ':' not in p[-1] else p[-1].split(':')[-1],p[-1].split(':')[0])
def near(a):
    return Counter(t for k,t in T.items() if abs(k-a)<0x8000).most_common(1)[0][0]
def rd(v,n=4):
    try: return o.read(v,n)
    except Exception: return b''
def desc(v):
    d=rd(v,48)
    if not d: return '%08x'%v
    x=d.split(b'\0')[0]
    if len(x)>3 and all(31<c<127 or c==10 for c in x): return '"%s"'%x.decode()[:50]
    # vtable? first word points to descriptor in opd
    w=struct.unpack('>I',d[:4])[0]; q=rd(w,8)
    if len(q)==8:
        c=struct.unpack('>I',q[:4])[0]
        if c in fs: return 'VT%08x<%s>'%(v,unit(c))
    if v in fs or w in fs: return 'fnptr %08x'%w
    try: f=struct.unpack('>4f',d[:16]); fl=' '.join('%g'%z if (1e-7<abs(z)<1e9 or z==0) else '?' for z in f)
    except Exception: fl=''
    return '%08x[%s]'%(v,fl)
for s in sys.argv[1:]:
    a=int(s,16); n=fs[a]; n=n if isinstance(n,int) else n[0]; t=T.get(a) or near(a); out=[]
    for x,i in bat.parse(bat.dump('orig/EBOOT.elf',a,a+n)):
        i=re.sub(r'\s*#.*','',i)
        if re.match(r'(std|ld) r(1[4-9]|2[0-9]|3[01]),\d+\(r1\)|nop|m[tf]lr|ld r2,40',i): continue
        m=re.match(r'(\w+) (\w+),(-?\d+)\(r2\)',i)
        if m:
            q=rd(t+int(m[3]))
            if q: i='%s %s=%s'%(m[1],m[2],desc(struct.unpack('>I',q)[0]))
        m=re.match(r'bl? 0x([0-9a-f]+)$',i)
        if m:
            c=int(m[1],16)
            if not a<=c<a+n: i=i.split()[0]+' %x'%c+'{%s}'%(N[c][0][:60] if c in N else '?'+unit(c))
            else: i='b '+m[1][-3:]
        i=re.sub(r'0x[0-9a-f]*([0-9a-f]{3})$',r'\1',i)
        out.append('%x %s'%(x&0xfff,i))
    print('%08x (%x) %s %s: '%(a,n,unit(a),N.get(a,'')),'; '.join(out))
