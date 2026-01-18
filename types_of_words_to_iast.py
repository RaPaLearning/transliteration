from aksharamukha import transliterate

t = transliterate.process('autodetect', 'IAST', '''
Test:
வணக்கம்‌
கோவிந்தா
உலகம்
நாராயண

A. Sanskrit-origin word

கோவிந்த
நாராயண
ப்ரபத்தி
அனுபவம்

B. Tamil word

எழுந்தருளி
பள்ளியெழுச்சி
திரு

C. Mixed / sandhi boundary

கோவிந்தனுக்கு
நாராயணனுடைய
''')

print(t)
