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
    from ...models.get_messages_by_conversation_id_response import GetMessagesByConversationIdResponse

class WithConversation_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /conversation/{conversation_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithConversation_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/conversation/{conversation_id}?conversation_type={conversation_type}{&limit*,offset*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[WithConversation_ItemRequestBuilderGetQueryParameters]] = None) -> Optional[GetMessagesByConversationIdResponse]:
        """
        This method can be used to retrieve messages within a specific conversation.<br><br>The <strong>conversation_id</strong> of the conversation for which to retrieve messages is required as a path parameter and the <strong>conversation_type</strong> of the conversation is required as a query parameter.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetMessagesByConversationIdResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.get_messages_by_conversation_id_response import GetMessagesByConversationIdResponse

        return await self.request_adapter.send_async(request_info, GetMessagesByConversationIdResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[WithConversation_ItemRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method can be used to retrieve messages within a specific conversation.<br><br>The <strong>conversation_id</strong> of the conversation for which to retrieve messages is required as a path parameter and the <strong>conversation_type</strong> of the conversation is required as a query parameter.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithConversation_ItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithConversation_ItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithConversation_ItemRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class WithConversation_ItemRequestBuilderGetQueryParameters():
        """
        This method can be used to retrieve messages within a specific conversation.<br><br>The <strong>conversation_id</strong> of the conversation for which to retrieve messages is required as a path parameter and the <strong>conversation_type</strong> of the conversation is required as a query parameter.
        """
        # This query parameter specifies the type of the conversation being retrieved.<br><br>This parameter is always required when using this method.<br><br><strong>Valid values:</strong><ul><li><code>FROM_EBAY</code></li><li><code>FROM_MEMBERS</code></li></ul>
        conversation_type: Optional[str] = None

        # The maximum number of entries that can be returned on each page of the paginated response.<br><br>Use this parameter in conjunction with the <strong>offset</strong> parameter to control the pagination of the output. For example, if <strong>offset</strong> is set to <code>10</code> and <strong>limit</strong> is set to <code>10</code>, the call retrieves entries 11 through 20 from the result set.<br><br><span class="tablenote"><strong>Note:</strong> This feature employs a zero-based list, where the first item in the list has an offset of <code>0</code>.</span><br>If this parameter is omitted, the default value is used.<br><br><strong>Default:</strong> 25<br><br><strong>Maximum:</strong> 50
        limit: Optional[str] = None

        # The number of reports to skip in the result set before returning the first entry in the paginated response.<br><br>Use this parameter in conjunction with the <strong>limit</strong> parameter to control the pagination of the output. For example, if <strong>offset</strong> is set to <code>0</code> and <strong>limit</strong> is set to <code>10</code>, the first page of the response will contain the first 10 entries from the complete list retrieved by the call.<br><br><span class="tablenote"><strong>Note:</strong> This feature employs a zero-based list, where the first item in the list has an offset of <code>0</code>.</span><br>If this parameter is omitted, the default value is used.<br><br><strong>Default:</strong> 0
        offset: Optional[str] = None

    
    @dataclass
    class WithConversation_ItemRequestBuilderGetRequestConfiguration(RequestConfiguration[WithConversation_ItemRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

