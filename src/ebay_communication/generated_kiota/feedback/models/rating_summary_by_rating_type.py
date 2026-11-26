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
    from .feedback_metrics import FeedbackMetrics
    from .feedback_rating_value_distribution import FeedbackRatingValueDistribution
    from .period import Period
    from .user_role_enum import UserRoleEnum

@dataclass
class RatingSummaryByRatingType(AdditionalDataHolder, Parsable):
    """
    This type provides fields for an array that includes metrics and distributions for each rating type.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An array of metrics associated with feedback aggregation. This array is only returned when the <strong>excludeRepeatFeedback</strong> filter is set to <code>true</code>.
    feedback_metrics: Optional[list[FeedbackMetrics]] = None
    # An array listing the distribution values of the feedback ratings.
    feedback_rating_value_distribution: Optional[list[FeedbackRatingValueDistribution]] = None
    # The time period on which the feedback summary is calculated.
    period: Optional[Period] = None
    # This enumerated value indicates the user's role in the feedback  (<code>BUYER</code> or <code>SELLER</code>).
    user_role_type: Optional[UserRoleEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RatingSummaryByRatingType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RatingSummaryByRatingType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RatingSummaryByRatingType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .feedback_metrics import FeedbackMetrics
        from .feedback_rating_value_distribution import FeedbackRatingValueDistribution
        from .period import Period
        from .user_role_enum import UserRoleEnum

        from .feedback_metrics import FeedbackMetrics
        from .feedback_rating_value_distribution import FeedbackRatingValueDistribution
        from .period import Period
        from .user_role_enum import UserRoleEnum

        fields: dict[str, Callable[[Any], None]] = {
            "feedbackMetrics": lambda n : setattr(self, 'feedback_metrics', n.get_collection_of_object_values(FeedbackMetrics)),
            "feedbackRatingValueDistribution": lambda n : setattr(self, 'feedback_rating_value_distribution', n.get_collection_of_object_values(FeedbackRatingValueDistribution)),
            "period": lambda n : setattr(self, 'period', n.get_object_value(Period)),
            "userRoleType": lambda n : setattr(self, 'user_role_type', n.get_enum_value(UserRoleEnum)),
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
        writer.write_collection_of_object_values("feedbackMetrics", self.feedback_metrics)
        writer.write_collection_of_object_values("feedbackRatingValueDistribution", self.feedback_rating_value_distribution)
        writer.write_object_value("period", self.period)
        writer.write_enum_value("userRoleType", self.user_role_type)
        writer.write_additional_data_value(self.additional_data)
    

