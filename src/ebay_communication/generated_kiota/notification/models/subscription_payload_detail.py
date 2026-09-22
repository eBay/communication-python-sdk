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
    from .format_type_enum import FormatTypeEnum
    from .protocol_enum import ProtocolEnum

@dataclass
class SubscriptionPayloadDetail(AdditionalDataHolder, Parsable):
    """
    A type that describes the details of the subscription payload.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The supported delivery protocol of the notification topic.<br><br><span class="tablenote"><b>Note:</b> <code>HTTPS</code> is currently the only supported delivery protocol of all notification topics. </span>
    delivery_protocol: Optional[ProtocolEnum] = None
    # The supported data format of the payload.<br><br><span class="tablenote"><b>Note:</b> JSON is currently the only supported format for all notification topics.</span>
    format: Optional[FormatTypeEnum] = None
    # The supported schema version for the notification topic. See the <b>supportedPayloads.schemaVersion</b> field for the topic in <a href="/develop/api/sell/notification_api#sell-notification_api-topic-gettopics">getTopics</a> or <a href="/api-docs/commerce/notification/resources/topic/methods/getTopic">getTopic</a> response.
    schema_version: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubscriptionPayloadDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubscriptionPayloadDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubscriptionPayloadDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .format_type_enum import FormatTypeEnum
        from .protocol_enum import ProtocolEnum

        from .format_type_enum import FormatTypeEnum
        from .protocol_enum import ProtocolEnum

        fields: dict[str, Callable[[Any], None]] = {
            "deliveryProtocol": lambda n : setattr(self, 'delivery_protocol', n.get_enum_value(ProtocolEnum)),
            "format": lambda n : setattr(self, 'format', n.get_enum_value(FormatTypeEnum)),
            "schemaVersion": lambda n : setattr(self, 'schema_version', n.get_str_value()),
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
        writer.write_enum_value("deliveryProtocol", self.delivery_protocol)
        writer.write_enum_value("format", self.format)
        writer.write_str_value("schemaVersion", self.schema_version)
        writer.write_additional_data_value(self.additional_data)
    

