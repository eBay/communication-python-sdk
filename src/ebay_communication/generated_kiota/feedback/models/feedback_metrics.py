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
    from .feedback_aggregation_type_enum import FeedbackAggregationTypeEnum

@dataclass
class FeedbackMetrics(AdditionalDataHolder, Parsable):
    """
    This type provides fields for the array of metrics associated with feedback aggregation.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enumerated value specifies the type of feedback aggregation. For example, <code>AVG</code> would indicate the feedback returned represents the average value of the feedback. See <strong>metricValue</strong> for the value of the returned feedback.
    metric_name: Optional[FeedbackAggregationTypeEnum] = None
    # The decimal value of the specified metric. For example, 55.8 would represent a value associated with the <strong>metricName</strong> (see <strong>metricName</strong> for interpretation and units).
    metric_value: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> FeedbackMetrics:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: FeedbackMetrics
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return FeedbackMetrics()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .feedback_aggregation_type_enum import FeedbackAggregationTypeEnum

        from .feedback_aggregation_type_enum import FeedbackAggregationTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "metricName": lambda n : setattr(self, 'metric_name', n.get_enum_value(FeedbackAggregationTypeEnum)),
            "metricValue": lambda n : setattr(self, 'metric_value', n.get_float_value()),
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
        writer.write_enum_value("metricName", self.metric_name)
        writer.write_float_value("metricValue", self.metric_value)
        writer.write_additional_data_value(self.additional_data)
    

