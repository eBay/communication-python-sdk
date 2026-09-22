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
    from .reference import Reference

@dataclass
class SendMessageRequest(AdditionalDataHolder, Parsable):
    """
    This type defines the request payload of the <strong>sendMessage</strong> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field specifies the unique identifier of the conversation in which to send the message.<br><br>Use the <a href="/develop/api/sell/message_api#sell-message_api-conversation-getconversations">getConversations</a> method to retrieve conversation ID values.<br><br>This field is required if sending a message in an existing conversation.
    conversation_id: Optional[str] = None
    # This boolean indicates whether a copy of the message should be emailed to the sender.<br><br>If this boolean is input as <code>true</code>, a copy of the message will be emailed to the sender.
    email_copy_to_sender: Optional[bool] = None
    # This array lists the individual forms of media, if any, to be attached to the message.<br><br>Up to five individual forms of media may be sent per message. If more than five are specified in this array, an error will occur and the call will fail.
    message_media: Optional[list[MessageMedia]] = None
    # The text of the message.<br><br><strong>Maximum length:</strong> 2000 characters
    message_text: Optional[str] = None
    # This field specifies the eBay username of the entity to whom to send the message.<br><br>This field is required if starting a new conversation with another eBay user.<br><br><span class="tablenote"><strong>Note:</strong> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>.</span>
    other_party_username: Optional[str] = None
    # This container should be used if the new or existing conversation is related to a specific eBay listing.<br><br>For example, a <strong>referenceType</strong> of <code>LISTING</code> and an associated <strong>referenceId</strong> will specify the item ID value of the listing associated with the message.
    reference: Optional[Reference] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SendMessageRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SendMessageRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SendMessageRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .message_media import MessageMedia
        from .reference import Reference

        from .message_media import MessageMedia
        from .reference import Reference

        fields: dict[str, Callable[[Any], None]] = {
            "conversationId": lambda n : setattr(self, 'conversation_id', n.get_str_value()),
            "emailCopyToSender": lambda n : setattr(self, 'email_copy_to_sender', n.get_bool_value()),
            "messageMedia": lambda n : setattr(self, 'message_media', n.get_collection_of_object_values(MessageMedia)),
            "messageText": lambda n : setattr(self, 'message_text', n.get_str_value()),
            "otherPartyUsername": lambda n : setattr(self, 'other_party_username', n.get_str_value()),
            "reference": lambda n : setattr(self, 'reference', n.get_object_value(Reference)),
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
        writer.write_bool_value("emailCopyToSender", self.email_copy_to_sender)
        writer.write_collection_of_object_values("messageMedia", self.message_media)
        writer.write_str_value("messageText", self.message_text)
        writer.write_str_value("otherPartyUsername", self.other_party_username)
        writer.write_object_value("reference", self.reference)
        writer.write_additional_data_value(self.additional_data)
    

