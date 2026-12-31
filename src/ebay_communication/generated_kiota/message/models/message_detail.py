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
    from .message_media import MessageMedia

@dataclass
class MessageDetail(AdditionalDataHolder, Parsable):
    """
    This type defines the message details for a conversation.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The date, in ISO 8601 format, on which the message was received.
    created_date: Optional[str] = None
    # The message text.
    message_body: Optional[str] = None
    # The unique identifier of the message.
    message_id: Optional[str] = None
    # This array returns a list, if applicable, of media attached to the message.
    message_media: Optional[list[MessageMedia]] = None
    # This boolean indicates if the message has been viewed by the recipient.<br><br>If this boolean is returned as <code>true</code>, the message has been read. If this boolean is returned as <code>false</code>, the message has not been read.
    read_status: Optional[bool] = None
    # The eBay username of the message recipient.<br><br><span class="tablenote"><strong>Note:</strong> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>.</span>
    recipient_username: Optional[str] = None
    # The eBay username of the message sender.<br><br><span class="tablenote"><strong>Note:</strong> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>.</span>
    sender_username: Optional[str] = None
    # The subject line of the message.
    subject: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> MessageDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: MessageDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return MessageDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .message_media import MessageMedia

        from .message_media import MessageMedia

        fields: dict[str, Callable[[Any], None]] = {
            "createdDate": lambda n : setattr(self, 'created_date', n.get_str_value()),
            "messageBody": lambda n : setattr(self, 'message_body', n.get_str_value()),
            "messageId": lambda n : setattr(self, 'message_id', n.get_str_value()),
            "messageMedia": lambda n : setattr(self, 'message_media', n.get_collection_of_object_values(MessageMedia)),
            "readStatus": lambda n : setattr(self, 'read_status', n.get_bool_value()),
            "recipientUsername": lambda n : setattr(self, 'recipient_username', n.get_str_value()),
            "senderUsername": lambda n : setattr(self, 'sender_username', n.get_str_value()),
            "subject": lambda n : setattr(self, 'subject', n.get_str_value()),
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
        writer.write_str_value("createdDate", self.created_date)
        writer.write_str_value("messageBody", self.message_body)
        writer.write_str_value("messageId", self.message_id)
        writer.write_collection_of_object_values("messageMedia", self.message_media)
        writer.write_bool_value("readStatus", self.read_status)
        writer.write_str_value("recipientUsername", self.recipient_username)
        writer.write_str_value("senderUsername", self.sender_username)
        writer.write_str_value("subject", self.subject)
        writer.write_additional_data_value(self.additional_data)
    

