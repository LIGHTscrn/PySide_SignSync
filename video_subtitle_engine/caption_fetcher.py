import html
import re
from typing import Dict, Any, List
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound


class YouTubeCaptionFetcher:
    """
    Fetches and normalizes timestamped captions from youtube videos
    """

    def __init__(self):
        #Uses the modern instance API
        self.api = YouTubeTranscriptApi()


    def clean_text(self, raw_text: str) -> str:
        """
        Cleans transcript text by decoding HTML entities
        """

        #Decode
        text = html.unescape(raw_text)

        #Remove sound descriptions in brackets
        text = re.sub(r'\[.*?\]|\(.*?\)', '', text)

        #Remove music note symbol
        text = text.replace("♪", "")

        #Remove speaker chevrons
        text = re.sub(r">>+", "", text)

        #colapse mutliple whitespace and newlines into single space
        text = re.sub(r'\s+', ' ',text).strip()

        return text

    def fetch_captions(self, video_id: str, language: List[str] = None) -> Dict[str, Any]:
        """
        Fetches captions for a video ID and returns a clean, normalized text
        """

        if language is None:
            language = ['en']


        try:
            transcript = self.api.fetch(video_id, languages=language)

            clean_captions = []

            for entry in transcript:
                cleaned_text = self.clean_text(entry.text)

                if cleaned_text:
                    clean_captions.append({
                        "start": round(entry.start, 2),
                        "duration": round(entry.duration,2),
                        "text": cleaned_text
                    })

            if not clean_captions:
                return {
                    "success": False,
                    "error": "Captions were found, but contained only non-speech noise markers."
                }

            return {
                "success": True,
                "video_id": video_id,
                "language": transcript.language_code,
                "captions": clean_captions,
                "count": len(clean_captions),
                "error": None
            }

        except TranscriptsDisabled:
            return{
                "success": False,
                "error": "Subtitles are disabled by the creator for this video."
            }
        except NoTranscriptFound:
            return{
                "success": False,
                "error": f"No transcript found matching languages: {language}."
            }

        except Exception as e:
            return{
                "success": False,
                "error": f"Failed to retrieve captions: {str(e)}"
            }


