"""In-memory Relay domain store used by the service repositories.

The repository keeps the original in-memory storage seam so the service
structure and CRUD implementation remain available for future messaging
features. A new environment starts empty by design; no users, conversations,
contacts, email messages, or text messages are provisioned here.
"""

from typing import Any
from uuid import UUID


# Deliberately empty: Relay must never ship with example message data.
database: dict[UUID, Any] = {}
