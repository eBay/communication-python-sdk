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
"""Typed Message REST wrapper.

One method per operationId, delegating to the generated Kiota
`MessageApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.communication_configuration import CommunicationConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.message.conversation.conversation_request_builder import (
    ConversationRequestBuilder,
)
from ...generated_kiota.message.conversation.item.with_conversation_item_request_builder import (
    WithConversation_ItemRequestBuilder,
)
from ...generated_kiota.message.message_api_client import MessageApiClient
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.message.models.bulk_update_conversations_request import (
        BulkUpdateConversationsRequest,
    )
    from ...generated_kiota.message.models.bulk_update_conversations_response import (
        BulkUpdateConversationsResponse,
    )
    from ...generated_kiota.message.models.get_all_my_conversations_response import (
        GetAllMyConversationsResponse,
    )
    from ...generated_kiota.message.models.get_messages_by_conversation_id_response import (
        GetMessagesByConversationIdResponse,
    )
    from ...generated_kiota.message.models.send_message_request import (
        SendMessageRequest,
    )
    from ...generated_kiota.message.models.send_message_response import (
        SendMessageResponse,
    )
    from ...generated_kiota.message.models.update_conversation_request import (
        UpdateConversationRequest,
    )

class MessageClient(KiotaRestClient):
    def __init__(self, kiota: MessageApiClient, config: CommunicationConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def bulk_update_conversation(
        self,
        body: "BulkUpdateConversationsRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkUpdateConversationsResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bulk_update_conversation.post(body, request_configuration=config),
        )

    async def get_conversation(
        self,
        conversation_id: str,
        *,
        conversation_type: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetMessagesByConversationIdResponse"]:
        query_parameters = WithConversation_ItemRequestBuilder.WithConversation_ItemRequestBuilderGetQueryParameters(conversation_type=conversation_type, limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.conversation.by_conversation_id(conversation_id).get(request_configuration=config),
        )

    async def get_conversations(
        self,
        *,
        conversation_status: Optional[str] = None,
        conversation_type: Optional[str] = None,
        end_time: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        other_party_username: Optional[str] = None,
        reference_id: Optional[str] = None,
        reference_type: Optional[str] = None,
        start_time: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetAllMyConversationsResponse"]:
        query_parameters = ConversationRequestBuilder.ConversationRequestBuilderGetQueryParameters(conversation_status=conversation_status, conversation_type=conversation_type, end_time=end_time, limit=limit, offset=offset, other_party_username=other_party_username, reference_id=reference_id, reference_type=reference_type, start_time=start_time)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.conversation.get(request_configuration=config),
        )

    async def send_message(
        self,
        body: "SendMessageRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SendMessageResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.send_message.post(body, request_configuration=config),
        )

    async def update_conversation(
        self,
        body: "UpdateConversationRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.update_conversation.post(body, request_configuration=config),
        )
        return None

