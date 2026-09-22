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
    from .comment_comment_period import CommentCommentPeriod
    from .feedback_comment_state_enum import FeedbackCommentStateEnum

@dataclass
class Comment(AdditionalDataHolder, Parsable):
    """
    This type provides the details of the feedback comment left by the user.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container indicates the timing of a feedback comment based on when it was left. It is only returned if a comment was provided. Possible values are 30 days, 90 days, 180 days, 365 days, or 5 years: <br><ul><li>Less than 30 days: 30 DAY</li> <li>Over 30 but less than 90 days: 90 DAY</li> <li>Over 90 but less than 180 days: 180 DAY</li> <li>Over 180 but less than 365 days: 365 DAY</li> <li>More than 365 days: 5 YEAR</li></ul>
    comment_period: Optional[CommentCommentPeriod] = None
    # The text of the feedback comment, follow-up, or reply. HTML formatting and personal information (for example, phone numbers) are not allowed. This field is returned if a comment was provided for the feedback entry. If the comment was removed due to eBay policy, this field will contain '<code>--</code>' and the <strong>commentTextRemovedPerPolicy</strong> field will return <code>true</code>.
    comment_text: Optional[str] = None
    # If <code>true</code>, this boolean indicates the feedback follow-up or reply comment text was removed per eBay policy.  This field is only returned when a <strong>followupComment</strong> container is returned.
    comment_text_removed_per_policy: Optional[bool] = None
    # This enumerated value indicates the state of the feedback (for example, <code>ENTERED</code>). This can be the state of the feedback comment, the follow-up comment, or the reply comment.
    state: Optional[FeedbackCommentStateEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Comment:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Comment
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Comment()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .comment_comment_period import CommentCommentPeriod
        from .feedback_comment_state_enum import FeedbackCommentStateEnum

        from .comment_comment_period import CommentCommentPeriod
        from .feedback_comment_state_enum import FeedbackCommentStateEnum

        fields: dict[str, Callable[[Any], None]] = {
            "commentPeriod": lambda n : setattr(self, 'comment_period', n.get_object_value(CommentCommentPeriod)),
            "commentText": lambda n : setattr(self, 'comment_text', n.get_str_value()),
            "commentTextRemovedPerPolicy": lambda n : setattr(self, 'comment_text_removed_per_policy', n.get_bool_value()),
            "state": lambda n : setattr(self, 'state', n.get_enum_value(FeedbackCommentStateEnum)),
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
        writer.write_object_value("commentPeriod", self.comment_period)
        writer.write_str_value("commentText", self.comment_text)
        writer.write_bool_value("commentTextRemovedPerPolicy", self.comment_text_removed_per_policy)
        writer.write_enum_value("state", self.state)
        writer.write_additional_data_value(self.additional_data)
    

