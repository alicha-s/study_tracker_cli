from dataclasses import dataclass

@dataclass
class TrackItems():
    subject: str
    progress: int
    total_session: int
    completed_session: int