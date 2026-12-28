from is1 import *
s=mk(); init('00e394b0',s)
i=s.index('extern "C" void fn_00e394b0'); hd=s[:i]; bd=s[i:]
b1=bd[bd.index('  { hA<L1*>& l'):bd.index('  for (int k')]; b2=bd[bd.index('  for (int k'):bd.index('  w->unlock')]
J=[]
for r0,r1 in itertools.product((0,1),(0,1,2)):
 for a48 in ('a->m_48.m_data[k]','a->m_48[k]','a->en()[k]'):
  for f in range(5):
   for g in (0,1):
    h=hd
    if r0: 
      z=h.index('struct hA'); h=h[:z]+h[z:].replace('i < m_size; i++) m_data','m_size > i; i++) m_data',1)
    B2=b2.replace('a->m_48[k]',a48)
    if g: B2=B2.replace('a->m_48.getSize()','a->m_48.m_size')
    if r1==1: B2=B2.replace('for (int k = 0;','const int z_ = 0; for (int k = z_;')
    if r1==2: h=h.replace('hA<En*> m_48; };','hA<En*> m_48; En* const* en() const { return m_48.m_data; } };')
    if 'en()' in a48 and r1!=2: continue
    fw='static inline void fa(Wo* w, Is* a) {\n%s}\n'%b1; fb='static inline void fb(Is* a) {\n%s}\n'%B2
    L='w->lock();'; U='w->unlock();'
    q={0:'extern "C" void fn_00e394b0(Wo* w, Is* a) { %s\n%s%s  %s }\n'%(L,b1,B2,U),
       1:fw+'extern "C" void fn_00e394b0(Wo* w, Is* a) { %s fa(w, a);\n%s  %s }\n'%(L,B2,U),
       2:fw+fb+'extern "C" void fn_00e394b0(Wo* w, Is* a) { %s fa(w, a); fb(a); %s }\n'%(L,U),
       3:fw+fb+'static inline void fc(Wo* w, Is* a) { fa(w, a); fb(a); }\nextern "C" void fn_00e394b0(Wo* w, Is* a) { %s fc(w, a); %s }\n'%(L,U),
       4:fw+fb+'struct Lk { Wo* w; Lk(Wo* x) : w(x) { w->lock(); } ~Lk() { w->unlock(); } };\nextern "C" void fn_00e394b0(Wo* w, Is* a) { Lk l(w); fa(w, a); fb(a); }\n'}[f]
    J.append((h+q+'// as .fn_00e394b0 00e394b0\n',(r0,r1,a48[-9:],f,g)))
ev(J,out='hp/is2',top=5); s=open(S+'/hp/is2.cpp').read(); raw(s,n=0,m=60)
