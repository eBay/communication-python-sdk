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
    from ..models.bulk_update_conversations_request import BulkUpdateConversationsRequest
    from ..models.bulk_update_conversations_response import BulkUpdateConversationsResponse

class Bulk_update_conversationRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /bulk_update_conversation
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Bulk_update_conversationRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/bulk_update_conversation", path_parameters)
    
    async def post(self,body: BulkUpdateConversationsRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[BulkUpdateConversationsResponse]:
        """
        This method can be used to update the <strong>conversationStatus</strong> of up to 10 conversations.<br><br>The <strong>conversationId</strong>, existing <strong>conversationType</strong>, and updated <strong>conversationStatus</strong> for each conversation to modify are required in the <strong>conversations</strong> array.<br><br><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></strong></span></span> Although it cannot be updated, the <strong>conversationType</strong> field is required for each conversation being updated.</p></div><br>If the updates were successful, the <strong>conversationId</strong> of each conversation will be returned with an associated <strong>updateStatus</strong> value of <code>SUCCESSFUL</code>.
        param body: This type defines the request body of the <strong>bulkUpdateConversation</strong> method.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[BulkUpdateConversationsResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.bulk_update_conversations_response import BulkUpdateConversationsResponse

        return await self.request_adapter.send_async(request_info, BulkUpdateConversationsResponse, None)
    
    def to_post_request_information(self,body: BulkUpdateConversationsRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method can be used to update the <strong>conversationStatus</strong> of up to 10 conversations.<br><br>The <strong>conversationId</strong>, existing <strong>conversationType</strong>, and updated <strong>conversationStatus</strong> for each conversation to modify are required in the <strong>conversations</strong> array.<br><br><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></strong></span></span> Although it cannot be updated, the <strong>conversationType</strong> field is required for each conversation being updated.</p></div><br>If the updates were successful, the <strong>conversationId</strong> of each conversation will be returned with an associated <strong>updateStatus</strong> value of <code>SUCCESSFUL</code>.
        param body: This type defines the request body of the <strong>bulkUpdateConversation</strong> method.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> Bulk_update_conversationRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Bulk_update_conversationRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Bulk_update_conversationRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Bulk_update_conversationRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

