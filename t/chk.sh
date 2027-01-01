#!/bin/bash
# فحص صياغة الجافاسكربت في الملفات المبنية
cd "$(dirname "$0")/.."
for f in keyboard home; do [ -f $f.html ] || continue
python3 - $f <<'P'
import sys
s=open(sys.argv[1]+'.html',encoding='utf-8').read();i=s.rindex('<script>')+8
open('/tmp/_'+sys.argv[1]+'.js','w',encoding='utf-8').write(s[i:s.rindex('</script>')])
P
node --check /tmp/_$f.js && echo $f ok; done
