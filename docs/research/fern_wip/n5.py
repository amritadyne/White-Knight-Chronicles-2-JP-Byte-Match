from hj import *
T=float(sys.argv[1]); W=sys.argv[2:]
RA=['int n = --a.m_size; a.m_data[i] = a.m_data[n];','a.m_size--; a.m_data[i] = a.m_data[a.m_size];','int n = a.m_size - 1; a.m_size = n; a.m_data[i] = a.m_data[n];','a.m_data[i] = a.m_data[--a.m_size];','int n = a.m_size - 1; a.m_data[i] = a.m_data[n]; a.m_size = n;','a.removeAt(i);','a.rm(i);']
if 'a' in W:
    for k,ad in enumerate(('00e6d880','00e6d8f8','00e6d970','00e6d9e8')):
        import subprocess
        off={'00e6d880':8,'00e6d8f8':44}.get(ad)
        t=bat.target(ad); m=[re.match(r'lwzu r\d+,(\d+)\(',x) for x in t]; off=[int(x[1]) for x in m if x][0]
        r=go(ad,'._ZN2PS1gEi','''template <class T> struct Arr : hkArray<T> { void rm(int i) { @{rm} } };
struct PS : hkReferencedObject { u32 z[%d]; Arr<hkReferencedObject*> m; void g(int i); };
void PS::g(int i) { @{B} }'''%((off-8)//4),dict(rm=[x.replace('a.','this->') for x in RA[:5]],B=['m[i]->removeReference(); Arr<hkReferencedObject*>& a = m; @{R}','Arr<hkReferencedObject*>& a = m; a[i]->removeReference(); @{R}','hkReferencedObject* o = m[i]; o->removeReference(); Arr<hkReferencedObject*>& a = m; @{R}','Arr<hkReferencedObject*>& a = m; hkReferencedObject* o = a[i]; o->removeReference(); @{R}'],R=RA),T)
if 'b' in W:
    go('00d91960','x','',{},1) if 0 else None
