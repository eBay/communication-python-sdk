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
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .delivery_config import DeliveryConfig
    from .destination_status_enum import DestinationStatusEnum

@dataclass
class DestinationRequest(AdditionalDataHolder, Parsable):
    """
    A type that contains information about the destination request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is used to specify the destination endpoint and verification token associated with this endpoint.
    delivery_config: Optional[DeliveryConfig] = None
    # The seller-specified name for the destination endpoint.
    name: Optional[str] = None
    # This field sets the status for the destination endpoint as <code>ENABLED</code> or <code>DISABLED</code>.<br><br><span class="tablenote"><b>Note:</b> The <b>MARKED_DOWN</b> value is set by eBay systems and cannot be used in a create or update call by applications.</span>
    status: Optional[DestinationStatusEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DestinationRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DestinationRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DestinationRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .delivery_config import DeliveryConfig
        from .destination_status_enum import DestinationStatusEnum

        from .delivery_config import DeliveryConfig
        from .destination_status_enum import DestinationStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "deliveryConfig": lambda n : setattr(self, 'delivery_config', n.get_object_value(DeliveryConfig)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(DestinationStatusEnum)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value("deliveryConfig", self.delivery_config)
        writer.write_str_value("name", self.name)
        writer.write_enum_value("status", self.status)
        writer.write_additional_data_value(self.additional_data)
    

