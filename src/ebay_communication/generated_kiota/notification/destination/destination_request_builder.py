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
    from ..models.destination_request import DestinationRequest
    from ..models.destination_search_response import DestinationSearchResponse
    from ..models.error import Error
    from .destination_post_response import DestinationPostResponse
    from .item.with_destination_item_request_builder import WithDestination_ItemRequestBuilder

class DestinationRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /destination
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new DestinationRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/destination{?continuation_token*,limit*}", path_parameters)
    
    def by_destination_id(self,destination_id: str) -> WithDestination_ItemRequestBuilder:
        """
        Gets an item from the ebay_communication.generated_kiota.notification.destination.item collection
        param destination_id: The unique identifier of the destination to retrieve. Use <a href="/develop/api/sell/notification_api#sell-notification_api-destination-getdestinations">getDestinations</a> to retrieve destination IDs.
        Returns: WithDestination_ItemRequestBuilder
        """
        if destination_id is None:
            raise TypeError("destination_id cannot be null.")
        from .item.with_destination_item_request_builder import WithDestination_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["destination_id"] = destination_id
        return WithDestination_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[DestinationRequestBuilderGetQueryParameters]] = None) -> Optional[DestinationSearchResponse]:
        """
        This method allows applications to retrieve a paginated collection of destination resources and related details. The details include the destination names, statuses, and configurations, including the endpoints and verification tokens.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[DestinationSearchResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.destination_search_response import DestinationSearchResponse

        return await self.request_adapter.send_async(request_info, DestinationSearchResponse, error_mapping)
    
    async def post(self,body: DestinationRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[DestinationPostResponse]:
        """
        This method allows applications to create a destination. A destination is an endpoint that receives HTTP push notifications.<br><br>A single destination for all topics is valid, as are individual destinations for each topic.<br><br>To update a destination, use the <a href="/develop/api/sell/notification_api#sell-notification_api-destination-updatedestination">updateDestination</a> call.<br><br>The destination created will need to be referenced while creating or updating a subscription to a topic.<br><br><span class="tablenote"><b>Note:</b> The destination should be created and ready to respond with the expected <b>challengeResponse</b> for the endpoint to be registered successfully. See the <a href="/develop/guides/sell/sell-communications-guide#retrievingeBaynotifications">Communications Guide</a> for more information.
        param body: The create destination request.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[DestinationPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "409": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .destination_post_response import DestinationPostResponse

        return await self.request_adapter.send_async(request_info, DestinationPostResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[DestinationRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method allows applications to retrieve a paginated collection of destination resources and related details. The details include the destination names, statuses, and configurations, including the endpoints and verification tokens.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: DestinationRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method allows applications to create a destination. A destination is an endpoint that receives HTTP push notifications.<br><br>A single destination for all topics is valid, as are individual destinations for each topic.<br><br>To update a destination, use the <a href="/develop/api/sell/notification_api#sell-notification_api-destination-updatedestination">updateDestination</a> call.<br><br>The destination created will need to be referenced while creating or updating a subscription to a topic.<br><br><span class="tablenote"><b>Note:</b> The destination should be created and ready to respond with the expected <b>challengeResponse</b> for the endpoint to be registered successfully. See the <a href="/develop/guides/sell/sell-communications-guide#retrievingeBaynotifications">Communications Guide</a> for more information.
        param body: The create destination request.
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
    
    def with_url(self,raw_url: str) -> DestinationRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: DestinationRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return DestinationRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class DestinationRequestBuilderGetQueryParameters():
        """
        This method allows applications to retrieve a paginated collection of destination resources and related details. The details include the destination names, statuses, and configurations, including the endpoints and verification tokens.
        """
        # This string value can be used to return the next page in the result set. The string to use here is returned in the <b>next</b> field of the current page of results.
        continuation_token: Optional[str] = None

        # The maximum number of destinations to return per page from the result set.<br><br><b>Min:</b> 10<br><br><b>Max:</b> 100<br><br><b>Default:</b> 20
        limit: Optional[str] = None

    
    @dataclass
    class DestinationRequestBuilderGetRequestConfiguration(RequestConfiguration[DestinationRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class DestinationRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

