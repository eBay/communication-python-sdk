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
    from .listing_price import ListingPrice
    from .order_line_item_attribute import OrderLineItemAttribute
    from .transaction_period import TransactionPeriod

@dataclass
class OrderLineItemSummary(AdditionalDataHolder, Parsable):
    """
    This type provides fields for a summary of the line item related to feedback.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field provides the unique identifier for the listing associated with the feedback entry. It is conditionally returned based on the authorization flow and user context. See <strong>orderLineItemSummary</strong> for details on when this field is included.
    listing_id: Optional[str] = None
    # This container provides the sale price of the listing. It is conditionally returned based on the authorization flow and user context. See <strong>orderLineItemSummary</strong> for details on when this field is included.
    listing_price: Optional[ListingPrice] = None
    # This field contains the title of the listing. It is conditionally returned based on the authorization flow and user context. See <strong>orderLineItemSummary</strong> for details on when this field is included.
    listing_title: Optional[str] = None
    # This array describes order line attributes including names and values of a transaction.
    order_line_item_attributes: Optional[list[OrderLineItemAttribute]] = None
    # The unique identifier of the line item for this feedback. It is conditionally returned based on the authorization flow and user context. See <strong>orderLineItemSummary</strong> for details on when this field is included.
    order_line_item_id: Optional[str] = None
    # This container indicates if the time since the item was bought on eBay is less than, more than, or equal to 90 days.
    transaction_period: Optional[TransactionPeriod] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrderLineItemSummary:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrderLineItemSummary
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrderLineItemSummary()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .listing_price import ListingPrice
        from .order_line_item_attribute import OrderLineItemAttribute
        from .transaction_period import TransactionPeriod

        from .listing_price import ListingPrice
        from .order_line_item_attribute import OrderLineItemAttribute
        from .transaction_period import TransactionPeriod

        fields: dict[str, Callable[[Any], None]] = {
            "listingId": lambda n : setattr(self, 'listing_id', n.get_str_value()),
            "listingPrice": lambda n : setattr(self, 'listing_price', n.get_object_value(ListingPrice)),
            "listingTitle": lambda n : setattr(self, 'listing_title', n.get_str_value()),
            "orderLineItemAttributes": lambda n : setattr(self, 'order_line_item_attributes', n.get_collection_of_object_values(OrderLineItemAttribute)),
            "orderLineItemId": lambda n : setattr(self, 'order_line_item_id', n.get_str_value()),
            "transactionPeriod": lambda n : setattr(self, 'transaction_period', n.get_object_value(TransactionPeriod)),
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
        writer.write_collection_of_object_values("orderLineItemAttributes", self.order_line_item_attributes)
        writer.write_str_value("orderLineItemId", self.order_line_item_id)
        writer.write_object_value("transactionPeriod", self.transaction_period)
        writer.write_additional_data_value(self.additional_data)
    

