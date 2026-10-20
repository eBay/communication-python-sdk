"""REST clients package."""

from __future__ import annotations

from .feedback_client import FeedbackClient
from .message_client import MessageClient
from .notification_client import NotificationClient

__all__ = [
    "FeedbackClient",
    "MessageClient",
    "NotificationClient",
]
