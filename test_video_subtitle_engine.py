from video_subtitle_engine import YouTubeCaptionFetcher

fetcher = YouTubeCaptionFetcher()
video_id = "QwHN36rSA5g"
res = fetcher.fetch_captions(video_id)

if res['success']:
    print(f'Successfully fetched {res["count"]} caption segments in ({res["language"]})')
    print('Sample segment 1:', res['captions'][0])
    print('Sample segment 2:', res['captions'][1])
else:
    print('Error:', res['error'])