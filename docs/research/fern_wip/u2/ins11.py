import ins9; from ins9 import *
b0=X['ref']; X.clear()
UB='{ u32 pos = 0; u32 at = find(base, t, count, key, &pos); if (at < count) { pos = at + 1; while (count > pos) { if (entry_of(base, t[pos])->key != key) break; pos++; } } return pos; }'
K='entry_of(base, t[%s])->key != key'
fnd='u32 pos = 0; u32 at = find(base, t, count, key, &pos); '
U={'base':UB,
'i1':'{ '+fnd+'if (at < count) { u32 i = at + 1; for (; count > i; i++) if (%s) break; pos = i; } return pos; }'%(K%'i'),
'i2':'{ '+fnd+'if (at < count) { u32 i = at + 1; while (count > i && !(%s)) i++; return i; } return pos; }'%(K%'i'),
'i3':'{ '+fnd+'if (at < count) { for (pos = at + 1; count > pos; pos++) if (%s) break; } return pos; }'%(K%'pos'),
'i4':'{ '+fnd+'if (at < count) { for (pos = at + 1; count > pos; pos++) if (%s) return pos; } return pos; }'%(K%'pos'),
'i5':'{ '+fnd+'if (at >= count) return pos; at++; while (count > at) { if (%s) break; at++; } return at; }'%(K%'at'),
'i6':'{ '+fnd+'if (at < count) { at++; while (count > at) { if (%s) break; at++; } pos = at; } return pos; }'%(K%'at'),
'i7':'{ '+fnd+'if (at < count) { do { at++; } while (count > at && !(%s)); pos = at; } return pos; }'%(K%'at'),
'i8':'{ '+fnd+'if (at < count) { pos = at; do { pos++; } while (count > pos && !(%s)); } return pos; }'%(K%'pos'),
'i9':'{ '+fnd+'if (at < count) { pos = at + 1; while (count > pos && !(%s)) pos++; } return pos; }'%(K%'pos'),
'ia':'{ '+fnd+'if (at < count) { for (at = at + 1; count > at; at++) if (%s) break; pos = at; } return pos; }'%(K%'at'),
'ib':'{ '+fnd+'if (at < count) { u32 i; for (i = at + 1; count > i; ++i) { if (%s) break; } pos = i; } return pos; }'%(K%'i'),
'ic':'{ '+fnd+'if (at < count) { u16 i = at + 1; while (count > i) { if (%s) break; i++; } pos = i; } return pos; }'%(K%'i'),
'id':'{ '+fnd+'if (at < count) { while (count > ++at) if (%s) break; pos = at; } return pos; }'%(K%'at'),
}
SIG=[('v',UP),('r',UP.replace('u32 count','const u32& count'))]
for k,v in U.items():
    for sn,sg in SIG: X[k+sn]=rp(b0,(UB,v),(UP,sg))
# out-parameter forms
X['out']=rp(b0,(UB,'{ u32 at = find(base, t, count, key, pos); if (at < count) { *pos = at + 1; while (count > *pos) { if (entry_of(base, t[*pos])->key != key) break; ++*pos; } } }'),(UP,'static void upper(cache_entry* base, u16* t, u32 count, u32 key, u32* pos)'),('pos = upper(block->base, t, m, key);','upper(block->base, t, m, key, &pos);'))
X['out2']=rp(X['out'],('u32 key, u32* pos)','u32 key, u32& pos)')).replace('key, pos); if (at','key, &pos); if (at').replace('*pos = at','pos = at').replace('count > *pos','count > pos').replace('t[*pos]','t[pos]').replace('++*pos','++pos').replace('m, key, &pos)','m, key, pos)')
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for z in ex.map(det,X): print(*z)
