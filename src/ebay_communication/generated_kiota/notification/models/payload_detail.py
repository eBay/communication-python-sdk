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
class PayloadDetail(AdditionalDataHolder, Parsable):
    """
    A type that describes the details about a topic's payload.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The supported delivery protocols.
    delivery_protocol: Optional[ProtocolEnum] = None
    # A deprecation indicator.
    deprecated: Optional[bool] = None
    # The supported format. Presently, <code>JSON</code> is the only supported format.
    format: Optional[list[FormatTypeEnum]] = None
    # The supported schema version.
    schema_version: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PayloadDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PayloadDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PayloadDetail()
    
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
            "deprecated": lambda n : setattr(self, 'deprecated', n.get_bool_value()),
            "format": lambda n : setattr(self, 'format', n.get_collection_of_enum_values(FormatTypeEnum)),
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
        writer.write_bool_value("deprecated", self.deprecated)
        writer.write_collection_of_enum_values("format", self.format)
        writer.write_str_value("schemaVersion", self.schema_version)
        writer.write_additional_data_value(self.additional_data)
    

