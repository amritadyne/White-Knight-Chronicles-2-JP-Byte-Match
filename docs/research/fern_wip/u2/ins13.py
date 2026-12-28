from ins12 import *
from ins5 import sh
s6=Y['cl']; X.clear()
H='{ u32 half = (hi - lo) >> 1; mid = lo + half; }'; I='for (int i = 0; i < size - 1; i++) {'
X['b']=s6
X['h3']=rp(s6,(H,'mid = (hi - lo) >> 1; mid += lo;'))
X['h5']=rp(s6,(H,'mid = lo; mid += (hi - lo) >> 1;'))
X['h9']=rp(s6,(H,'mid = lo + ((hi - lo) >> 1);'))
X['h10']=rp(s6,(H,'mid = (lo + hi - lo) >> 1;'))
X['h11']=rp(s6,(H,'const u32 half = (hi - lo) / 2u; mid = int(lo + half);'))
X['h12']=rp(s6,(H,'u32 half = (hi - lo) >> 1; mid = half + lo;'))
X['i1']=rp(s6,(I,'int last = size - 1; for (int i = 0; i < last; i++) {'))
X['i6']=rp(s6,(I,'for (int i = 0, k = 0; i < size - 1; i++) {'))
X['i7']=rp(s6,(I,'int i = 0; while (i < size - 1) { i++;'))
X['i8']=rp(s6,(I,'for (int i = 0; i < this->n2() - 1; i++) {'),(R0,R0+' u16 n2() const { return size; }'))
X['i9']=rp(s6,(I,'for (int i = 0; i < this->n2() - 1; i++) {'),(R0,R0+' const u16& n2() const { return size; }'))
X['i10']=rp(s6,(I,'for (int i = 0; i < (int)size - 1; ++i) {'))
X['i11']=rp(s6,(I,'for (int i = 1; i < size; i++) {'))
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for z in ex.map(det,X): print(*z[:3])
    sh('b',s6)
    R=sweep('00bd4e7c',{'b':s6},'struct mem_group',range(0,1021,8),S+'/bd4e.cpp',top=2)
    print(sorted(set(v for v,_,_ in R)))
