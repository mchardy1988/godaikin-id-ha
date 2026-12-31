"""
Authenticates against the GO DAIKIN universal login API (Indonesia/multi-region).
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from datetime import datetime as dt, timedelta
import logging
import aiohttp

LOGIN_URL = "https://qr5sjbuvhd.execute-api.ap-southeast-1.amazonaws.com/prod/universallogin"
EXPIRY_BUFFER = timedelta(minutes=5)

_LOGGER = logging.getLogger(__name__)


class AuthClient:
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password
        self.user_id: str | None = None

        self.get_jwt_token_semaphore = asyncio.Semaphore(1)
        self.token: CognitoToken | None = None

    async def async_get_jwt_token(self) -> str:
        async with self.get_jwt_token_semaphore:
            if not self.token or self.token.expires_at <= dt.now() + EXPIRY_BUFFER:
                _LOGGER.debug("Authenticating via GO DAIKIN universallogin")
                self.token = await self._async_login()
            return self.token.access_token

    async def _async_login(self) -> CognitoToken:
        payload = {
            "requestData": {
                "username": self.username,
                "password": self.password,
            }
        }
        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=30)) as session:
            async with session.post(LOGIN_URL, json=payload) as resp:
                resp.raise_for_status()
                auth = await resp.json()

        id_token = auth.get("IdToken")
        user_id = auth.get("userID")
        if not id_token or not user_id:
            _LOGGER.error("Authentication failed - missing IdToken or userID: %s", auth)
            raise AuthError("Login failed (missing IdToken or userID).")

        self.user_id = user_id
        token = CognitoToken(
            access_token=auth["AccessToken"],
            id_token=id_token,
            refresh_token=auth["RefreshToken"],
            expires_at=dt.now() + timedelta(seconds=auth.get("ExpiresIn", 28800)),
        )
        _LOGGER.debug(
            "GO DAIKIN login successful (region=%s), expires at %s",
            auth.get("activeRegion"),
            token.expires_at.isoformat(),
        )
        return token


class AuthError(Exception):
    pass


@dataclass
class CognitoToken:
    access_token: str
    id_token: str
    refresh_token: str
    expires_at: dt
