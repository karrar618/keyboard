# قوائم الكلمات: github.com/hermitdave/FrequencyWords (CC BY-SA 4.0). لو تعذّر التحميل يكمل البناء بالقاموس المدمج
import json, re, sys, urllib.request
out = sys.argv[1]
ok = {'ar': '[\u0621-\u064a]{2,14}', 'fa': '[\u0621-\u064a\u067e\u0686\u0698\u06a9\u06af\u06cc]{2,14}', 'uk': "[\u0430-\u044f\u0456\u0457\u0454\u0491']{2,18}", 'ru': '[\u0430-\u044f\u0451]{2,18}'}
for g in ['ar', 'en', 'tr', 'fr', 'de', 'es', 'ru', 'fa', 'it', 'pt', 'id', 'nl', 'sv', 'pl', 'uk']:
    try:
        u = f'https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/{g}/{g}_50k.txt'
        t = urllib.request.urlopen(u, timeout=40).read().decode('utf-8')
        p = re.compile(ok.get(g, '[a-z\u00df-\u00f6\u00f8-\u017f]{2,18}'))
        w = [x.split(' ')[0] for x in t.splitlines()]
        w = [x for x in w if p.fullmatch(x)][:25000]
        open(f'{out}/{g}.js', 'w', encoding='utf-8').write(f'WX.{g}=' + json.dumps(' '.join(w), ensure_ascii=False))
        print(g, len(w))
    except Exception as e:
        print(f'::warning::{g}: {e}')
