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

@dataclass
class UpdateConversationRequest(AdditionalDataHolder, Parsable):
    """
    This type defines the request payload of the <strong>updateConversation</strong> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field specifies the unique identifier of the conversation that is to be updated.<br><br>Use the <a href="/develop/api/sell/message_api#sell-message_api-conversation-getconversations">getConversations</a> method to retrieve conversation ID values.
    conversation_id: Optional[str] = None
    # This field specifies the status for which to update the specified conversation.<br><br><strong>Valid values:</strong><ul><li><code>ACTIVE</code></li><li><code>ARCHIVE</code></li><li><code>DELETE</code></li></ul><span class="tablenote"><strong>Note:</strong> This field should not be used in conjunction with the <strong>read</strong> field. If both fields are input in the request, only the <strong>read</strong> status will be updated for the specified conversation and the <strong>conversationStatus</strong> field will be ignored.</span>
    conversation_status: Optional[str] = None
    # This field specifies the existing type of the conversation being updated.<br><br><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></strong></span></span> This value <strong>cannot</strong> be updated using this method but is required as part of the request payload.</p></div><br><strong>Valid values:</strong><ul><li><code>FROM_MEMBERS</code></li><li><code>FROM_EBAY</code></li></ul>
    conversation_type: Optional[str] = None
    # This boolean specifies the read status for which to update the conversation.<br><br>If set to <code>true</code>, the conversation will update to 'read', and if set to <code>false</code>, the conversation will update to 'unread'.<br><br><span class="tablenote"><strong>Note:</strong> This field should not be used in conjunction with the <strong>conversationStatus</strong> field. If both fields are input in the request, only the <strong>read</strong> status will be updated for the specified conversation and the <strong>conversationStatus</strong> field will be ignored.</span>
    read: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateConversationRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateConversationRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateConversationRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "conversationId": lambda n : setattr(self, 'conversation_id', n.get_str_value()),
            "conversationStatus": lambda n : setattr(self, 'conversation_status', n.get_str_value()),
            "conversationType": lambda n : setattr(self, 'conversation_type', n.get_str_value()),
            "read": lambda n : setattr(self, 'read', n.get_bool_value()),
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
        writer.write_str_value("conversationType", self.conversation_type)
        writer.write_bool_value("read", self.read)
        writer.write_additional_data_value(self.additional_data)
    

