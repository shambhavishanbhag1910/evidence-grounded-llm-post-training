"""Source collection contracts.

Network collection is deliberately kept outside this module: persist source snapshots
and provenance before they enter the training pipeline.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class SourceSnapshot:
    source_id: str
    url: str
    title: str
    text: str
