# re-install build/try/hc/<file>.cpp over an existing src/game/<name>.cpp:
# drops config/symbols.txt lines for the addresses (and any destroy_ names)
# the new file maps, then adds its "// as" lines. Flags line is kept.
f=$1; n=$2
for a in $(grep "^// as" $f | awk '{print $4}'); do sed -i "/^$a /d" config/symbols.txt; done
grep -v "^// as" $f > src/game/$n.cpp
grep "^// as" $f | awk '{print $4, $3}' >> config/symbols.txt
