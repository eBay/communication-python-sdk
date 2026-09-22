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

@dataclass
class Topic(AdditionalDataHolder, Parsable):
    """
    This type provides subject-based fields derived from feedback.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The main topic (or category) detected in the comment. See the available <strong>topics</strong> in the <strong>filter</strong> query parameter.
    coarse_topic: Optional[str] = None
    # <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Fine topics are not currently  supported.</span></p>A more specific detail or subtopic related to the coarse topic. 
    fine_topic: Optional[str] = None
    # This array lists any text snippets, phrases, or examples from the feedback that supports the detected topic.
    highlighted_texts: Optional[list[str]] = None
    # This field indicates a classification of the feedback, whether the feedback is <code>Positive</code>, <code>Negative</code>, or <code>Neutral</code>.
    sentiment: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Topic:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Topic
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Topic()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "coarseTopic": lambda n : setattr(self, 'coarse_topic', n.get_str_value()),
            "fineTopic": lambda n : setattr(self, 'fine_topic', n.get_str_value()),
            "highlightedTexts": lambda n : setattr(self, 'highlighted_texts', n.get_collection_of_primitive_values(str)),
            "sentiment": lambda n : setattr(self, 'sentiment', n.get_str_value()),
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
        writer.write_str_value("coarseTopic", self.coarse_topic)
        writer.write_str_value("fineTopic", self.fine_topic)
        writer.write_collection_of_primitive_values("highlightedTexts", self.highlighted_texts)
        writer.write_str_value("sentiment", self.sentiment)
        writer.write_additional_data_value(self.additional_data)
    

