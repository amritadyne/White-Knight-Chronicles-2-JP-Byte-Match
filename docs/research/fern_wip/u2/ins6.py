from ins4 import *
b=W['olhm']; X={'b':b}
H='{ u32 half = (hi - lo) >> 1; mid = lo + half; }'
X['h1']=rp(b,(H,'half = (hi - lo) >> 1; mid = lo + half;'),('u32 lo = 0;','u32 half; u32 lo = 0;'))
X['h2']=rp(b,(H,'half = (hi - lo) >> 1; mid = lo + half;'),('u32 lo = 0;','u32 lo = 0; u32 half;'))
X['h3']=rp(b,(H,'mid = (hi - lo) >> 1; mid += lo;'))
X['h4']=rp(b,(H,'mid = lo + (hi - lo) / 2;'))
X['h5']=rp(b,(H,'mid = lo; mid += (hi - lo) >> 1;'))
X['h6']=rp(b,(H,'u32 half = hi; half -= lo; half >>= 1; mid = lo + half;'))
X['h7']=rp(b,(H,'u32 half = (hi - lo) >> 1; half = lo + half; mid = half;'))
X['h8']=rp(b,(H,'int half = (hi - lo) >> 1; mid = (int)lo + half;'))
I='for (int i = 0; i < size - 1; i++) {'
X['i1']=rp(b,(I,'int last = size - 1; for (int i = 0; i < last; i++) {'))
X['i2']=rp(b,(I,'int i; for (i = 0; i < size - 1; i++) {'))
X['i3']=rp(b,('cache_entry* first = block->base;\n        cache_entry* e = first;','int i; cache_entry* first = block->base;\n        cache_entry* e = first;'),(I,'for (i = 0; i < size - 1; i++) {'))
X['i4']=rp(b,(I,'for (int i = 0; size - 1 > i; i++) {'))
X['i5']=rp(b,(I,'for (int i = 0; i + 1 < size; i++) {'))
X['ul1']=rp(b,(c,'(unsigned long)count > (unsigned long)pos'))
X['ul2']=rp(b,(c,'(unsigned long)count > pos'),('u32 pos = 0; if (m','unsigned long pos = 0; if (m'))
X['ul3']=rp(b,(c,'count > pos'),('u32 m = count; u32 pos = 0;','u32 m = count; unsigned long pos = 0;'))
X['ul4']=rp(b,('u32 m = count;','unsigned long m = count;'),(c,'count > pos'))
X['ul5']=rp(b,('u32 m = count;','int m = count;'),(c,'count > pos'))
X['ul6']=rp(b,('u32 m = count;','int m = count;'))
X['ul7']=rp(b,('u32 m = count;','unsigned long m = count;'))
X['ul8']=rp(b,('u16 count = used.count; u32 m','u32 count = used.count; u32 m'))
X['ul9']=rp(b,('u16 count = used.count; u32 m = count;','int m = used.count;'))
X['um']=rp(b,(c,'(u16)used.count > pos'))
if __name__=='__main__':
    sweep('00bd4e7c',X,'struct mem_group',(0,300,508),S+'/bd4e.cpp',top=2)
