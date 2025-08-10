"""
Two mock connectors (fo1, fo2) that emulate logging into each site.

Later we can swap the internals to REAL login flows (e.g., with Playwright)
without changing the FastAPI handler.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import List, Dict
import uuid

from .exceptions import InvalidCredentials, InvalidWebsite
from .models import Deal


@dataclass
class AuthResult:
    token: str
    deals: List[Deal]


class BaseConnector:
    def login(self, username: str, password: str) -> AuthResult:  # pragma: no cover
        raise NotImplementedError


class Fo1Connector(BaseConnector):
    """Mocks fo1.altius.finance login."""

    VALID_USER = "fo1_test_user@whatever.com"
    VALID_PASS = "Test123!"

    def login(self, username: str, password: str) -> AuthResult:
        if username != self.VALID_USER or password != self.VALID_PASS:
            raise InvalidCredentials()
        token = f"fo1-{uuid.uuid4()}"
        deals = [
            Deal(id="fo1-001", name="FO1 – Welcome Deal", has_file=True),
            Deal(id="fo1-002", name="FO1 – Summer Promo", has_file=False),
        ]
        return AuthResult(token=token, deals=deals)


class Fo2Connector(BaseConnector):
    """Mocks fo2.altius.finance login."""

    VALID_USER = "fo2_test_user@whatever.com"
    VALID_PASS = "Test223!"

    def login(self, username: str, password: str) -> AuthResult:
        if username != self.VALID_USER or password != self.VALID_PASS:
            raise InvalidCredentials()
        token = f"fo2-{uuid.uuid4()}"
        deals = [
            Deal(id="fo2-101", name="FO2 – Starter Pack", has_file=False),
            Deal(id="fo2-102", name="FO2 – VIP Bundle", has_file=True),
        ]
        return AuthResult(token=token, deals=deals)


_CONNECTORS: Dict[str, BaseConnector] = {
    "fo1": Fo1Connector(),
    "fo2": Fo2Connector(),
}


def get_connector(website_key: str) -> BaseConnector:
    try:
        return _CONNECTORS[website_key]
    except KeyError as e:
        raise InvalidWebsite() from e