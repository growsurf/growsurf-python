# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._utils import path_template
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.campaign.campaign_design import CampaignDesign

__all__ = ["DesignResource", "AsyncDesignResource"]


class DesignResource(SyncAPIResource):
    """Campaign design configuration — the Design tab plus payout-destination confirmation page copy."""

    @cached_property
    def with_raw_response(self) -> DesignResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/growsurf/growsurf-python#accessing-raw-response-data-eg-headers
        """
        return DesignResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DesignResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/growsurf/growsurf-python#with_streaming_response
        """
        return DesignResourceWithStreamingResponse(self)

    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CampaignDesign:
        """
        Retrieves a program's configured design fields: the dashboard Program Editor's **Design**
        tab plus the payout-destination confirmation page copy configured from payout integration
        cards. This includes the GrowSurf window layout, header, share channels and invites,
        signup form, Resources presentation, portal and landing pages, theme styling, and referral
        or affiliate summary and status sections. The available fields depend on the program type.
        `payoutDestinationConfirmation` is omitted when no confirmation fields are stored. Stored
        `null` fields are returned as `null`; omitted and `null` fields use localized defaults.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/campaign/{id}/design", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CampaignDesign,
        )

    def update(
        self,
        id: str,
        *,
        body: Dict[str, object],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CampaignDesign:
        """
        Updates a program's design configuration, including the payout-destination confirmation
        page copy configured from payout integration cards. Only the fields you send are changed;
        anything you leave out is untouched (arrays such as `signup.fields` replace wholesale).
        Unknown fields, fields not available for the program type, and invalid values return a
        `400`. Text fields use the same character limits as the dashboard Program Editor.
        Text the Program Editor requires, such as Window labels, button text, and status
        names, cannot be set to `null`, empty, or only spaces. A value that is already saved
        is accepted unchanged, even when it breaks a newer limit. Landing-page custom code and JavaScript are not editable via the API.
        Changes to participant email content are checked before saving. Rejected content returns
        `400` and is not saved. A concurrent edit can return `409`; reload the program before
        retrying.

        Args:
          body: A partial `CampaignDesign` object — only the fields you send are changed.
              `referredExperience.offerPopupFields` replaces all visible Claim Offer fields.
              Send 1–53 `CampaignDesignOfferPopupField` items in display order. Include exactly
              one required `email` field. Use `text` for `email`, `firstName`, and `lastName`.
              `resources` accepts `CampaignDesignResources`: visibility, title, list/back/copy
              labels, and an icon whose type is `DEFAULT`, `IMAGE`, or `NONE`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/campaign/{id}/design", id=id),
            body=body,
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CampaignDesign,
        )


class AsyncDesignResource(AsyncAPIResource):
    """Campaign design configuration — the Design tab plus payout-destination confirmation page copy."""

    @cached_property
    def with_raw_response(self) -> AsyncDesignResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/growsurf/growsurf-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDesignResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDesignResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/growsurf/growsurf-python#with_streaming_response
        """
        return AsyncDesignResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CampaignDesign:
        """
        Retrieves a program's configured design fields: the dashboard Program Editor's **Design**
        tab plus the payout-destination confirmation page copy configured from payout integration
        cards. This includes the GrowSurf window layout, header, share channels and invites,
        signup form, Resources presentation, portal and landing pages, theme styling, and referral
        or affiliate summary and status sections. The available fields depend on the program type.
        `payoutDestinationConfirmation` is omitted when no confirmation fields are stored. Stored
        `null` fields are returned as `null`; omitted and `null` fields use localized defaults.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/campaign/{id}/design", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CampaignDesign,
        )

    async def update(
        self,
        id: str,
        *,
        body: Dict[str, object],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CampaignDesign:
        """
        Updates a program's design configuration, including the payout-destination confirmation
        page copy configured from payout integration cards. Only the fields you send are changed;
        anything you leave out is untouched (arrays such as `signup.fields` replace wholesale).
        Unknown fields, fields not available for the program type, and invalid values return a
        `400`. Text fields use the same character limits as the dashboard Program Editor.
        Text the Program Editor requires, such as Window labels, button text, and status
        names, cannot be set to `null`, empty, or only spaces. A value that is already saved
        is accepted unchanged, even when it breaks a newer limit. Landing-page custom code and JavaScript are not editable via the API.
        Changes to participant email content are checked before saving. Rejected content returns
        `400` and is not saved. A concurrent edit can return `409`; reload the program before
        retrying.

        Args:
          body: A partial `CampaignDesign` object — only the fields you send are changed.
              `referredExperience.offerPopupFields` replaces all visible Claim Offer fields.
              Send 1–53 `CampaignDesignOfferPopupField` items in display order. Include exactly
              one required `email` field. Use `text` for `email`, `firstName`, and `lastName`.
              `resources` accepts `CampaignDesignResources`: visibility, title, list/back/copy
              labels, and an icon whose type is `DEFAULT`, `IMAGE`, or `NONE`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/campaign/{id}/design", id=id),
            body=body,
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CampaignDesign,
        )


class DesignResourceWithRawResponse:
    def __init__(self, design: DesignResource) -> None:
        self._design = design

        self.retrieve = to_raw_response_wrapper(
            design.retrieve,
        )
        self.update = to_raw_response_wrapper(
            design.update,
        )


class AsyncDesignResourceWithRawResponse:
    def __init__(self, design: AsyncDesignResource) -> None:
        self._design = design

        self.retrieve = async_to_raw_response_wrapper(
            design.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            design.update,
        )


class DesignResourceWithStreamingResponse:
    def __init__(self, design: DesignResource) -> None:
        self._design = design

        self.retrieve = to_streamed_response_wrapper(
            design.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            design.update,
        )


class AsyncDesignResourceWithStreamingResponse:
    def __init__(self, design: AsyncDesignResource) -> None:
        self._design = design

        self.retrieve = async_to_streamed_response_wrapper(
            design.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            design.update,
        )
