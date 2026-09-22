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
    from .context_enum import ContextEnum
    from .payload_detail import PayloadDetail
    from .scope_enum import ScopeEnum
    from .status_enum import StatusEnum

@dataclass
class Topic(AdditionalDataHolder, Parsable):
    """
    A type that describes the details of the topic.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The authorization scopes required to subscribe to this topic.
    authorization_scopes: Optional[list[str]] = None
    # The business context associated with this topic.
    context: Optional[ContextEnum] = None
    # The description of the topic.
    description: Optional[str] = None
    # The indicator of whether this topic is filterable or not.
    filterable: Optional[bool] = None
    # The scope of this topic.
    scope: Optional[ScopeEnum] = None
    # The status of this topic.
    status: Optional[StatusEnum] = None
    # The supported payloads for this topic.
    supported_payloads: Optional[list[PayloadDetail]] = None
    # The unique identifier for the topic.
    topic_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Topic:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Topic
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Topic()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .context_enum import ContextEnum
        from .payload_detail import PayloadDetail
        from .scope_enum import ScopeEnum
        from .status_enum import StatusEnum

        from .context_enum import ContextEnum
        from .payload_detail import PayloadDetail
        from .scope_enum import ScopeEnum
        from .status_enum import StatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "authorizationScopes": lambda n : setattr(self, 'authorization_scopes', n.get_collection_of_primitive_values(str)),
            "context": lambda n : setattr(self, 'context', n.get_enum_value(ContextEnum)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "filterable": lambda n : setattr(self, 'filterable', n.get_bool_value()),
            "scope": lambda n : setattr(self, 'scope', n.get_enum_value(ScopeEnum)),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(StatusEnum)),
            "supportedPayloads": lambda n : setattr(self, 'supported_payloads', n.get_collection_of_object_values(PayloadDetail)),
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
        writer.write_collection_of_primitive_values("authorizationScopes", self.authorization_scopes)
        writer.write_enum_value("context", self.context)
        writer.write_str_value("description", self.description)
        writer.write_bool_value("filterable", self.filterable)
        writer.write_enum_value("scope", self.scope)
        writer.write_enum_value("status", self.status)
        writer.write_collection_of_object_values("supportedPayloads", self.supported_payloads)
        writer.write_str_value("topicId", self.topic_id)
        writer.write_additional_data_value(self.additional_data)
    

