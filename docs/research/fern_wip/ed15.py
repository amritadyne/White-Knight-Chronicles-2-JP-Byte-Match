p='tools/lift.py'; s=open(p).read()
old=s[s.index("        back = []\n        for w in steps + update:"):s.index("        # the copies of the tests: the last branches")]
new='''        # (only for a register the step reads before it moves it on, or that
        # the body moves on itself)
        back, again = [], []
        for w in steps + update:
            r = (w >> 16) & 31
            early = w in update
            for y in words[m:l]:
                if y == w:
                    break
                early = early or r in ((y >> 16) & 31, (y >> 11) & 31)
            if early:
                back.append(0x38000000 | r << 21 | r << 16 | -s16(w & 0xFFFF) & 0xFFFF)
                again.append(w)
        again = back + [w for w in words[m:l] if w not in steps or w in again]
'''
s=s.replace(old,new,1).replace("enumerate(back + list(words[m:l]))]","enumerate(again)]",1)
open(p,'w').write(s)
