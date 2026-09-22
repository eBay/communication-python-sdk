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
    from .conversations_metadata import ConversationsMetadata
    from .conversations_response import ConversationsResponse

@dataclass
class BulkUpdateConversationsResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the response payload of the <strong>bulkUpdateConversation</strong> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container returns metadata from the call, such as how many conversations were updated, how many succeeded, and how many failed.
    conversations_metadata: Optional[ConversationsMetadata] = None
    # This array returns a list of each conversation specified in the request and if the requested update was successful or failed.
    conversations_response: Optional[list[ConversationsResponse]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BulkUpdateConversationsResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BulkUpdateConversationsResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BulkUpdateConversationsResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .conversations_metadata import ConversationsMetadata
        from .conversations_response import ConversationsResponse

        from .conversations_metadata import ConversationsMetadata
        from .conversations_response import ConversationsResponse

        fields: dict[str, Callable[[Any], None]] = {
            "conversationsMetadata": lambda n : setattr(self, 'conversations_metadata', n.get_object_value(ConversationsMetadata)),
            "conversationsResponse": lambda n : setattr(self, 'conversations_response', n.get_collection_of_object_values(ConversationsResponse)),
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
        writer.write_object_value("conversationsMetadata", self.conversations_metadata)
        writer.write_collection_of_object_values("conversationsResponse", self.conversations_response)
        writer.write_additional_data_value(self.additional_data)
    

