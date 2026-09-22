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
    from .feedback_detail import FeedbackDetail
    from .pagination import Pagination

@dataclass
class GetFeedbackResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the fields for the <strong>getFeedback</strong> response.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array contains a list of feedback entries that meet the specified criteria.
    feedback_entries: Optional[list[FeedbackDetail]] = None
    # This container provides pagination information for the returned feedback response (as filtered).
    pagination: Optional[Pagination] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetFeedbackResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetFeedbackResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetFeedbackResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .feedback_detail import FeedbackDetail
        from .pagination import Pagination

        from .feedback_detail import FeedbackDetail
        from .pagination import Pagination

        fields: dict[str, Callable[[Any], None]] = {
            "feedbackEntries": lambda n : setattr(self, 'feedback_entries', n.get_collection_of_object_values(FeedbackDetail)),
            "pagination": lambda n : setattr(self, 'pagination', n.get_object_value(Pagination)),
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
        writer.write_collection_of_object_values("feedbackEntries", self.feedback_entries)
        writer.write_object_value("pagination", self.pagination)
        writer.write_additional_data_value(self.additional_data)
    

