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
    from .feedback_rating_template_type import FeedbackRatingTemplateType
    from .listing_price import ListingPrice

@dataclass
class AwaitingFeedback(AdditionalDataHolder, Parsable):
    """
    This type contains the details for each line item awaiting feedback.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This is the unique identifier for the listing associated with the line item. It is used to reference the specific listing that is awaiting feedback.
    listing_id: Optional[str] = None
    # This container shows the sale price of the listing.
    listing_price: Optional[ListingPrice] = None
    # The title of the listing.
    listing_title: Optional[str] = None
    # The unique identifier for the eBay order line item associated with the listing. It is used to pinpoint the exact line item awaiting feedback.
    order_line_item_id: Optional[str] = None
    # This array contains a list of available values for use in a particular rating as well as whether the value is enabled. This is dependent on what seller ratings the buyer's order partner qualifies for.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Rating templates should only be returned to the user in their role as a buyer; only sellers have Detailed Seller Ratings (DSRs). </span></p><p>Use the metadata returned here when leaving DSR ratings through the <strong>leaveFeedback</strong> method. The key field in this container is the <strong>ratingKey</strong> field. See <strong>FeedbackRatingTypeEnum</strong> for its values. The other metadata returned in this container apply to each <strong>ratingKey</strong> value that is returned.</p>
    rating_templates: Optional[list[FeedbackRatingTemplateType]] = None
    # The unique identifier of the sales transaction.
    transaction_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AwaitingFeedback:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AwaitingFeedback
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AwaitingFeedback()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .feedback_rating_template_type import FeedbackRatingTemplateType
        from .listing_price import ListingPrice

        from .feedback_rating_template_type import FeedbackRatingTemplateType
        from .listing_price import ListingPrice

        fields: dict[str, Callable[[Any], None]] = {
            "listingId": lambda n : setattr(self, 'listing_id', n.get_str_value()),
            "listingPrice": lambda n : setattr(self, 'listing_price', n.get_object_value(ListingPrice)),
            "listingTitle": lambda n : setattr(self, 'listing_title', n.get_str_value()),
            "orderLineItemId": lambda n : setattr(self, 'order_line_item_id', n.get_str_value()),
            "ratingTemplates": lambda n : setattr(self, 'rating_templates', n.get_collection_of_object_values(FeedbackRatingTemplateType)),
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
        writer.write_str_value("listingId", self.listing_id)
        writer.write_object_value("listingPrice", self.listing_price)
        writer.write_str_value("listingTitle", self.listing_title)
        writer.write_str_value("orderLineItemId", self.order_line_item_id)
        writer.write_collection_of_object_values("ratingTemplates", self.rating_templates)
        writer.write_str_value("transactionId", self.transaction_id)
        writer.write_additional_data_value(self.additional_data)
    

