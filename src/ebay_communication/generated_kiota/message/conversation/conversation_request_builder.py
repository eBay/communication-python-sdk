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

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ..models.get_all_my_conversations_response import GetAllMyConversationsResponse
    from .item.with_conversation_item_request_builder import WithConversation_ItemRequestBuilder

class ConversationRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /conversation
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ConversationRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/conversation?conversation_type={conversation_type}{&conversation_status*,end_time*,limit*,offset*,other_party_username*,reference_id*,reference_type*,start_time*}", path_parameters)
    
    def by_conversation_id(self,conversation_id: str) -> WithConversation_ItemRequestBuilder:
        """
        Gets an item from the ebay_communication.generated_kiota.message.conversation.item collection
        param conversation_id: This path parameter specifies the unique identifier of the conversation that is to be retrieved.<br><br>Use the <a href="/develop/api/sell/message_api#sell-message_api-conversation-getconversations">getConversations</a> method to retrieve conversation ID values.
        Returns: WithConversation_ItemRequestBuilder
        """
        if conversation_id is None:
            raise TypeError("conversation_id cannot be null.")
        from .item.with_conversation_item_request_builder import WithConversation_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["conversation_id"] = conversation_id
        return WithConversation_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[ConversationRequestBuilderGetQueryParameters]] = None) -> Optional[GetAllMyConversationsResponse]:
        """
        This method can be used to retrieve one or more conversations associated with a user.<br><br>The <strong>conversation_type</strong> query parameter is required when using this method to specify if the retrieved conversations are from eBay or from members.<br><br>The result set can also optionally be filtered by conversation status, reference, username, and/or time range. The <strong>limit</strong> and <strong>offset</strong> path parameters can be used to paginate the result set and control how many conversations are returned in the response.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetAllMyConversationsResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.get_all_my_conversations_response import GetAllMyConversationsResponse

        return await self.request_adapter.send_async(request_info, GetAllMyConversationsResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[ConversationRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method can be used to retrieve one or more conversations associated with a user.<br><br>The <strong>conversation_type</strong> query parameter is required when using this method to specify if the retrieved conversations are from eBay or from members.<br><br>The result set can also optionally be filtered by conversation status, reference, username, and/or time range. The <strong>limit</strong> and <strong>offset</strong> path parameters can be used to paginate the result set and control how many conversations are returned in the response.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> ConversationRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: ConversationRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return ConversationRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class ConversationRequestBuilderGetQueryParameters():
        """
        This method can be used to retrieve one or more conversations associated with a user.<br><br>The <strong>conversation_type</strong> query parameter is required when using this method to specify if the retrieved conversations are from eBay or from members.<br><br>The result set can also optionally be filtered by conversation status, reference, username, and/or time range. The <strong>limit</strong> and <strong>offset</strong> path parameters can be used to paginate the result set and control how many conversations are returned in the response.
        """
        # This query parameter specifies the status of the conversations being retrieved. Only conversations with the specified status will be returned.<br><br><strong>Valid values:</strong><ul><li><code>ACTIVE</code></li><li><code>ARCHIVED</code></li><li><code>DELETED</code></li><li><code>READ</code></li><li><code>UNREAD</code></li></ul>
        conversation_status: Optional[str] = None

        # This query parameter specifies the type of the conversations being retrieved. Only conversations of the specified type will be returned.<br><br>This parameter is required when using this method.<br><br><strong>Valid values:</strong><ul><li><code>FROM_EBAY</code></li><li><code>FROM_MEMBERS</code></li></ul>
        conversation_type: Optional[str] = None

        # This query parameter specifies the end time (in ISO 8601 format) for which to stop retrieving conversations.<br><br>For example, if set to <code>2024-11-06T10:00:00.000Z</code>, only messages sent before this time will be retrieved.<br><br><strong>Format:</strong> yyyy-MM-ddThh:mm.ss.sssZ<br><br><span class="tablenote"><strong>Note:</strong> Currently, this parameter is only available if the <strong>conversation_type</strong> of the conversation is <code>FROM_MEMBERS</code>.</span>
        end_time: Optional[str] = None

        # The maximum number of entries that can be returned on each page of the paginated response.<br><br>Use this parameter in conjunction with the <strong>offset</strong> parameter to control the pagination of the output. For example, if <strong>offset</strong> is set to <code>10</code> and <strong>limit</strong> is set to <code>10</code>, the call retrieves entries 11 through 20 from the result set.<br><br><span class="tablenote"><strong>Note:</strong> This feature employs a zero-based list, where the first item in the list has an offset of <code>0</code>.</span><br>If this parameter is omitted, the default value is used.<br><br><strong>Default:</strong> 25<br><br><strong>Maximum:</strong> 50
        limit: Optional[str] = None

        # The number of reports to skip in the result set before returning the first entry in the paginated response.<br><br>Use this parameter in conjunction with the <strong>limit</strong> parameter to control the pagination of the output. For example, if <strong>offset</strong> is set to <code>0</code> and <strong>limit</strong> is set to <code>10</code>, the first page of the response will contain the first 10 entries from the complete list retrieved by the call.<br><br><span class="tablenote"><strong>Note:</strong> This feature employs a zero-based list, where the first item in the list has an offset of <code>0</code>.</span><br>If this parameter is omitted, the default value is used.<br><br><strong>Default:</strong> 0
        offset: Optional[str] = None

        # This query parameter specifies the username (login name) of an eBay user for which to retrieve conversations.<br><br>If this filter is used, only conversation(s) from the other eBay user specified through this parameter will be returned.<br><br><span class="tablenote"><strong>Note:</strong> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>.</span>
        other_party_username: Optional[str] = None

        # This query parameter specifies the unique identifier of the reference (specified by the corresponding <strong>reference_type</strong> value) associated with the conversation. Only conversations associated with the specified reference ID will be returned.<br><br>For example, in the case of a <code>LISTING</code> reference, this value will be the item ID value of the listing.<br><br><span class="tablenote"><strong>Note:</strong> If this query parameter is used, the <strong>reference_type</strong> parameter must also be used to specify the type of reference this ID is associated with.</span>
        reference_id: Optional[str] = None

        # This query parameter specifies the type of reference associated with a conversation.<br><br>The reference type is used to specify what the conversation is in reference to. For example, a value of <code>LISTING</code> specifies that the conversation is associated with a specific listing. The item ID associated with this listing can then be specified through the <strong>reference_id</strong> query parameter.<br><br>Currently, only the <code>LISTING</code> reference type is supported.
        reference_type: Optional[str] = None

        # This query parameter specifies the start time (in ISO 8601 format) for which to start retrieving conversations.<br><br>For example, if set to <code>2024-11-06T10:00:00.000Z</code>, only messages sent after this time will be retrieved.<br><br><strong>Format:</strong> yyyy-MM-ddThh:mm.ss.sssZ<br><br><span class="tablenote"><strong>Note:</strong> Currently, this parameter is only available if the <strong>conversation_type</strong> of the conversation is <code>FROM_MEMBERS</code>.</span>
        start_time: Optional[str] = None

    
    @dataclass
    class ConversationRequestBuilderGetRequestConfiguration(RequestConfiguration[ConversationRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

