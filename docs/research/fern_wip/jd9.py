from jd6 import *; from cds import *
t=open(S+'/hp/jd7.cpp').read(); init('00df32f0',t)
o=re.search(r'struct M0 \{.*\n',t).group(0); print(o)
M=[]
F='u32 z[68]; void* m_280; u32 q;'
for lv in (2,3,4):
 for pure in ('virtual ~%s();','virtual ~%s() {}'):
  for place in range(lv):
   for how in ('mil','body'):
    for ro in (0,1):
     c=''
     for i in range(lv):
      n='M%d'%i if i<lv-1 else 'Mk'; b=(' : M%d'%(i-1) if i else (' : hkReferencedObject' if ro else ''))
      mem=(F if i==place else ''); 
      if place==0 and i==0: mem=F
      zz='u32 zz; ' if i==0 and not ro else ('' )
      ini=(' : m_280(0)' if i==place and how=='mil' else ''); bd=('m_280 = 0; ' if i==place and how=='body' else '')
      if ro and i==0: ini=(ini+', hkReferencedObject(hkFinishLoadedObjectFlag())') if 0 else ini
      d=(pure if i<lv-1 else 'virtual ~%s();')%n
      c+='struct %s%s { %s%s %s()%s { %s} %s virtual void m0(); }; '%(n,b,zz,mem if not(ro) else mem.replace('68','67') if place==i else mem,n,ini,bd,d)
     M.append((t.replace(o,c+'\n'),(lv,pure[-3:],place,how,ro)))
ev(M,out='hp/jd9',top=8); raw(open(S+'/hp/jd9.cpp').read(),n=0,m=40)
