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

from enum import Enum

class FeedbackRatingTypeEnum(str, Enum):
    OVERALL_EXPERIENCE = "OVERALL_EXPERIENCE",
    OVERALL_EXPERIENCE_COMMENT = "OVERALL_EXPERIENCE_COMMENT",
    ON_TIME_DELIVERY = "ON_TIME_DELIVERY",
    DSR_ITEM_AS_DESCRIBED = "DSR_ITEM_AS_DESCRIBED",
    DSR_COMMUNICATION = "DSR_COMMUNICATION",
    DSR_SHIPPING_CHARGES = "DSR_SHIPPING_CHARGES",
    DSR_SHIPPING_TIME = "DSR_SHIPPING_TIME",
    ITEM_RATING = "ITEM_RATING",

