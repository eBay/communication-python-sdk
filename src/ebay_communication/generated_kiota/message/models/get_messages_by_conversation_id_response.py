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
    from .message_detail import MessageDetail

@dataclass
class GetMessagesByConversationIdResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the response payload of the <strong>getConversation</strong> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The current status of the conversation, such as <code>ACTIVE</code> or <code>ARCHIVE</code>. 
    conversation_status: Optional[str] = None
    # The title of the conversation.
    conversation_title: Optional[str] = None
    # The type of the conversation, such as <code>FROM_EBAY</code> or <code>FROM_MEMBERS</code>.
    conversation_type: Optional[str] = None
    # The URI to the current page of results.
    href: Optional[str] = None
    # The value of the <strong>limit</strong> parameter submitted in the request.
    limit: Optional[int] = None
    # This array returns a list of messages from the specified conversation.
    messages: Optional[list[MessageDetail]] = None
    # The URI for the next page of results.<br><br>This value is only returned if there is an additional page of results in the result set.
    next: Optional[str] = None
    # The value of the <strong>offset</strong> parameter submitted in the request.
    offset: Optional[int] = None
    # The URI for the previous page of results.<br><br>This value is only returned if there is a previous page of results in the result set.
    prev: Optional[str] = None
    # The total number of entries returned in the result set.
    total: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetMessagesByConversationIdResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetMessagesByConversationIdResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetMessagesByConversationIdResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .message_detail import MessageDetail

        from .message_detail import MessageDetail

        fields: dict[str, Callable[[Any], None]] = {
            "conversationStatus": lambda n : setattr(self, 'conversation_status', n.get_str_value()),
            "conversationTitle": lambda n : setattr(self, 'conversation_title', n.get_str_value()),
            "conversationType": lambda n : setattr(self, 'conversation_type', n.get_str_value()),
            "href": lambda n : setattr(self, 'href', n.get_str_value()),
            "limit": lambda n : setattr(self, 'limit', n.get_int_value()),
            "messages": lambda n : setattr(self, 'messages', n.get_collection_of_object_values(MessageDetail)),
            "next": lambda n : setattr(self, 'next', n.get_str_value()),
            "offset": lambda n : setattr(self, 'offset', n.get_int_value()),
            "prev": lambda n : setattr(self, 'prev', n.get_str_value()),
            "total": lambda n : setattr(self, 'total', n.get_int_value()),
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
        writer.write_str_value("conversationStatus", self.conversation_status)
        writer.write_str_value("conversationTitle", self.conversation_title)
        writer.write_str_value("conversationType", self.conversation_type)
        writer.write_str_value("href", self.href)
        writer.write_int_value("limit", self.limit)
        writer.write_collection_of_object_values("messages", self.messages)
        writer.write_str_value("next", self.next)
        writer.write_int_value("offset", self.offset)
        writer.write_str_value("prev", self.prev)
        writer.write_int_value("total", self.total)
        writer.write_additional_data_value(self.additional_data)
    

