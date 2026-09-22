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
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .item.with_public_key_item_request_builder import WithPublic_key_ItemRequestBuilder

class Public_keyRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /public_key
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Public_keyRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/public_key", path_parameters)
    
    def by_public_key_id(self,public_key_id: str) -> WithPublic_key_ItemRequestBuilder:
        """
        Gets an item from the ebay_communication.generated_kiota.notification.public_key.item collection
        param public_key_id: The unique key ID that is used to retrieve the public key.<br><br><span class="tablenote"><b>Note: </b>This is retrieved from the <b>X-EBAY-SIGNATURE</b> header that is included with the push notification.</span>
        Returns: WithPublic_key_ItemRequestBuilder
        """
        if public_key_id is None:
            raise TypeError("public_key_id cannot be null.")
        from .item.with_public_key_item_request_builder import WithPublic_key_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["public_key_id"] = public_key_id
        return WithPublic_key_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    

