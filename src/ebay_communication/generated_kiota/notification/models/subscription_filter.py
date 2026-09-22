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
    from .subscription_filter_filter_schema import SubscriptionFilter_filterSchema
    from .subscription_filter_status import SubscriptionFilterStatus

@dataclass
class SubscriptionFilter(AdditionalDataHolder, Parsable):
    """
    This type defines filter details for the specified subscription filter.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The creation date for this subscription filter.
    creation_date: Optional[str] = None
    # The unique identifier for this subscription filter.
    filter_id: Optional[str] = None
    # The content of this subscription filter as a valid <a href="https://json-schema.org " target="_blank">JSON Schema Core document</a> (version 2020-12 or later). The <strong>filterSchema</strong> provided must describe the subscription's notification payload such that it supplies valid criteria to filter the subscription's notifications.
    filter_schema: Optional[SubscriptionFilter_filterSchema] = None
    # The status of this subscription filter.
    filter_status: Optional[SubscriptionFilterStatus] = None
    # The unique identifier for the subscription.
    subscription_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubscriptionFilter:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubscriptionFilter
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubscriptionFilter()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .subscription_filter_filter_schema import SubscriptionFilter_filterSchema
        from .subscription_filter_status import SubscriptionFilterStatus

        from .subscription_filter_filter_schema import SubscriptionFilter_filterSchema
        from .subscription_filter_status import SubscriptionFilterStatus

        fields: dict[str, Callable[[Any], None]] = {
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_str_value()),
            "filterId": lambda n : setattr(self, 'filter_id', n.get_str_value()),
            "filterSchema": lambda n : setattr(self, 'filter_schema', n.get_object_value(SubscriptionFilter_filterSchema)),
            "filterStatus": lambda n : setattr(self, 'filter_status', n.get_enum_value(SubscriptionFilterStatus)),
            "subscriptionId": lambda n : setattr(self, 'subscription_id', n.get_str_value()),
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
        writer.write_str_value("creationDate", self.creation_date)
        writer.write_str_value("filterId", self.filter_id)
        writer.write_object_value("filterSchema", self.filter_schema)
        writer.write_enum_value("filterStatus", self.filter_status)
        writer.write_str_value("subscriptionId", self.subscription_id)
        writer.write_additional_data_value(self.additional_data)
    

