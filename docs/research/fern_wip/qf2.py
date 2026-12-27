from qf1 import *
o1['T']=[]
for x,y,z in itertools.product('qr',repeat=3):
  for pp in ('(const char*)path','s.nm.s'):
    o1['T']+=['S* o = %s->s; %s->s = &s; fn_00acc2d0(t, %s, a, b, %s); %s->s = o; return s.er;'%(x,x,y,pp,z),'S* const o = %s->s; S* n = &s; %s->s = n; fn_00acc2d0(t, %s, a, b, %s); %s->s = o; return s.er;'%(x,x,y,pp,z),'{ Sw w(%s, &s); fn_00acc2d0(t, %s, a, b, %s); } return s.er;'%(x,y,pp)]
o1['Q']=['Q_tw* r = (Q_tw*)q;','Q* r = q;']
o1['SI']=['S s = {0};','S s; __builtin_memset(&s, 0, sizeof(s));','const void* pt = path; S s = {0};','S s = {0}; const void* pt = path;']
h=h.replace('struct T;','struct T { u32 z[32]; };',1)
o1['PO']=['@PT path, const void* p']
h=h.replace('S s = {0};','@SI')
tw=['T* t','T_tw* t0']
o1['TT']=['T* t','T_tw* t0']; h=h.replace('int f(T* t,','struct T_tw : T {};\nint f(@TT,')
o1['AA']=['void* a, void* b','const void* a0, const void* b0','void* a, const void* b0','const void* a0, void* b']; h=h.replace('void* a, void* b, @PT','@AA, @PT')
def g2(c):
    x=h.replace('@SI',c['SI'])
    for k in ('AA','TT','PO','O','PT','Q','N0','N1','T'): x=x.replace('@'+k,c[k]) if k!='PO' else x
    pre='' 
    if 't0' in c['TT']: pre+='T* t = t0; '
    if 'a0' in c['AA']: pre+='void* a = (void*)a0; '
    if 'b0' in c['AA']: pre+='void* b = (void*)b0; '
    i=x.rindex('int f('); j=x.index('{',i)
    return x[:j+1]+' '+pre+x[j+1:]
o1.pop('PO')
if __name__=='__main__': 
  o1['PT']=o1['PT'][1:]+o1['PT'][:1]; desc(a,o1,g2,100)
