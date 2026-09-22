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
    from .feedback_star_type_enum import FeedbackStarTypeEnum
    from .provider_user_detail_user_attributes import ProviderUserDetailUserAttributes
    from .user_role_enum import UserRoleEnum

@dataclass
class ProviderUserDetail(AdditionalDataHolder, Parsable):
    """
    This type provides the details of the user who provided the feedback of a <strong>getFeedback</strong> response.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This integer indicates the feedback score of the feedback provider at the time the specific feedback was left.
    feedback_score: Optional[int] = None
    # This enumerated value provides the visual star representation of the feedback score (for example, <code>YELLOW_STAR</code>).
    feedback_star: Optional[FeedbackStarTypeEnum] = None
    # This enumerated value indicates the user's role in the transaction (<code>BUYER</code> or <code>SELLER</code>).
    role: Optional[UserRoleEnum] = None
    # This array lists additional attributes that relate to the user (such as verification status).
    user_attributes: Optional[list[ProviderUserDetailUserAttributes]] = None
    # This field indicates the unique identifier of the user who gave the feedback.<br><br><span class="tablenote"><strong>Note:</strong> Select developers will not receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>.</span>
    user_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ProviderUserDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ProviderUserDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ProviderUserDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .feedback_star_type_enum import FeedbackStarTypeEnum
        from .provider_user_detail_user_attributes import ProviderUserDetailUserAttributes
        from .user_role_enum import UserRoleEnum

        from .feedback_star_type_enum import FeedbackStarTypeEnum
        from .provider_user_detail_user_attributes import ProviderUserDetailUserAttributes
        from .user_role_enum import UserRoleEnum

        fields: dict[str, Callable[[Any], None]] = {
            "feedbackScore": lambda n : setattr(self, 'feedback_score', n.get_int_value()),
            "feedbackStar": lambda n : setattr(self, 'feedback_star', n.get_enum_value(FeedbackStarTypeEnum)),
            "role": lambda n : setattr(self, 'role', n.get_enum_value(UserRoleEnum)),
            "userAttributes": lambda n : setattr(self, 'user_attributes', n.get_collection_of_object_values(ProviderUserDetailUserAttributes)),
            "userId": lambda n : setattr(self, 'user_id', n.get_str_value()),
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
        writer.write_int_value("feedbackScore", self.feedback_score)
        writer.write_enum_value("feedbackStar", self.feedback_star)
        writer.write_enum_value("role", self.role)
        writer.write_collection_of_object_values("userAttributes", self.user_attributes)
        writer.write_str_value("userId", self.user_id)
        writer.write_additional_data_value(self.additional_data)
    

