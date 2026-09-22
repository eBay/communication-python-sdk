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
    from ..models.get_feedback_response import GetFeedbackResponse
    from ..models.leave_feedback_request import LeaveFeedbackRequest
    from ..models.leave_feedback_response import LeaveFeedbackResponse

class FeedbackRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /feedback
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new FeedbackRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/feedback{?feedback_id*,filter*,limit*,listing_id*,offset*,order_line_item_id*,sort*,transaction_id*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[FeedbackRequestBuilderGetQueryParameters]] = None) -> Optional[GetFeedbackResponse]:
        """
        This method enables users to retrieve feedback for any specified user ID and feedback type (sent or received). You can refine the results using optional query parameters such as its feedback ID, listing ID, or order line item ID or by applying one or more filters.<p>Applying filters can narrow results using criteria such as comment type, photos, or topics identified through AI-based analysis. When filtering for feedback with photos (<code>filterImage:true</code>), only entries with images (entries that include image URLs) are returned. Additionally, feedback can be refined for the number of days to look back, the role of the user providing the feedback, and whether to include automated feedback entries left by eBay.</p><p>Sorting and pagination features help organize and navigate returned items efficiently.</p><p>Returned data includes feedback details (such as comment text and type), feedback ratings (covering criteria like overall experience and, for sellers, item description, shipping time, and communication), role and attributes of the feedback giver, line item and transaction summaries, images, and any available topics. See the <strong>filter</strong> query parameter for additional information. Privacy is safeguarded by restricting the amount of detail visible to users, depending on their context. When accessing another user's feedback without logging in, buyer names are masked and seller names are shown. Logged-in users viewing their own feedback see all names, while those viewing other users' feedback will encounter some masking.</p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetFeedbackResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.get_feedback_response import GetFeedbackResponse

        return await self.request_adapter.send_async(request_info, GetFeedbackResponse, None)
    
    async def post(self,body: LeaveFeedbackRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[LeaveFeedbackResponse]:
        """
        This method creates and submits feedback to the user's order partner for a line item in the order. For each order, the order partner is the other participant in the transaction, either the buyer or seller, depending on the eBay user associated with the user token. This method allows users to provide detailed information about the transaction, including the feedback rating, comments, and seller delivery. You can also add images to your feedback.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>A seller can only provide a comment for a buyer, but a buyer can provide a comment plus provide ratings on a number of metrics for a seller.</span></p> <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>The feedback must adhere to community guidelines and be relevant to the transaction.</span></p> <p>When leaving feedback, keep the following in mind:<ul><li>Your feedback score is not affected when you leave feedback</li><li>Feedback can only be revised once after it is submitted</li></ul></p><p>For additional information on leaving feedback, see the following:<ul><li><a href="https://www.ebay.com/help/buying/leaving-feedback-sellers/leaving-feedback-sellers?id=4007"  target="_blank">Leaving feedback for sellers</a></li><li><a href="https://www.ebay.com/help/selling/leaving-feedback-buyers/leaving-feedback-buyers?id=4078"  target="_blank">Leaving feedback for buyers</a></li></ul></p><p>A successful call to this method returns a feedback ID, which is a unique identifier for the newly created feedback and allows for reference and tracking. </p>
        param body: Request body for leaving feedback. Required fields: commentText (the text of the feedback comment), commentType (acceptable values - [POSITIVE, NEUTRAL, NEGATIVE]), listingId (the listingId of the item the feedback is being left for), transactionId (the transactionId for the order), orderLineItemId (Search by order line item ID. order line item id is a concatenation of listing ID and transaction ID, joined by `-`. Ex `listing_id-transaction_id`), sellerRatings (array of ratings with keys - [ON_TIME_DELIVERY, ITEM_AS_DESCRIBED, COMMUNICATION, SHIPPING_CHARGES, SHIPPING_TIME]), images (array of images with url field, can add upto 5 images)
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[LeaveFeedbackResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.leave_feedback_response import LeaveFeedbackResponse

        return await self.request_adapter.send_async(request_info, LeaveFeedbackResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[FeedbackRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method enables users to retrieve feedback for any specified user ID and feedback type (sent or received). You can refine the results using optional query parameters such as its feedback ID, listing ID, or order line item ID or by applying one or more filters.<p>Applying filters can narrow results using criteria such as comment type, photos, or topics identified through AI-based analysis. When filtering for feedback with photos (<code>filterImage:true</code>), only entries with images (entries that include image URLs) are returned. Additionally, feedback can be refined for the number of days to look back, the role of the user providing the feedback, and whether to include automated feedback entries left by eBay.</p><p>Sorting and pagination features help organize and navigate returned items efficiently.</p><p>Returned data includes feedback details (such as comment text and type), feedback ratings (covering criteria like overall experience and, for sellers, item description, shipping time, and communication), role and attributes of the feedback giver, line item and transaction summaries, images, and any available topics. See the <strong>filter</strong> query parameter for additional information. Privacy is safeguarded by restricting the amount of detail visible to users, depending on their context. When accessing another user's feedback without logging in, buyer names are masked and seller names are shown. Logged-in users viewing their own feedback see all names, while those viewing other users' feedback will encounter some masking.</p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, '{+baseurl}/feedback?feedback_type={feedback_type}&user_id={user_id}{&feedback_id*,filter*,limit*,listing_id*,offset*,order_line_item_id*,sort*,transaction_id*}', self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: LeaveFeedbackRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method creates and submits feedback to the user's order partner for a line item in the order. For each order, the order partner is the other participant in the transaction, either the buyer or seller, depending on the eBay user associated with the user token. This method allows users to provide detailed information about the transaction, including the feedback rating, comments, and seller delivery. You can also add images to your feedback.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>A seller can only provide a comment for a buyer, but a buyer can provide a comment plus provide ratings on a number of metrics for a seller.</span></p> <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>The feedback must adhere to community guidelines and be relevant to the transaction.</span></p> <p>When leaving feedback, keep the following in mind:<ul><li>Your feedback score is not affected when you leave feedback</li><li>Feedback can only be revised once after it is submitted</li></ul></p><p>For additional information on leaving feedback, see the following:<ul><li><a href="https://www.ebay.com/help/buying/leaving-feedback-sellers/leaving-feedback-sellers?id=4007"  target="_blank">Leaving feedback for sellers</a></li><li><a href="https://www.ebay.com/help/selling/leaving-feedback-buyers/leaving-feedback-buyers?id=4078"  target="_blank">Leaving feedback for buyers</a></li></ul></p><p>A successful call to this method returns a feedback ID, which is a unique identifier for the newly created feedback and allows for reference and tracking. </p>
        param body: Request body for leaving feedback. Required fields: commentText (the text of the feedback comment), commentType (acceptable values - [POSITIVE, NEUTRAL, NEGATIVE]), listingId (the listingId of the item the feedback is being left for), transactionId (the transactionId for the order), orderLineItemId (Search by order line item ID. order line item id is a concatenation of listing ID and transaction ID, joined by `-`. Ex `listing_id-transaction_id`), sellerRatings (array of ratings with keys - [ON_TIME_DELIVERY, ITEM_AS_DESCRIBED, COMMUNICATION, SHIPPING_CHARGES, SHIPPING_TIME]), images (array of images with url field, can add upto 5 images)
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
    
    def with_url(self,raw_url: str) -> FeedbackRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: FeedbackRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return FeedbackRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class FeedbackRequestBuilderGetQueryParameters():
        """
        This method enables users to retrieve feedback for any specified user ID and feedback type (sent or received). You can refine the results using optional query parameters such as its feedback ID, listing ID, or order line item ID or by applying one or more filters.<p>Applying filters can narrow results using criteria such as comment type, photos, or topics identified through AI-based analysis. When filtering for feedback with photos (<code>filterImage:true</code>), only entries with images (entries that include image URLs) are returned. Additionally, feedback can be refined for the number of days to look back, the role of the user providing the feedback, and whether to include automated feedback entries left by eBay.</p><p>Sorting and pagination features help organize and navigate returned items efficiently.</p><p>Returned data includes feedback details (such as comment text and type), feedback ratings (covering criteria like overall experience and, for sellers, item description, shipping time, and communication), role and attributes of the feedback giver, line item and transaction summaries, images, and any available topics. See the <strong>filter</strong> query parameter for additional information. Privacy is safeguarded by restricting the amount of detail visible to users, depending on their context. When accessing another user's feedback without logging in, buyer names are masked and seller names are shown. Logged-in users viewing their own feedback see all names, while those viewing other users' feedback will encounter some masking.</p>
        """
        # Use this field to only return a specific feedback record by its feedback ID. <br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>If this query parameter is used, no other filters will be applicable.</span></p>
        feedback_id: Optional[str] = None

        # Use this field to specify the type of feedback records to return. Acceptable values include the following: <br><ul><li><strong>FEEDBACK_RECEIVED</strong>: Retrieve feedback received by the specified user.</li><li><strong>FEEDBACK_SENT</strong>: Retrieve feedback sent by the specified user.</li></ul><p>If not specified, both feedback received and feedback left for the user shall be retrieved.</p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>When using <strong>FEEDBACK_SENT</strong>, it is recommended to also filter <strong>feedback_id</strong> to target results accurately.</span></p>
        feedback_type: Optional[str] = None

        # Use this parameter to limit the response based on the specified filter parameters as follows: <br><ul><li><strong>commentType</strong>: Return only feedback with the set type of comments. Comment types available are <code>POSITIVE</code>, <code>NEUTRAL</code>, or <code>NEGATIVE</code>. <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Sellers can only provide positive feedback.</span></p> </li><li><strong>filterImage</strong>: Return feedback dependent on if images are included. Filter values available:<ul><li><code>true</code>: Return only feedback with images</li><li><code>false</code>: Return feedback with or without images</li></ul></li><li><strong>topics</strong>: Uses AI to generate items returned that are associated with the set topic. For example, if you set <code>topics:shipping</code>, only feedback comments about shipping are returned. Topics available are <code>shipping</code>, <code>service</code>, <code>packaging</code>, <code>description</code>, <code>seller-satisfaction</code>, <code>overall-satisfaction</code>, <code>refund</code>, <code>inventory</code>, <code>customer loyalty</code>, <code>seller-other</code>, <code>quality</code>, <code>price</code>, <code>condition</code>, <code>fit</code>, <code>appearance</code>, <code>dimensions</code>, <code>usage</code>, <code>product-satisfaction</code>, <code>product-other</code>, and <code>extras</code>.<br><br>See <a href="/develop/guides-v2/communications/sell-communications-guide#retrieve-ai-filtered-items" target="_blank">Retrieve AI-filtered feedback</a> for an example.</li><li><strong>period</strong>: Filter results by the number of days to look back for feedback. If not set, lifetime results are returned. Supported values available are <code>7</code>, <code>30</code>, <code>90</code>, <code>180</code>, or <code>365</code>.</li><li><strong>role</strong>: Filter results by the role of the user providing feedback. Roles available are <code>BUYER</code> or <code>SELLER</code>.</li><li><strong>showAutomatedFeedback</strong>: Filter results to include automated feedback left by eBay  entries. For sellers with less than a 10 feedback score, an automated feedback message on behalf of eBay is returned.<ul><li><code>true</code>: Return automated feedback including both user and eBay generated feedback</li><li><code>false</code>: Do not return eBay's automatic feedback for seller in response (default)</li></ul></li></ul>Send the filter as a query parameter in a comma-separated <em>name</em>:<em>value</em> list. For example:  <br><br><code>filter=commentType:POSITIVE,filterImage:true,topics:fit,period:30,role:SELLER,showAutomatedFeedback:true</code></p>
        filter: Optional[str] = None

        # Use this parameter to set the maximum number of items to return per page of data.<br><p>Use this parameter in conjunction with the <strong>offset</strong> parameter to control the pagination of the output. For example, with offset set to <code>20</code> and limit set to <code>10</code>, the call retrieves entries 21 through 30 from the result set.</p><p> Although this field is optional, if omitted the default value of <code>25</code> is used.</p><p><strong>Default: </strong>25</p><p><strong>Minimum: </strong>1</p><p><strong>Maximum: </strong>200</p>
        limit: Optional[str] = None

        # Use this field to limit feedback entries to those associated with a specified listing.
        listing_id: Optional[str] = None

        # Use this field to specify the number of line items to skip in the result set. This is used with the <code>limit</code> field to control the pagination of the output. For example:<br><ul><li>If <strong>offset</strong> is <code>0</code> and <strong>limit</strong> is <code>10</code>, the method will retrieve items 1-10 from the list of line items returned.</li><li>If <strong>offset</strong> is <code>10</code> and <strong>limit</strong> is <code>10</code>, the method will retrieve items 11-20 from the list of line items returned.</li></ul><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>This feature employs a zero-based list, where the first line item in the list has an offset of 0.</span></p><p>If this parameter is not set, its value defaults to <code>0</code> which returns the first page of records.</p><p><strong>Default:</strong> 0</p>
        offset: Optional[str] = None

        # Use this field to retrieve specific feedback entries related to an order line item ID. A maximum of two entries may be retrieved: feedback left by the buyer and feedback left by the seller. <br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>If this query parameter is set, no other filters will be applicable.</span></p>
        order_line_item_id: Optional[str] = None

        # Use this parameter to configure the order of the returned items. The time is based on when the buyer paid for the line item. Acceptable values include the following:<br><ul><li><strong>RELEVANCE</strong>: Sorts items by relevance (default). This sort takes into account any available factors such as a comment score, comment type (positive, negative, neutral), how long ago the comment was left, or the length of the comment.</li><li><strong>TIME</strong>: Sorts items by end time from newest to oldest.</li></ul><p>If this parameter is omitted, its value defaults to <strong>RELEVANCE</strong>.</p><p><strong>Default: </strong><code>RELEVANCE</code></p>
        sort: Optional[str] = None

        # Use this field to limit feedback entries to those associated with the specified transaction ID.
        transaction_id: Optional[str] = None

        # Use this field to specify the unique identifier user ID (eBay username of the user) of the account for which feedback is being retrieved.<br><br><span class="tablenote"><strong>Note:</strong> Both usernames and public user IDs will be accepted in this field. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>.</span>
        user_id: Optional[str] = None

    
    @dataclass
    class FeedbackRequestBuilderGetRequestConfiguration(RequestConfiguration[FeedbackRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class FeedbackRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

