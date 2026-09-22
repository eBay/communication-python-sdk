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
    from .feedback_rating_acceptable_value import FeedbackRatingAcceptableValue
    from .feedback_rating_type_enum import FeedbackRatingTypeEnum
    from .feedback_rating_value_type_enum import FeedbackRatingValueTypeEnum

@dataclass
class FeedbackRatingTemplateType(AdditionalDataHolder, Parsable):
    """
    This type defines fields for user feedback collection, including acceptable values, a default preselection value, and an early feedback message. It also provides fields to enable the template as well as limits and options for freetext characters, multi-value rating, and other similar features.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array contains a list of available values for use in a particular rating and whether the value is enabled. This is provided if <strong>ratingValueType</strong> is <code>RANGE</code> or <code>PREDEFINED</code>.<p>The following is an example of a predefined list:<pre>[<br>  {<br>    "value": "POSITIVE",<br>    "valueLabel": "Positive",<br>    "enabled": true<br>  },<br>  {<br>    "value": "NEUTRAL",<br>    "valueLabel": "Neutral",<br>    "enabled": true<br>  },<br>  {<br>    "value": "NEGATIVE",<br>    "valueLabel": "Negative",<br>    "enabled": true<br>  }</br>]</pre>For other examples, see the <a href="/develop/guides-v2/communications/sell-communications-guide#using-rating-templates"  target="_blank">Using rating templates</a>.
    acceptable_values: Optional[list[FeedbackRatingAcceptableValue]] = None
    # The default value preselected for the rating, if set.
    default_value: Optional[str] = None
    # For eligible sellers, a message may be shown requiring a wait period before you can leave neutral or negative feedback.
    early_feedback_message: Optional[str] = None
    # If returned as <code>true</code>, this boolean indicates that the corresponding feedback rating template is enabled for the user to provide feedback for this line item. This value will generally be <code>true</code> when the user role is a buyer, but <code>false</code> when the user role is a seller because buyers do not have Detailed Seller Ratings (DSRs).
    enabled: Optional[bool] = None
    # The maximum number of characters allowed to be used for a rating that uses freetext. It is only applicable for a rating whose <strong>ratingValueType</strong> is <code>FREETEXT</code>. <p><strong>Maximum: </strong>500</p>
    maximum_characters_allowed: Optional[int] = None
    # If returned as <code>true</code>, multiple values can be specified for the rating.
    multi_value_rating: Optional[bool] = None
    # This enumerated value indicates the type of rating that is tracked for the seller. All of the metadata returned under each node for the <strong>ratingTemplates</strong> array will apply to this rating type. For example, the value <code>OVERALL_EXPERIENCE</code> indicates the rating is for the overall transaction experience.
    rating_key: Optional[FeedbackRatingTypeEnum] = None
    # This field provides more details about and/or provides guidance on the corresponding rating type. For example, the rating label of <strong>Rate this transaction</strong> describes the feedback for the user to enter for an <code>OVERALL_EXPERIENCE</code> <strong>ratingKey</strong>.
    rating_label: Optional[str] = None
    # This enumerated value indicates the type of data used to provide the specific feedback rating.<br><p>If <code>PREDEFINED</code> or <code>RANGE</code> is returned, more information on the supported values will be returned under the <strong>acceptableValues</strong> array. If <code>FREETEXT</code> is returned, the maximum number of characters supported can be seen in the <strong>maximumCharactersAllowed</strong> field.</p>
    rating_value_type: Optional[FeedbackRatingValueTypeEnum] = None
    # If returned as <code>true</code>, this rating type is required when leaving feedback.
    required: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> FeedbackRatingTemplateType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: FeedbackRatingTemplateType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return FeedbackRatingTemplateType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .feedback_rating_acceptable_value import FeedbackRatingAcceptableValue
        from .feedback_rating_type_enum import FeedbackRatingTypeEnum
        from .feedback_rating_value_type_enum import FeedbackRatingValueTypeEnum

        from .feedback_rating_acceptable_value import FeedbackRatingAcceptableValue
        from .feedback_rating_type_enum import FeedbackRatingTypeEnum
        from .feedback_rating_value_type_enum import FeedbackRatingValueTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "acceptableValues": lambda n : setattr(self, 'acceptable_values', n.get_collection_of_object_values(FeedbackRatingAcceptableValue)),
            "defaultValue": lambda n : setattr(self, 'default_value', n.get_str_value()),
            "earlyFeedbackMessage": lambda n : setattr(self, 'early_feedback_message', n.get_str_value()),
            "enabled": lambda n : setattr(self, 'enabled', n.get_bool_value()),
            "maximumCharactersAllowed": lambda n : setattr(self, 'maximum_characters_allowed', n.get_int_value()),
            "multiValueRating": lambda n : setattr(self, 'multi_value_rating', n.get_bool_value()),
            "ratingKey": lambda n : setattr(self, 'rating_key', n.get_enum_value(FeedbackRatingTypeEnum)),
            "ratingLabel": lambda n : setattr(self, 'rating_label', n.get_str_value()),
            "ratingValueType": lambda n : setattr(self, 'rating_value_type', n.get_enum_value(FeedbackRatingValueTypeEnum)),
            "required": lambda n : setattr(self, 'required', n.get_bool_value()),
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
        writer.write_collection_of_object_values("acceptableValues", self.acceptable_values)
        writer.write_str_value("defaultValue", self.default_value)
        writer.write_str_value("earlyFeedbackMessage", self.early_feedback_message)
        writer.write_bool_value("enabled", self.enabled)
        writer.write_int_value("maximumCharactersAllowed", self.maximum_characters_allowed)
        writer.write_bool_value("multiValueRating", self.multi_value_rating)
        writer.write_enum_value("ratingKey", self.rating_key)
        writer.write_str_value("ratingLabel", self.rating_label)
        writer.write_enum_value("ratingValueType", self.rating_value_type)
        writer.write_bool_value("required", self.required)
        writer.write_additional_data_value(self.additional_data)
    

