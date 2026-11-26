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
class CommentCommentPeriod(AdditionalDataHolder, Parsable):
    """
    This type provides fields that descrbes timing associated with the comment.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Unit of time for the <strong>value</strong>. Supported values: <code>DAY</code> or <code>YEAR</code>.
    unit: Optional[str] = None
    # Value of the time period expressed in the period contained in the <strong>unit</strong>. Supported values are <code>30</code>, <code>90</code>, <code>180</code>, or <code>365</code> when the <strong>unit</strong> is <code>DAY</code>, or <code>5</code> when the <strong>unit</strong> is <code>YEAR</code> (for older feedback). <p>See the <strong>commentPeriod</strong> container for more information.</p>
    value: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CommentCommentPeriod:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CommentCommentPeriod
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CommentCommentPeriod()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "unit": lambda n : setattr(self, 'unit', n.get_str_value()),
            "value": lambda n : setattr(self, 'value', n.get_int_value()),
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
        writer.write_str_value("unit", self.unit)
        writer.write_int_value("value", self.value)
        writer.write_additional_data_value(self.additional_data)
    

