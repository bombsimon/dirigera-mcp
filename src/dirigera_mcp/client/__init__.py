"""A client library for accessing IKEA DIRIGERA local API"""

from .client import AuthenticatedClient, Client

__all__ = (
    "AuthenticatedClient",
    "Client",
)
