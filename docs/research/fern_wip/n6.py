import n3; from n3 import *
o=[(l,s) for l,s in F['00af887c'] if l[1]!='A']; F.clear()
for l,s in o:
    s=s.replace('T& operator[](u32 i)','T& operator[](int i)').replace(R['n'],R['c'])
    F.setdefault('00af887c',[]).append((l,s))
    F['00af887c'].append((l+'t',s.replace('Ds& o = a[i];','Ds& o = t->a[i];').replace('Pn<Ds>& a = t->a; ','')))
if __name__=='__main__': main()
