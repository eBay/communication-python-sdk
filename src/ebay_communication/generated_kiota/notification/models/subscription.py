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
    from .subscription_payload_detail import SubscriptionPayloadDetail
    from .subscription_status_enum import SubscriptionStatusEnum

@dataclass
class Subscription(AdditionalDataHolder, Parsable):
    """
    A type that describes the subscription.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The creation date for this subscription.
    creation_date: Optional[str] = None
    # The unique identifier for the destination associated with this subscription.
    destination_id: Optional[str] = None
    # The unique identifier for the filter associated with this subscription.
    filter_id: Optional[str] = None
    # The payload associated with this subscription.
    payload: Optional[SubscriptionPayloadDetail] = None
    # The status of this subscription.
    status: Optional[SubscriptionStatusEnum] = None
    # The unique identifier for the subscription.
    subscription_id: Optional[str] = None
    # The unique identifier for the topic associated with this subscription.
    topic_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Subscription:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Subscription
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Subscription()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .subscription_payload_detail import SubscriptionPayloadDetail
        from .subscription_status_enum import SubscriptionStatusEnum

        from .subscription_payload_detail import SubscriptionPayloadDetail
        from .subscription_status_enum import SubscriptionStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_str_value()),
            "destinationId": lambda n : setattr(self, 'destination_id', n.get_str_value()),
            "filterId": lambda n : setattr(self, 'filter_id', n.get_str_value()),
            "payload": lambda n : setattr(self, 'payload', n.get_object_value(SubscriptionPayloadDetail)),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(SubscriptionStatusEnum)),
            "subscriptionId": lambda n : setattr(self, 'subscription_id', n.get_str_value()),
            "topicId": lambda n : setattr(self, 'topic_id', n.get_str_value()),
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
        writer.write_str_value("destinationId", self.destination_id)
        writer.write_str_value("filterId", self.filter_id)
        writer.write_object_value("payload", self.payload)
        writer.write_enum_value("status", self.status)
        writer.write_str_value("subscriptionId", self.subscription_id)
        writer.write_str_value("topicId", self.topic_id)
        writer.write_additional_data_value(self.additional_data)
    

