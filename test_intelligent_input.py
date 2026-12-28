from intelligent_input import YouTubeURLValidator, YouTubeMetadataExtractor

v = YouTubeURLValidator()
res = v.validate('https://youtu.be/dQw4w9WgXcQ?t=10s')
print('Validation:', res)

if res['valid']:
    m = YouTubeMetadataExtractor()
    meta = m.extract(res['normalized_url'])
    print('Title:', meta.get('title'))
    print('Duration:', meta.get('duration'), 'seconds')
