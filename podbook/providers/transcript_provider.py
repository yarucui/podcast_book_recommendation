from abc import ABC, abstractmethod


class TranscriptProvider(ABC):
    @abstractmethod
    def get_transcript(self, audio_url: str) -> str | None:
        pass