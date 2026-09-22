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
"""Typed Notification REST wrapper.

One method per operationId, delegating to the generated Kiota
`NotificationApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.communication_configuration import CommunicationConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.notification.destination.destination_request_builder import (
    DestinationRequestBuilder,
)
from ...generated_kiota.notification.notification_api_client import (
    NotificationApiClient,
)
from ...generated_kiota.notification.subscription.subscription_request_builder import (
    SubscriptionRequestBuilder,
)
from ...generated_kiota.notification.topic.topic_request_builder import (
    TopicRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.notification.models.config import Config
    from ...generated_kiota.notification.models.create_subscription_filter_request import (
        CreateSubscriptionFilterRequest,
    )
    from ...generated_kiota.notification.models.create_subscription_request import (
        CreateSubscriptionRequest,
    )
    from ...generated_kiota.notification.models.destination import Destination
    from ...generated_kiota.notification.models.destination_request import (
        DestinationRequest,
    )
    from ...generated_kiota.notification.models.destination_search_response import (
        DestinationSearchResponse,
    )
    from ...generated_kiota.notification.models.error import Error
    from ...generated_kiota.notification.models.public_key import PublicKey
    from ...generated_kiota.notification.models.subscription import Subscription
    from ...generated_kiota.notification.models.subscription_filter import (
        SubscriptionFilter,
    )
    from ...generated_kiota.notification.models.subscription_search_response import (
        SubscriptionSearchResponse,
    )
    from ...generated_kiota.notification.models.topic import Topic
    from ...generated_kiota.notification.models.topic_search_response import (
        TopicSearchResponse,
    )
    from ...generated_kiota.notification.models.update_subscription_request import (
        UpdateSubscriptionRequest,
    )

class NotificationClient(KiotaRestClient):
    def __init__(self, kiota: NotificationApiClient, config: CommunicationConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_config(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Config"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.config.get(request_configuration=config),
        )

    async def update_config(
        self,
        body: "Config",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.config.put(body, request_configuration=config),
        )
        return None

    async def get_destinations(
        self,
        *,
        continuation_token: Optional[str] = None,
        limit: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["DestinationSearchResponse"]:
        query_parameters = DestinationRequestBuilder.DestinationRequestBuilderGetQueryParameters(continuation_token=continuation_token, limit=limit)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.destination.get(request_configuration=config),
        )

    async def create_destination(
        self,
        body: "DestinationRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.destination.post(body, request_configuration=config),
        )
        return None

    async def get_destination(
        self,
        destination_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Destination"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.destination.by_destination_id(destination_id).get(request_configuration=config),
        )

    async def update_destination(
        self,
        destination_id: str,
        body: "DestinationRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.destination.by_destination_id(destination_id).put(body, request_configuration=config),
        )
        return None

    async def delete_destination(
        self,
        destination_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.destination.by_destination_id(destination_id).delete(request_configuration=config),
        )
        return None

    async def get_public_key(
        self,
        public_key_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PublicKey"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.public_key.by_public_key_id(public_key_id).get(request_configuration=config),
        )

    async def get_subscriptions(
        self,
        *,
        continuation_token: Optional[str] = None,
        limit: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SubscriptionSearchResponse"]:
        query_parameters = SubscriptionRequestBuilder.SubscriptionRequestBuilderGetQueryParameters(continuation_token=continuation_token, limit=limit)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.subscription.get(request_configuration=config),
        )

    async def create_subscription(
        self,
        body: "CreateSubscriptionRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.subscription.post(body, request_configuration=config),
        )
        return None

    async def create_subscription_filter(
        self,
        subscription_id: str,
        body: "CreateSubscriptionFilterRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.subscription.by_subscription_id(subscription_id).filter.post(body, request_configuration=config),
        )
        return None

    async def get_subscription(
        self,
        subscription_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Subscription"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.subscription.by_subscription_id(subscription_id).get(request_configuration=config),
        )

    async def update_subscription(
        self,
        subscription_id: str,
        body: "UpdateSubscriptionRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.subscription.by_subscription_id(subscription_id).put(body, request_configuration=config),
        )
        return None

    async def delete_subscription(
        self,
        subscription_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.subscription.by_subscription_id(subscription_id).delete(request_configuration=config),
        )
        return None

    async def get_subscription_filter(
        self,
        filter_id: str,
        subscription_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SubscriptionFilter"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.subscription.by_subscription_id(subscription_id).filter.by_filter_id(filter_id).get(request_configuration=config),
        )

    async def delete_subscription_filter(
        self,
        filter_id: str,
        subscription_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.subscription.by_subscription_id(subscription_id).filter.by_filter_id(filter_id).delete(request_configuration=config),
        )
        return None

    async def disable_subscription(
        self,
        subscription_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.subscription.by_subscription_id(subscription_id).disable.post(request_configuration=config),
        )
        return None

    async def enable_subscription(
        self,
        subscription_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.subscription.by_subscription_id(subscription_id).enable.post(request_configuration=config),
        )
        return None

    async def test_subscription(
        self,
        subscription_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Error"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.subscription.by_subscription_id(subscription_id).test.post(request_configuration=config),
        )

    async def get_topic(
        self,
        topic_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Topic"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.topic.by_topic_id(topic_id).get(request_configuration=config),
        )

    async def get_topics(
        self,
        *,
        continuation_token: Optional[str] = None,
        limit: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["TopicSearchResponse"]:
        query_parameters = TopicRequestBuilder.TopicRequestBuilderGetQueryParameters(continuation_token=continuation_token, limit=limit)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.topic.get(request_configuration=config),
        )

