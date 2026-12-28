from swd import *
s=open('docs/research/fern_wip/insert_00bd4e7c.cpp').read()
c='(u16)m > pos'; assert s.count(c)==1
V={'base':s,'count':s.replace(c,'count > pos'),'int':s.replace(c,'(int)count > (int)pos'),
'usz':s.replace('u32 pos = 0; if (m != 0) {','u32 pos = 0; if (count != 0) {').replace(c,'count > pos'),
'm2':s.replace(c,'u32(count) > pos'),
'memb':s.replace('u16 count = used.count; u32 m = count;','const u16 count = used.count; const u32 m = count;').replace(c,'count > pos')}
if __name__=='__main__': sweep('00bd4e7c',V,'extern "C" int fn_00bd4e7c(',range(0,1021,60),S+'/bd4e.cpp')
