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
"""Typed Feedback REST wrapper.

One method per operationId, delegating to the generated Kiota
`FeedbackApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.communication_configuration import CommunicationConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.feedback.awaiting_feedback.awaiting_feedback_request_builder import (
    Awaiting_feedbackRequestBuilder,
)
from ...generated_kiota.feedback.feedback.feedback_request_builder import (
    FeedbackRequestBuilder,
)
from ...generated_kiota.feedback.feedback_api_client import FeedbackApiClient
from ...generated_kiota.feedback.feedback_rating_summary.feedback_rating_summary_request_builder import (
    Feedback_rating_summaryRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.feedback.models.awaiting_feedback_response import (
        AwaitingFeedbackResponse,
    )
    from ...generated_kiota.feedback.models.get_feedback_rating_summary_response import (
        GetFeedbackRatingSummaryResponse,
    )
    from ...generated_kiota.feedback.models.get_feedback_response import (
        GetFeedbackResponse,
    )
    from ...generated_kiota.feedback.models.leave_feedback_request import (
        LeaveFeedbackRequest,
    )
    from ...generated_kiota.feedback.models.leave_feedback_response import (
        LeaveFeedbackResponse,
    )
    from ...generated_kiota.feedback.models.respond_to_feedback_request import (
        RespondToFeedbackRequest,
    )

class FeedbackClient(KiotaRestClient):
    def __init__(self, kiota: FeedbackApiClient, config: CommunicationConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_items_awaiting_feedback(
        self,
        *,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        sort: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["AwaitingFeedbackResponse"]:
        query_parameters = Awaiting_feedbackRequestBuilder.Awaiting_feedbackRequestBuilderGetQueryParameters(filter=filter, limit=limit, offset=offset, sort=sort)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.awaiting_feedback.get(request_configuration=config),
        )

    async def get_feedback(
        self,
        *,
        feedback_id: Optional[str] = None,
        feedback_type: Optional[str] = None,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        listing_id: Optional[str] = None,
        offset: Optional[str] = None,
        order_line_item_id: Optional[str] = None,
        sort: Optional[str] = None,
        transaction_id: Optional[str] = None,
        user_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetFeedbackResponse"]:
        query_parameters = FeedbackRequestBuilder.FeedbackRequestBuilderGetQueryParameters(feedback_id=feedback_id, feedback_type=feedback_type, filter=filter, limit=limit, listing_id=listing_id, offset=offset, order_line_item_id=order_line_item_id, sort=sort, transaction_id=transaction_id, user_id=user_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.feedback.get(request_configuration=config),
        )

    async def leave_feedback(
        self,
        body: "LeaveFeedbackRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["LeaveFeedbackResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.feedback.post(body, request_configuration=config),
        )

    async def get_feedback_rating_summary(
        self,
        *,
        filter: Optional[str] = None,
        user_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetFeedbackRatingSummaryResponse"]:
        query_parameters = Feedback_rating_summaryRequestBuilder.Feedback_rating_summaryRequestBuilderGetQueryParameters(filter=filter, user_id=user_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.feedback_rating_summary.get(request_configuration=config),
        )

    async def respond_to_feedback(
        self,
        body: "RespondToFeedbackRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.respond_to_feedback.post(body, request_configuration=config),
        )
        return None

