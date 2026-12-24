import sys,os,itertools,re,random
import ne3; from alt import alt
import mab
S=os.environ['S']
def src(a,i):
  t=open('build/try/sw/%s_%d.cpp'%(a,900+i)).read(); t=t[t.index('extern "C" void stub_any') if 'extern "C" void stub_any' in t else 0:]; return re.sub(r'\n// as.*','',t).rstrip()
FL=['addr','off','size','rc','w16','w20','lo','hi','next','prev','heap','w44','w48']
random.seed(7)
z1=src('00b89f90',173); 
os.system('python3 $S/ne3.py 00b89d40 >/dev/null 2>&1')
z2=src('00b89d40',6)
m=re.search(r'inline void init\(\) \{ (.*?) \}',z1).group(1)
m2=re.search(r'inline void init\(\) \{ (.*?) \}',z2).group(1)
def orders(cur):
  R=[cur,' '.join(x+' = 0;' for x in FL),' '.join(x+' = 0;' for x in ['w48']+FL[:-1]),' '.join(x+' = 0;' for x in FL[::-1])]
  c=[x for x in cur.split('; ')]; c=[x.rstrip(';')+';' for x in c]
  for i in range(len(c)):
    for j in range(len(c)):
      if i!=j:
        d=c[:]; d.insert(j,d.pop(i)); R.append(' '.join(d))
  return list(dict.fromkeys(R))
def opts(cur):
  O={'or':orders(cur),'how':['init','ctor','ctorb','ref']}
  for f,ts in (('addr',('u32','void*','int')),('off',('u32','int','void*')),('size',('u32','int')),('rc',('int','u32')),('w16',('u32','int','void*')),('w20',('u32','int','void*')),('lo',('u32','int')),('hi',('u32','int')),('w44',('u32','int','void*','Bk*')),('w48',('u32','int','void*','Bk*','bool','u8')),('heap',('Hp*','void*'))): O['t_'+f]=list(ts)
  return O
def common(t,o,cur):
  t=t.replace('u32 addr, off, size; int rc; u32 w16, w20, lo, hi; Bk* next; Bk* prev; Hp* heap; u32 w44, w48;','%s addr; %s off; %s size; %s rc; %s w16; %s w20; %s lo; %s hi; Bk* next; Bk* prev; %s heap; %s w44; %s w48;'%tuple(o['t_'+x] for x in ('addr','off','size','rc','w16','w20','lo','hi','heap','w44','w48')))
  t=t.replace(cur,o['or'])
  return t
def how(t,o):
  h=o['how']
  if h in('ctor','ctorb'):
    t=t.replace('b->init();','')
    t=t.replace('inline void init() {','inline Bk() {').replace('Bk* b = nb();','Bk* b = new Bk;')
    if h=='ctorb': 
      k=re.search(r'inline Bk\(\) \{ (.*?) \}',t).group(1); t=t.replace('inline Bk() { '+k+' }','inline Bk() : '+', '.join(x.split(' = ')[0]+'(0)' for x in k.rstrip(';').split('; '))+' {}')
  if h=='ref': t=t.replace('b->init();','{ Bk& r_ = *b; r_.init(); }')
  return t
T1='h->w4 = x; b->lo = base; h->cur = b; h->first = b; b->hi = base + size;'
assert T1 in z1
def b1(o): return how(common(z1,o,m),o).replace(T1,o['tl']).replace('void f(Hp* h, u32 base, u32 size, u32 x) {','void f(%s, u32 base, u32 size, u32 x) {%s'%(('Hp& h_',' Hp* h = &h_;') if 0 else ('Hp* h','')))
def b2(o):
  t=how(common(z2,o,m2),o); a='b->lo = a + size; b->hi = p->hi; p->hi = a; b->addr = a;'; assert a in t
  t=t.replace(a,o['tl']); e='b->w16 = h->w4; b->size = size;'; assert e in t; return t.replace(e,o['te'])
if __name__=='__main__':
  O1=opts(m); T=[x for x in T1.split('; ')]; T=[x.rstrip(';')+';' for x in T]
  O1['tl']=[T1]+[' '.join(p) for p in itertools.permutations(T)]
  if len(sys.argv)<2 or sys.argv[1]=='1': alt('00b89f90','P2Hpjjj',b1,O1,rounds=5,pairs=200)
  O=opts(m2); L=['b->lo = a + size;','b->hi = p->hi;','p->hi = a;','b->addr = a;']
  O['tl']=[' '.join(L)]+[' '.join(p) for p in itertools.permutations(L) if p.index('b->hi = p->hi;')<p.index('p->hi = a;')]
  O['te']=['b->w16 = h->w4; b->size = size;','b->size = size; b->w16 = h->w4;']
  if len(sys.argv)<2 or sys.argv[1]=='2': alt('00b89d40','P2Hpjj',b2,O,rounds=5,pairs=150)
