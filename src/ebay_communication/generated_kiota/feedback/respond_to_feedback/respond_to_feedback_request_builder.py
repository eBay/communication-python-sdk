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
    from ..models.respond_to_feedback_request import RespondToFeedbackRequest
    from .respond_to_feedback_post_response import Respond_to_feedbackPostResponse

class Respond_to_feedbackRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /respond_to_feedback
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Respond_to_feedbackRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/respond_to_feedback", path_parameters)
    
    async def post(self,body: RespondToFeedbackRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[Respond_to_feedbackPostResponse]:
        """
        This method allows users to respond to feedback provided by the order partner for a specific line item in an order. For each order, the order partner is the other participant in the transaction, either the buyer or seller, depending on the eBay user associated with the user token. This method allows the user to provide additional context or address the order partner's feedback.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>The feedback response must adhere to community guidelines and be relevant to the transaction.</span></p><p>You can only use this method if feedback has been provided by the order partner and you have not yet responded to it. </p> <p>When responding to feedback, your feedback score is not affected when you respond.</p><p>For additional information on leaving feedback, see the following:<ul><li><a href="https://www.ebay.com/help/buying/leaving-feedback-sellers/leaving-feedback-sellers?id=4007"  target="_blank">Leaving feedback for sellers</a></li><li><a href="https://www.ebay.com/help/selling/leaving-feedback-buyers/leaving-feedback-buyers?id=4078"  target="_blank">Leaving feedback for buyers</a></li></ul></p><p>A successful call returns an HTTP status of <strong>200 Success</strong>.</p>
        param body: This provides the request body for responding to feedback.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[Respond_to_feedbackPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .respond_to_feedback_post_response import Respond_to_feedbackPostResponse

        return await self.request_adapter.send_async(request_info, Respond_to_feedbackPostResponse, None)
    
    def to_post_request_information(self,body: RespondToFeedbackRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method allows users to respond to feedback provided by the order partner for a specific line item in an order. For each order, the order partner is the other participant in the transaction, either the buyer or seller, depending on the eBay user associated with the user token. This method allows the user to provide additional context or address the order partner's feedback.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>The feedback response must adhere to community guidelines and be relevant to the transaction.</span></p><p>You can only use this method if feedback has been provided by the order partner and you have not yet responded to it. </p> <p>When responding to feedback, your feedback score is not affected when you respond.</p><p>For additional information on leaving feedback, see the following:<ul><li><a href="https://www.ebay.com/help/buying/leaving-feedback-sellers/leaving-feedback-sellers?id=4007"  target="_blank">Leaving feedback for sellers</a></li><li><a href="https://www.ebay.com/help/selling/leaving-feedback-buyers/leaving-feedback-buyers?id=4078"  target="_blank">Leaving feedback for buyers</a></li></ul></p><p>A successful call returns an HTTP status of <strong>200 Success</strong>.</p>
        param body: This provides the request body for responding to feedback.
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
    
    def with_url(self,raw_url: str) -> Respond_to_feedbackRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Respond_to_feedbackRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Respond_to_feedbackRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Respond_to_feedbackRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

