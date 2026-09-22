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
class ConversationDetail(AdditionalDataHolder, Parsable):
    """
    This type defines the details of a conversation, such as its ID, status, type, and latest message.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the conversation.
    conversation_id: Optional[str] = None
    # This value indicates the current status of the conversation, such as <code>ACTIVE</code> or <code>ARCHIVED</code>.
    conversation_status: Optional[str] = None
    # This value indicates the title of the conversation.
    conversation_title: Optional[str] = None
    # This value indicates the type of the conversation, such as <code>FROM_EBAY</code> or <code>FROM_MEMBERS</code>.
    conversation_type: Optional[str] = None
    # This value indicates the date the conversation was created in ISO 8601 format.
    created_date: Optional[str] = None
    # This container returns the latest message in the conversation and its details.
    latest_message: Optional[MessageDetail] = None
    # This value indicates the reference ID associated with the corresponding <strong>referenceType</strong> value.<br><br>In the case of a <code>LISTING</code> <strong>referenceType</strong>, this value will be the item ID value of the associated listing.
    reference_id: Optional[str] = None
    # This value indicates the reference type, if applicable, associated with the conversation.<br><br>The reference type is used to specify what the conversation is in reference to. For example, a value of <code>LISTING</code> specifies that the conversation is associated with a specific listing. The item ID associated with this listing will then be returned in the <strong>referenceId</strong> field.<br><br>Currently, only the <code>LISTING</code> reference type is supported.
    reference_type: Optional[str] = None
    # This value indicates the number of unread messages in the conversation.
    unread_count: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ConversationDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ConversationDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ConversationDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .message_detail import MessageDetail

        from .message_detail import MessageDetail

        fields: dict[str, Callable[[Any], None]] = {
            "conversationId": lambda n : setattr(self, 'conversation_id', n.get_str_value()),
            "conversationStatus": lambda n : setattr(self, 'conversation_status', n.get_str_value()),
            "conversationTitle": lambda n : setattr(self, 'conversation_title', n.get_str_value()),
            "conversationType": lambda n : setattr(self, 'conversation_type', n.get_str_value()),
            "createdDate": lambda n : setattr(self, 'created_date', n.get_str_value()),
            "latestMessage": lambda n : setattr(self, 'latest_message', n.get_object_value(MessageDetail)),
            "referenceId": lambda n : setattr(self, 'reference_id', n.get_str_value()),
            "referenceType": lambda n : setattr(self, 'reference_type', n.get_str_value()),
            "unreadCount": lambda n : setattr(self, 'unread_count', n.get_int_value()),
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
        writer.write_str_value("conversationId", self.conversation_id)
        writer.write_str_value("conversationStatus", self.conversation_status)
        writer.write_str_value("conversationTitle", self.conversation_title)
        writer.write_str_value("conversationType", self.conversation_type)
        writer.write_str_value("createdDate", self.created_date)
        writer.write_object_value("latestMessage", self.latest_message)
        writer.write_str_value("referenceId", self.reference_id)
        writer.write_str_value("referenceType", self.reference_type)
        writer.write_int_value("unreadCount", self.unread_count)
        writer.write_additional_data_value(self.additional_data)
    

