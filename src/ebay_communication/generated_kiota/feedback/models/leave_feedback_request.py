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
    from .feedback_rating_values_enum import FeedbackRatingValuesEnum
    from .image import Image
    from .seller_rating import SellerRating

@dataclass
class LeaveFeedbackRequest(AdditionalDataHolder, Parsable):
    """
    This type provides fields available to leave feedback in the <strong>leaveFeedback</strong> request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Use this field to provide the feedback left by the user, describing their experience with the line item of the transaction. No HTML formatting or personal information (such as phone numbers) is permitted.<br><p><strong>Maximum length:</strong> 500 characters</p>
    comment_text: Optional[str] = None
    # Set this enumerated value to indicate the overall rating of the transaction: <code>POSITIVE</code>, <code>NEUTRAL</code>, or <code>NEGATIVE</code>.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Sellers can only provide positive feedback.</span></p>
    comment_type: Optional[FeedbackRatingValuesEnum] = None
    # Use this array to optionally list up to 5 images attached to the feedback.
    images: Optional[list[Image]] = None
    # Use this field to provide the listing ID related to the transaction.
    listing_id: Optional[str] = None
    # Use this field to provide the unique identifier of the line item for this feedback.
    order_line_item_id: Optional[str] = None
    # Use this array to list ratings for specific aspects of the seller's performance.
    seller_ratings: Optional[list[SellerRating]] = None
    # Use this field to provide the unique identifier of the transaction for this feedback.
    transaction_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LeaveFeedbackRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LeaveFeedbackRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LeaveFeedbackRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .feedback_rating_values_enum import FeedbackRatingValuesEnum
        from .image import Image
        from .seller_rating import SellerRating

        from .feedback_rating_values_enum import FeedbackRatingValuesEnum
        from .image import Image
        from .seller_rating import SellerRating

        fields: dict[str, Callable[[Any], None]] = {
            "commentText": lambda n : setattr(self, 'comment_text', n.get_str_value()),
            "commentType": lambda n : setattr(self, 'comment_type', n.get_enum_value(FeedbackRatingValuesEnum)),
            "images": lambda n : setattr(self, 'images', n.get_collection_of_object_values(Image)),
            "listingId": lambda n : setattr(self, 'listing_id', n.get_str_value()),
            "orderLineItemId": lambda n : setattr(self, 'order_line_item_id', n.get_str_value()),
            "sellerRatings": lambda n : setattr(self, 'seller_ratings', n.get_collection_of_object_values(SellerRating)),
            "transactionId": lambda n : setattr(self, 'transaction_id', n.get_str_value()),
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
        writer.write_str_value("commentText", self.comment_text)
        writer.write_enum_value("commentType", self.comment_type)
        writer.write_collection_of_object_values("images", self.images)
        writer.write_str_value("listingId", self.listing_id)
        writer.write_str_value("orderLineItemId", self.order_line_item_id)
        writer.write_collection_of_object_values("sellerRatings", self.seller_ratings)
        writer.write_str_value("transactionId", self.transaction_id)
        writer.write_additional_data_value(self.additional_data)
    

