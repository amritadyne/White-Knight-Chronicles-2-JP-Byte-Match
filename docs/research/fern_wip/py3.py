import py2
from py2 import *
h=h.replace('void f(T* t)','static inline bool ck(Op* o) { return (o->st & 0x200) != 0; }\n@Fn(T* t)').replace('u8* p; s64','u8* p; s64')
Cs=[];
for d in ('s64 d = tm - (*pp)->dl; ',):
  for x in ('old != pri','pri != old'):
    for y in ('bd < d','d > bd'):
      for z in ('hd == best','best == hd'):
        for b in ('best = pp; bd = d;','bd = d; best = pp;'):
          Cs+=[f'{d}if ({x} || {y} || {z}) {{ {b} }}', f'{d}if ({x}) {{ {b} }} else if ({y} || {z}) {{ {b} }}', f'bool ch = {x}; {d}if (ch || {y} || {z}) {{ {b} }}', f'{d}bool g = {x} || {y} || {z}; if (g) {{ {b} }}']
o1['C']=Cs
Rs=['s8 old = pri; if (fn_00ad0428(t, o, &pri, &cnt, &tm, buf)) { @C } @E','s8 old = pri; bool r = fn_00ad0428(t, o, &pri, &cnt, &tm, buf); if (r) { @C } @E','s8 old = pri; if (!fn_00ad0428(t, o, &pri, &cnt, &tm, buf)) goto nx; { @C } nx: @E','s8 old = pri; if (fn_00ad0428(t, o, &pri, &cnt, &tm, buf) != false) { @C } @E']
Ws=[]
for c in ('while (*pp)','for (; *pp != 0; )','while (likely(*pp != 0))','if (*pp) for (;;)'):
  for b in ('Op* o; while (likely((o = *pp) != 0) && unlikely((o->st & 0x200) != 0)) { @M } if (o == 0) break;','Op* o; while (likely((o = *pp) != 0) && unlikely(ck(o))) { @M } if (o == 0) break;','Op* o; for (;;) { o = *pp; if (unlikely(o == 0)) goto end; if (likely((o->st & 0x200) == 0)) break; @M }','Op* o = *pp; while (likely(o != 0) && unlikely((o->st & 0x200) != 0)) { @M o = *pp; } if (o == 0) break;'):
    for r in Rs: Ws.append(c+' { '+b+' '+r+(' if (*pp == 0) break;' if '(;;)' in c else '')+' }'+(' end:;' if 'goto end' in b else ''))
o1['W']=Ws
o1['M']=['*pp = o->nx; o->nx = can; can = o;','Op* n = o->nx; *pp = n; o->nx = can; can = o;','ps(&can, tk(pp));','Op* k = tk(pp); k->nx = can; can = k;','*pp = o->nx; ps(&can, o);']
o1['Fn']=['void f']
o1['F']=[]
for z,u in (('bool z = can == 0;','!likely(z)'),('bool z = can == 0;','unlikely(!z)'),('bool z = can != 0;','unlikely(z)'),('u8 z = can == 0;','unlikely(!z)'),('u8 z = can == 0;','unlikely(z == 0)'),('bool z = !can;','unlikely(!z)')):
  for m in ('if (best != hd && best != 0) fn_00ad0674(t, tk(best));','if (hd != best && best) { Op* w = *best; *best = w->nx; w->nx = 0; fn_00ad0674(t, w); }'): o1['F'].append(f'{z} {m} if ({u}) fn_00ad54e4(t, can);')
I=o1['I']; o1['I']=I[2:]+I[:2]+[x.replace('Op* can = 0;','').replace('s8 pri','Op* can = 0; s8 pri') for x in I]+[x.replace('Op** best = 0; s64 bd = 0; Op* can = 0;',y) for x in I for y in ('s64 bd = 0; Op** best = 0; Op* can = 0;','Op* can = 0; Op** best = 0; s64 bd = 0;','s64 bd = 0; Op* can = 0; Op** best = 0;')]
def g3(c):
    s=h
    for k in ('Fn','Nt','A','I','H','W','M','C','E','F'): s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': 
    import sys
    desc(a,o1,g3,int(sys.argv[1]))
