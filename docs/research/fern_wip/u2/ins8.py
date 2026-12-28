from ins4 import *; import re
b=W['olhm']; X={'b':b}; HD='u16 count = used.count; u32 m = count;'
F='    void insert_index('
UP='static u32 upper(cache_entry* base, u16* t, u32 count, u32 key)'
X['s16']=rp(b,(c,'(u16)sc > pos'),(HD,HD+' s16 sc = count;'))
X['s16b']=rp(b,(HD,'s16 count = used.count; u32 m = (u16)count;'),(c,'(u16)count > pos'))
X['int']=rp(b,(HD,HD+' int ic = count;'),(c,'(u32)ic > pos'))
X['intu']=rp(b,(HD,HD+' int ic = count;'),(c,'(u16)ic > pos'))
X['st']=rp(b,('struct cache {','struct cnt { u16 v; cnt(u16 a) : v(a) {} operator u16() const { return v; } };\nstruct cache {'),(HD,HD+' cnt cc(count);'),(c,'cc > pos'))
X['st2']=rp(b,('struct cache {','struct cnt { u16 v; };\nstruct cache {'),(HD,HD+' cnt cc = { count };'),(c,'cc.v > pos'))
X['up16']=rp(b,(UP,UP.replace('u32 count','u16 count')),(c,'count > pos'))
X['up16m']=rp(b,(UP,UP.replace('u32 count','u16 count')))
X['uprf']=rp(b,(UP,UP.replace('u32 count','const u16& count')),('upper(block->base, t, m, key)','upper(block->base, t, count, key)'),(c,'count > pos'))
X['uprf2']=rp(b,(UP,UP.replace('u32 count','const u32& count')))
X['uprf3']=rp(b,(UP,UP.replace('u32 count','const u32& count')),(c,'count > pos'))
X['f16']=rp(b,('const u32& count, u32 key','u16 count, u32 key'))
X['ff']=rp(b,('const u32& count, u32 key','u32 count, u32 key'))
X['ff16']=rp(b,('const u32& count, u32 key','const u16& count, u32 key'),(UP,UP.replace('u32 count','u16 count')))
X['memo']=rp(b,(HD,'const u16& count = used.count; u32 m = count;'),(c,'count > pos'))
X['mm']=rp(b,(HD,'u32 m = used.count;'),(c,'(u16)m > pos'))
X['mb']=rp(b,(HD,'const u32 m = used.count; '),('u32 pos = 0; if (m','u32 pos = 0; u16 count = m; if (m'),(c,'count > pos'))
X['mc']=rp(b,(HD,'const u32 m = used.count; '),('u32 pos = 0; if (m','u32 pos = 0; u16 count; count = m; if (m'),(c,'count > pos'))
X['has']=rp(b,(c,'inside(pos)'),(F,'    bool inside(u32 p) const { return used.count > p; }\n'+F))
X['tern']=rp(b,(c,'(pos < count ? true : false)'))
X['sub']=rp(b,(c,'(u32)(u16)(count - 0) > pos'))
X['min']=rp(b,(c,'(count - pos) != 0 && count > pos'))
X['xo']=rp(b,(c,'__builtin_expect(count > pos, 1)'))
def det(k):
    r=compf('00bd4e7c',hash(k)%100000,X[k],['-O2'])
    if r=='x': return k,'fail'
    t=r[1]; e=[i for i,x in enumerate(t) if x=='bl' or x.startswith('bl ')][0]; j=[x for x in t if x.startswith('lhz') and x.endswith(',4(r28)')][0].split()[1].split(',')[0]
    return k,bat.sc(bat.target('00bd4e7c'),t),len(t),[(i,x) for i,x in enumerate(t[:e]) if re.match(r'clrlwi r\d+,%s,16'%j,x)]
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for z in ex.map(det,X): print(*z)
