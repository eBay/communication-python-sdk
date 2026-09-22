# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Main facade for the Communication SDK."""

from __future__ import annotations

import os
from typing import TypeVar

import httpx
from kiota_abstractions.authentication.base_bearer_token_authentication_provider import (
    BaseBearerTokenAuthenticationProvider,
)
from kiota_http.httpx_request_adapter import HttpxRequestAdapter

from .clients.rest.feedback_client import FeedbackClient
from .clients.rest.message_client import MessageClient
from .clients.rest.negotiation_client import NegotiationClient
from .clients.rest.notification_client import NotificationClient
from .configuration.communication_configuration import (
    CommunicationConfiguration,
)
from .configuration.kiota_auth_provider import KiotaAuthProvider
from .generated_kiota.feedback.feedback_api_client import FeedbackApiClient
from .generated_kiota.message.message_api_client import MessageApiClient
from .generated_kiota.negotiation.negotiation_api_client import NegotiationApiClient
from .generated_kiota.notification.notification_api_client import NotificationApiClient

T = TypeVar("T", FeedbackApiClient, MessageApiClient, NegotiationApiClient, NotificationApiClient)


class CommunicationClient:
    def __init__(self, config: CommunicationConfiguration | None = None) -> None:
        if config is None:
            config = CommunicationConfiguration()
        self.configuration = config

        verify_tls = os.getenv("EBAY_QA_TLS_VERIFY", "true").lower() != "false"
        self._rest_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=verify_tls,
        )

        auth = BaseBearerTokenAuthenticationProvider(KiotaAuthProvider(config))
        self.feedback = FeedbackClient(
            self._create_kiota_client(FeedbackApiClient, auth, config.get_feedback_base_url()), config
        )
        self.message = MessageClient(
            self._create_kiota_client(MessageApiClient, auth, config.get_message_base_url()), config
        )
        self.negotiation = NegotiationClient(
            self._create_kiota_client(NegotiationApiClient, auth, config.get_negotiation_base_url()), config
        )
        self.notification = NotificationClient(
            self._create_kiota_client(NotificationApiClient, auth, config.get_notification_base_url()), config
        )

    def _create_kiota_client(
        self,
        client_type: type[T],
        auth: BaseBearerTokenAuthenticationProvider,
        base_url: str,
    ) -> T:
        adapter = HttpxRequestAdapter(auth, base_url=base_url, http_client=self._rest_http_client)
        adapter.base_url = base_url
        client = client_type(adapter)
        client.path_parameters["base_url"] = base_url
        return client


    async def aclose(self) -> None:
        await self._rest_http_client.aclose()

    async def close(self) -> None:
        await self.aclose()

