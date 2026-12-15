"""Typed Reverb client for the Crawlora hosted API."""

from .platform import ReverbClient, AsyncReverbClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ReverbClient
AsyncClient = AsyncReverbClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Reverb'
PLATFORM = 'reverb'
CONTRACT_REVISION = 'sha256:9be1979595d85da89acfe7588debeeba3d59b88d09ff6135ff7fab7dce9d3fd1'

__all__ = [
    "ReverbClient", "AsyncReverbClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
