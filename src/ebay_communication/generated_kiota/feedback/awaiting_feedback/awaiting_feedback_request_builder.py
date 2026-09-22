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
    from ..models.awaiting_feedback_response import AwaitingFeedbackResponse

class Awaiting_feedbackRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /awaiting_feedback
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Awaiting_feedbackRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/awaiting_feedback{?filter*,limit*,offset*,sort*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Awaiting_feedbackRequestBuilderGetQueryParameters]] = None) -> Optional[AwaitingFeedbackResponse]:
        """
        This method retrieves line items awaiting feedback from the user's order partner. You can refine the results using optional filter query parameters, such as item ID, username, or user role in the transaction. Sorting and pagination features help organize and navigate returned items efficiently.<p>For sellers, only sold items that have not yet received feedback are included. For buyers, only purchased items for which feedback is still pending are included. If the user is both a buyer and a seller, this API returns items awaiting feedback for transactions where the user acted as either. Applying filters can limit results to either buyer-only or seller-only transactions. </p><p>The response provides an overview of feedback yet to be left for completed transactions (as filtered) with counts for both the buyer and seller roles. It includes an array of line items, each containing the listing ID, title, and price (with currency and value). For each line item, the response offers feedback templates specifying which ratings are available.</p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Detailed seller ratings are for sellers only and are created from buyer feedback.</span></p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[AwaitingFeedbackResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.awaiting_feedback_response import AwaitingFeedbackResponse

        return await self.request_adapter.send_async(request_info, AwaitingFeedbackResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Awaiting_feedbackRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves line items awaiting feedback from the user's order partner. You can refine the results using optional filter query parameters, such as item ID, username, or user role in the transaction. Sorting and pagination features help organize and navigate returned items efficiently.<p>For sellers, only sold items that have not yet received feedback are included. For buyers, only purchased items for which feedback is still pending are included. If the user is both a buyer and a seller, this API returns items awaiting feedback for transactions where the user acted as either. Applying filters can limit results to either buyer-only or seller-only transactions. </p><p>The response provides an overview of feedback yet to be left for completed transactions (as filtered) with counts for both the buyer and seller roles. It includes an array of line items, each containing the listing ID, title, and price (with currency and value). For each line item, the response offers feedback templates specifying which ratings are available.</p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Detailed seller ratings are for sellers only and are created from buyer feedback.</span></p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> Awaiting_feedbackRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Awaiting_feedbackRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Awaiting_feedbackRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Awaiting_feedbackRequestBuilderGetQueryParameters():
        """
        This method retrieves line items awaiting feedback from the user's order partner. You can refine the results using optional filter query parameters, such as item ID, username, or user role in the transaction. Sorting and pagination features help organize and navigate returned items efficiently.<p>For sellers, only sold items that have not yet received feedback are included. For buyers, only purchased items for which feedback is still pending are included. If the user is both a buyer and a seller, this API returns items awaiting feedback for transactions where the user acted as either. Applying filters can limit results to either buyer-only or seller-only transactions. </p><p>The response provides an overview of feedback yet to be left for completed transactions (as filtered) with counts for both the buyer and seller roles. It includes an array of line items, each containing the listing ID, title, and price (with currency and value). For each line item, the response offers feedback templates specifying which ratings are available.</p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Detailed seller ratings are for sellers only and are created from buyer feedback.</span></p>
        """
        # Use this parameter to limit the response based on the specified filter parameters. Supported filter parameters include the following:<br><p><ul><li><strong>listingId</strong>: Filter results by the specific listing ID</li><li><strong>receiverName</strong>: Filter results by the user's order partner name involved in the transaction</li><li><strong>userRole</strong>: Use this filter to only retrieve feedback due from the user in role as a seller or a buyer. If this filter is not used, all feedback due in both user roles is retrieved (<code>BUYER</code> or <code>SELLER</code>)</li></ul></p><p>Send the filter as a query parameter in a comma-separated <em>name</em>:<em>value</em> list. For example: <br><code>filter=listingId:123,receiverName:user,userRole:BUYER</code><p>
        filter: Optional[str] = None

        # This parameter sets the maximum number of line items to return per page of data.<br><p>Use this parameter in conjunction with the <strong>offset</strong> parameter to control the pagination of the output. For example, with offset set to <code>20</code> and limit set to <code>10</code>, the call retrieves entries 21 through 30 from the result set.</p><p>Although this field is optional, if omitted, the default value of <code>10</code> is used.</p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>The <strong>limit</strong> value is subject to the following rules:<ul><li>If a value greater than <code>25</code> is submitted, the system automatically defaults to a <strong>limit</strong> of <code>25</code>.</li><li>If a value of <code>0</code> or a negative number is submitted, the system automatically defaults to a <strong>limit</strong> of <code>10</code>.</li><li>If this parameter is omitted, the system defaults to a <strong>limit</strong> of <code>10</code>.</li></ul></span></span></p><p><strong>Default: </strong>10</p><p><strong>Maximum: </strong>25</p>
        limit: Optional[str] = None

        # Use this parameter to specify the number of items to skip in the result set. This is used with the <code>limit</code> field to control the pagination of the output. For example:<br><ul><li>If <strong>offset</strong> is <code>0</code> and <strong>limit</strong> is <code>10</code>, the method will retrieve items 1-10 from the list of line items returned.</li><li>If <strong>offset</strong> is <code>10</code> and <strong>limit</strong> is <code>10</code>, the method will retrieve items 11-20 from the list of line items returned.</li></ul><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>This feature employs a zero-based list, where the first line item in the list has an offset of 0.</span></p><p>If this parameter is not set, its value defaults to <code>0</code>, which returns the first page of records.</p><p><strong>Default:</strong> 0</p>
        offset: Optional[str] = None

        # Use this parameter to configure the order of the returned listings. The time is based on when the buyer paid for the line item. Acceptable values:<br><ul><li><strong>END_TIME_ASC:</strong> Sorts listings by end time from oldest to newest</li><li><strong>END_TIME_DESC:</strong> Sorts listings by end time from newest to oldest (default)</li></ul><p>If this parameter is omitted, its value defaults to <strong>END_TIME_DESC</strong>.</p><p><strong>Default: </strong><code>END_TIME_DESC</code></p>
        sort: Optional[str] = None

    
    @dataclass
    class Awaiting_feedbackRequestBuilderGetRequestConfiguration(RequestConfiguration[Awaiting_feedbackRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

