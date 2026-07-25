from __future__ import annotations
from dataclasses import dataclass
import logging
logger = logging.getLogger(__name__)
from missing_persons.models import ReconnectionStrategy

from typing import Any
from requests import Response, Session
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class HttpClient:
    def __init__(self, reconnection_strategy: ReconnectionStrategy) -> None:
        self._timeout = reconnection_strategy.timeout
        self._session = Session()

        self._session.headers.update({
            "User-Agent": reconnection_strategy.user_agent,
        })

        retry_strategy = Retry(
            total=reconnection_strategy.max_retries,
            connect=reconnection_strategy.max_retries,
            read=reconnection_strategy.max_retries,
            status=reconnection_strategy.max_retries,
            backoff_factor=reconnection_strategy.backoff_factor,
            status_forcelist=reconnection_strategy.status_forcelist or [429, 500, 502, 503, 504],
            allowed_methods=reconnection_strategy.allowed_methods or ["GET"],
        )

        adapter = HTTPAdapter(max_retries=retry_strategy)

        self._session.mount("https://", adapter)
        self._session.mount("http://", adapter)

    def get(
        self,
        url: str,
        **kwargs: Any,
    ) -> Response:
        response = self._session.get(
            url,
            timeout=self._timeout,
            **kwargs,
        )
        try:
            response.raise_for_status()
            logger.info(f"Successfully fetched URL: {url} with status code: {response.status_code}")
        except Exception as e:
            logger.error(f"Error occurred while fetching URL {url}: {e}")
            raise
        return response