# install build/try/hc/<name>.cpp as src/game/<name>.cpp with Havok flags
n=$1; fl=${2:--O2 -fno-strict-aliasing -fno-exceptions}
grep -v "^// as" build/try/hc/$n.cpp > src/game/$n.cpp
grep "^// as" build/try/hc/$n.cpp | awk '{print $4, $3}' >> config/symbols.txt
if [ "$fl" != "default" ]; then
  last=$(grep -n "^src/game/.* -O2 -fno-strict-aliasing -fno-exceptions$" config/flags.txt | tail -1 | cut -d: -f1)
  sed -i "${last}a src/game/$n.cpp $fl" config/flags.txt
fi
