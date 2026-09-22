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
    from ..models.send_message_request import SendMessageRequest
    from ..models.send_message_response import SendMessageResponse

class Send_messageRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /send_message
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Send_messageRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/send_message", path_parameters)
    
    async def post(self,body: SendMessageRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[SendMessageResponse]:
        """
        This method can be used to start a conversation with another user or send a message in an existing conversation with another user based on the information provided in the request.<br><br>To send a message, one of the <strong>conversationId</strong> or <strong>otherPartyUsername</strong> request fields is required. The <strong>conversationId</strong> must be used when sending a message in an existing conversation and specifies the conversation for which to send the message. For a new conversation, the <strong>otherPartyUsername</strong> field must be used to send the message to a specific user. In addition, the <strong>messageText</strong> field is required as it contains the body text of the message.<br><br>Optionally, media (such as images or documents) can be attached to the message using the <strong>messageMedia</strong> container. The <strong>reference</strong> container can also be used to associate a message with a listing.
        param body: This type defines the request payload of the <strong>sendMessage</strong> method.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[SendMessageResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.send_message_response import SendMessageResponse

        return await self.request_adapter.send_async(request_info, SendMessageResponse, None)
    
    def to_post_request_information(self,body: SendMessageRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method can be used to start a conversation with another user or send a message in an existing conversation with another user based on the information provided in the request.<br><br>To send a message, one of the <strong>conversationId</strong> or <strong>otherPartyUsername</strong> request fields is required. The <strong>conversationId</strong> must be used when sending a message in an existing conversation and specifies the conversation for which to send the message. For a new conversation, the <strong>otherPartyUsername</strong> field must be used to send the message to a specific user. In addition, the <strong>messageText</strong> field is required as it contains the body text of the message.<br><br>Optionally, media (such as images or documents) can be attached to the message using the <strong>messageMedia</strong> container. The <strong>reference</strong> container can also be used to associate a message with a listing.
        param body: This type defines the request payload of the <strong>sendMessage</strong> method.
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
    
    def with_url(self,raw_url: str) -> Send_messageRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Send_messageRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Send_messageRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Send_messageRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

