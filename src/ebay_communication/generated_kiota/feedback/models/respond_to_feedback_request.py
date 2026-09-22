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
    from .response_type_enum import ResponseTypeEnum

@dataclass
class RespondToFeedbackRequest(AdditionalDataHolder, Parsable):
    """
    The type that defines the fields for the <strong>respondToFeedback</strong> request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Use this field to provide the unique identifier for the feedback being responded to. It is used to specify the feedback entry associated with the feedback response. This value can be returned using the <strong>getFeedback</strong> method (strong>feedbackId</strong> field).
    feedback_id: Optional[str] = None
    # Use this field to provide the identifier of the user who provided the original feedback. This value can be returned using the <strong>getFeedback</strong> method (<strong>userId</strong> field).<br><br><span class="tablenote"><strong>Note:</strong> Both usernames and public user IDs will be accepted in this field. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>.</span>
    recipient_user_id: Optional[str] = None
    # Use this field to provide the text content of the response. This field is used to provide additional context or address the feedback given by the order partner. No HTML formatting or personal information (such as phone numbers) is permitted.<br><br><strong>Maximum length:</strong> 500 characters.
    response_text: Optional[str] = None
    # Set this enumerated value to describe the type of response being submitted (for example, a <code>REPLY</code> or a <code>FOLLOW_UP</code>).
    response_type: Optional[ResponseTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RespondToFeedbackRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RespondToFeedbackRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RespondToFeedbackRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .response_type_enum import ResponseTypeEnum

        from .response_type_enum import ResponseTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "feedbackId": lambda n : setattr(self, 'feedback_id', n.get_str_value()),
            "recipientUserId": lambda n : setattr(self, 'recipient_user_id', n.get_str_value()),
            "responseText": lambda n : setattr(self, 'response_text', n.get_str_value()),
            "responseType": lambda n : setattr(self, 'response_type', n.get_enum_value(ResponseTypeEnum)),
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
        writer.write_str_value("feedbackId", self.feedback_id)
        writer.write_str_value("recipientUserId", self.recipient_user_id)
        writer.write_str_value("responseText", self.response_text)
        writer.write_enum_value("responseType", self.response_type)
        writer.write_additional_data_value(self.additional_data)
    

