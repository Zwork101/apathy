from dataclasses import dataclass, field
import datetime
from apathy import root


@dataclass
class Website:
    title: str = "Welcome"
    copyright: datetime.datetime = field(
        default_factory=lambda: datetime.datetime.now(datetime.UTC)
    )
