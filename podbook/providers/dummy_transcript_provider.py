from podbook.providers.transcript_provider import TranscriptProvider


class DummyTranscriptProvider(TranscriptProvider):
    def get_transcript(self, audio_url: str) -> str | None:
        return f"Dummy transcript fetched for audio URL: {audio_url}"