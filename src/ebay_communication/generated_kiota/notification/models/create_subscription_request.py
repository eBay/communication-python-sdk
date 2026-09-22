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
class CreateSubscriptionRequest(AdditionalDataHolder, Parsable):
    """
    This type contains information about a subscription request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the destination endpoint that will receive notifications associated with this subscription. Use the <a href="/develop/api/sell/notification_api#sell-notification_api-destination-getdestinations">getDestinations</a>  method to retrieve destination IDs.
    destination_id: Optional[str] = None
    # The payload associated with the notification topic. Use <a href="/develop/api/sell/notification_api#sell-notification_api-topic-gettopics">getTopics</a> or <a href="/api-docs/commerce/notification/resources/topic/methods/getTopic">getTopic</a> to get the supported payload for the topic.
    payload: Optional[SubscriptionPayloadDetail] = None
    # Set the status of the subscription to <code>ENABLED</code> or <code>DISABLED</code>.
    status: Optional[SubscriptionStatusEnum] = None
    # The unique identifier of the notification topic to subscribe to. Use <a href="/develop/api/sell/notification_api#sell-notification_api-topic-gettopics">getTopics</a> to get topic IDs.
    topic_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateSubscriptionRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateSubscriptionRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateSubscriptionRequest()
    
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
            "destinationId": lambda n : setattr(self, 'destination_id', n.get_str_value()),
            "payload": lambda n : setattr(self, 'payload', n.get_object_value(SubscriptionPayloadDetail)),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(SubscriptionStatusEnum)),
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
        writer.write_str_value("destinationId", self.destination_id)
        writer.write_object_value("payload", self.payload)
        writer.write_enum_value("status", self.status)
        writer.write_str_value("topicId", self.topic_id)
        writer.write_additional_data_value(self.additional_data)
    

