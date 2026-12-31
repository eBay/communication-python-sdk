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
    from .comment import Comment
    from .feedback_entered_period import FeedbackEnteredPeriod
    from .feedback_rating import FeedbackRating
    from .feedback_rating_values_enum import FeedbackRatingValuesEnum
    from .feedback_state_enum import FeedbackStateEnum
    from .image import Image
    from .order_line_item_summary import OrderLineItemSummary
    from .provider_user_detail import ProviderUserDetail
    from .topic import Topic

@dataclass
class FeedbackDetail(AdditionalDataHolder, Parsable):
    """
    This type provides attributes for returned feedback entries.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # If the returned value is <code>true</code>, feedback was generated and added automatically by eBay. If a seller has a feedback score of 10 or less, eBay automatically leaves feedback. The buyer can choose to override the eBay feedback and leave feedback of their own. <br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Detailed Seller Ratings (DSRs) are not provided by eBay, only a predefined comment and a positive rating.</span></p>
    automated_feedback: Optional[bool] = None
    # This enumerated value indicates the type of feedback: <code>POSITIVE</code>, <code>NEUTRAL</code>, <code>NEGATIVE</code>. <br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Sellers can only leave positive feedback for buyers.</span></p>
    comment_type: Optional[FeedbackRatingValuesEnum] = None
    # This boolean indicates whether the feedback is eligible for revision. If returned as <code>true</code>, it means the feedback can be modified. Feedback that is older than 30 days or has already been revised once cannot be erased or further revised.
    eligible_for_revision: Optional[bool] = None
    # This container provides the feedback comment left by a user when submitting feedback for a seller or buyer.
    feedback_comment: Optional[Comment] = None
    # The timestamp when the feedback was submitted.
    feedback_entered_date: Optional[str] = None
    # This container represents the duration since feedback was entered, expressed as a numeric value and a unit of time in days.
    feedback_entered_period: Optional[FeedbackEnteredPeriod] = None
    # The unique identifier of the feedback entry.
    feedback_id: Optional[str] = None
    # This array contains a list of ratings attached to feedback.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>This array only applies to buyers' feedback for sellers (sellers can only give positive feedback to buyers).</span></p>
    feedback_ratings: Optional[list[FeedbackRating]] = None
    # The feedback receiver's feedback score after receiving this specific feedback.
    feedback_score: Optional[int] = None
    # This enumerated value indicates the current state of the feedback entry (for example, <code>ENTERED</code>).
    feedback_state: Optional[FeedbackStateEnum] = None
    # This container provides the details of any follow-up comment left. <br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>A buyer leaves follow-up comments and a seller leaves reply comments.</span></p>
    followup_comment: Optional[Comment] = None
    # If returned as <code>true</code>, this boolean indicates that the feedback entry has one or more images attached. If <code>false</code>, there are no images attached.
    has_images: Optional[bool] = None
    # This array contains the list of attached images.
    images: Optional[list[Image]] = None
    # This container provides a summary of the line item associated with the feedback entry. <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Certain fields within this container are returned only when the request uses the <strong>Authorization code grant flow</strong> (user access token) and the <strong>user_id</strong> matches the authenticated user. These fields are not returned when accessing a different <strong>user_id</strong> or when using the <strong>Client credentials grant flow</strong> (application access token). See <a href="#h3-oauth-scope">OAuth scope</a> for details on the flows and required permissions.</span></p>
    order_line_item_summary: Optional[OrderLineItemSummary] = None
    # This container details the attributes of the user who provided the feedback.
    provider_user_detail: Optional[ProviderUserDetail] = None
    # If returned as <code>true</code>, this boolean indicates the feedback reply was given by the seller before the follow-up comment was given by the buyer.
    replied_before_followup: Optional[bool] = None
    # This container provides the details of any reply to the feedback.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>A buyer leaves follow-up comments and a seller leaves reply comments.</span></p>
    reply_comment: Optional[Comment] = None
    # This array provides descriptions of AI-generated insights related to a feedback entry for the specified <strong>filter</strong> topic. The feedback provided is considered relevant to the requested <strong>topic</strong>. For example, when using the request parameter filter of <code>topics:product-satisfaction</code>, the returned array might be: <p><pre>{<br>  "coarseTopic" : "product-satisfaction",<br>  "highlightedTexts" : [<br>    "This machine is amazing",<br>    "Very happy with this purchase"<br>    ],<br>  "sentiment" : "Positive"<br>}</pre></p><p>If no topics exist for that feedback, an empty array is returned.</p>
    topics: Optional[list[Topic]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> FeedbackDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: FeedbackDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return FeedbackDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .comment import Comment
        from .feedback_entered_period import FeedbackEnteredPeriod
        from .feedback_rating import FeedbackRating
        from .feedback_rating_values_enum import FeedbackRatingValuesEnum
        from .feedback_state_enum import FeedbackStateEnum
        from .image import Image
        from .order_line_item_summary import OrderLineItemSummary
        from .provider_user_detail import ProviderUserDetail
        from .topic import Topic

        from .comment import Comment
        from .feedback_entered_period import FeedbackEnteredPeriod
        from .feedback_rating import FeedbackRating
        from .feedback_rating_values_enum import FeedbackRatingValuesEnum
        from .feedback_state_enum import FeedbackStateEnum
        from .image import Image
        from .order_line_item_summary import OrderLineItemSummary
        from .provider_user_detail import ProviderUserDetail
        from .topic import Topic

        fields: dict[str, Callable[[Any], None]] = {
            "automatedFeedback": lambda n : setattr(self, 'automated_feedback', n.get_bool_value()),
            "commentType": lambda n : setattr(self, 'comment_type', n.get_enum_value(FeedbackRatingValuesEnum)),
            "eligibleForRevision": lambda n : setattr(self, 'eligible_for_revision', n.get_bool_value()),
            "feedbackComment": lambda n : setattr(self, 'feedback_comment', n.get_object_value(Comment)),
            "feedbackEnteredDate": lambda n : setattr(self, 'feedback_entered_date', n.get_str_value()),
            "feedbackEnteredPeriod": lambda n : setattr(self, 'feedback_entered_period', n.get_object_value(FeedbackEnteredPeriod)),
            "feedbackId": lambda n : setattr(self, 'feedback_id', n.get_str_value()),
            "feedbackRatings": lambda n : setattr(self, 'feedback_ratings', n.get_collection_of_object_values(FeedbackRating)),
            "feedbackScore": lambda n : setattr(self, 'feedback_score', n.get_int_value()),
            "feedbackState": lambda n : setattr(self, 'feedback_state', n.get_enum_value(FeedbackStateEnum)),
            "followupComment": lambda n : setattr(self, 'followup_comment', n.get_object_value(Comment)),
            "hasImages": lambda n : setattr(self, 'has_images', n.get_bool_value()),
            "images": lambda n : setattr(self, 'images', n.get_collection_of_object_values(Image)),
            "orderLineItemSummary": lambda n : setattr(self, 'order_line_item_summary', n.get_object_value(OrderLineItemSummary)),
            "providerUserDetail": lambda n : setattr(self, 'provider_user_detail', n.get_object_value(ProviderUserDetail)),
            "repliedBeforeFollowup": lambda n : setattr(self, 'replied_before_followup', n.get_bool_value()),
            "replyComment": lambda n : setattr(self, 'reply_comment', n.get_object_value(Comment)),
            "topics": lambda n : setattr(self, 'topics', n.get_collection_of_object_values(Topic)),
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
        writer.write_bool_value("automatedFeedback", self.automated_feedback)
        writer.write_enum_value("commentType", self.comment_type)
        writer.write_bool_value("eligibleForRevision", self.eligible_for_revision)
        writer.write_object_value("feedbackComment", self.feedback_comment)
        writer.write_str_value("feedbackEnteredDate", self.feedback_entered_date)
        writer.write_object_value("feedbackEnteredPeriod", self.feedback_entered_period)
        writer.write_str_value("feedbackId", self.feedback_id)
        writer.write_collection_of_object_values("feedbackRatings", self.feedback_ratings)
        writer.write_int_value("feedbackScore", self.feedback_score)
        writer.write_enum_value("feedbackState", self.feedback_state)
        writer.write_object_value("followupComment", self.followup_comment)
        writer.write_bool_value("hasImages", self.has_images)
        writer.write_collection_of_object_values("images", self.images)
        writer.write_object_value("orderLineItemSummary", self.order_line_item_summary)
        writer.write_object_value("providerUserDetail", self.provider_user_detail)
        writer.write_bool_value("repliedBeforeFollowup", self.replied_before_followup)
        writer.write_object_value("replyComment", self.reply_comment)
        writer.write_collection_of_object_values("topics", self.topics)
        writer.write_additional_data_value(self.additional_data)
    

