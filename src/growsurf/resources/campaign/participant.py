# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, Dict, Iterable, Optional, cast
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.campaign import (
    ReferralStatus,
    participant_add_params,
    participant_email_params,
    participant_update_params,
    participant_analytics_params,
    participant_bulk_move_params,
    participant_bulk_delete_params,
    participant_list_payouts_params,
    participant_list_rewards_params,
    participant_send_invites_params,
    participant_list_referrals_params,
    participant_list_commissions_params,
    participant_trigger_referral_params,
    participant_list_activity_logs_params,
    participant_record_transaction_params,
    participant_refund_transaction_params,
    participant_request_payout_destination_confirmation_params,
)
from ...types.referral_list import ReferralList
from ...types.campaign.language import Language
from ...types.campaign.participant import Participant
from ...types.participant_payout_list import ParticipantPayoutList
from ...types.campaign.referral_status import ReferralStatus
from ...types.participant_commission_list import ParticipantCommissionList
from ...types.campaign.email_participant_response import EmailParticipantResponse
from ...types.campaign.participant_delete_response import ParticipantDeleteResponse
from ...types.campaign.participant_analytics_response import ParticipantAnalyticsResponse
from ...types.campaign.participant_bulk_move_response import ParticipantBulkMoveResponse
from ...types.campaign.participant_bulk_delete_response import ParticipantBulkDeleteResponse
from ...types.campaign.participant_list_rewards_response import ParticipantListRewardsResponse
from ...types.campaign.participant_send_invites_response import ParticipantSendInvitesResponse
from ...types.campaign.participant_activity_logs_response import ParticipantActivityLogsResponse
from ...types.campaign.participant_trigger_referral_response import ParticipantTriggerReferralResponse
from ...types.campaign.participant_record_transaction_response import ParticipantRecordTransactionResponse
from ...types.campaign.participant_refund_transaction_response import ParticipantRefundTransactionResponse
from ...types.campaign.participant_get_payout_destination_response import ParticipantGetPayoutDestinationResponse
from ...types.campaign.participant_request_payout_destination_confirmation_response import (
    ParticipantRequestPayoutDestinationConfirmationResponse,
)

__all__ = ["ParticipantResource", "AsyncParticipantResource"]


class ParticipantResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ParticipantResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/growsurf/growsurf-python#accessing-raw-response-data-eg-headers
        """
        return ParticipantResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ParticipantResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/growsurf/growsurf-python#with_streaming_response
        """
        return ParticipantResourceWithStreamingResponse(self)

    def retrieve(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Participant:
        """
        Retrieves a single participant by GrowSurf participant ID or email address.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Participant,
        )

    def update(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        affiliate_status: Literal["APPROVED", "SUSPENDED", "BANNED"] | Omit = omit,
        email: str | Omit = omit,
        first_name: str | Omit = omit,
        group_id: Optional[str] | Omit = omit,
        language: Optional[Language] | Omit = omit,
        last_name: str | Omit = omit,
        metadata: Dict[str, object] | Omit = omit,
        notes: str | Omit = omit,
        referral_status: Literal["CREDIT_PENDING", "CREDIT_AWARDED", "CREDIT_EXPIRED"] | Omit = omit,
        referred_by: str | Omit = omit,
        unsubscribed: bool | Omit = omit,
        vanity_keys: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Participant:
        """
        Updates a participant by GrowSurf participant ID or email address. For affiliate
        programs, set `affiliateStatus` to `APPROVED`, `SUSPENDED`, or `BANNED`.
        `APPROVED` enrolls the participant as an affiliate. `SUSPENDED` and `BANNED`
        require an existing affiliate. This endpoint does not accept `isAffiliate`, and
        affiliate enrollment cannot be removed through REST.

        Args:
          affiliate_status: Affiliate programs only. Sets the affiliate status. `APPROVED` also enrolls a
              participant who is not yet an affiliate. `SUSPENDED` and `BANNED` are rejected for
              non-affiliates.

          group_id: Moves the participant to this group (`grp_…`), or to Default with `null`. This is
              a manual placement, so the groups' email and domain rules do not override it later.
              The move applies to new referrals only; rewards already earned keep their amounts. An
              ID that is not a group in this program returns `400`.

          language: The language of the participant's portal and program emails. Must be one of the
              program's languages (see `languages` in the program options). Send the base
              language or `null` to use the program's base language.

          metadata: Shallow custom metadata object.

          notes: Freeform internal notes about the participant (internal only, never exposed to
              participants).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=maybe_transform(
                {
                    "affiliate_status": affiliate_status,
                    "email": email,
                    "first_name": first_name,
                    "group_id": group_id,
                    "language": language,
                    "last_name": last_name,
                    "metadata": metadata,
                    "notes": notes,
                    "referral_status": referral_status,
                    "referred_by": referred_by,
                    "unsubscribed": unsubscribed,
                    "vanity_keys": vanity_keys,
                },
                participant_update_params.ParticipantUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Participant,
        )

    def delete(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantDeleteResponse:
        """
        Removes participant access immediately by GrowSurf participant ID or email address. Related record cleanup completes automatically. Do not repeat a successful deletion to finish cleanup. A `202` response includes pending analytics erasure details.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._delete(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantDeleteResponse,
        )

    def bulk_delete(
        self,
        id: str,
        *,
        participants: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantBulkDeleteResponse:
        """
        Deletes a list of participants from a program in one request. Each entry in
        `participants` is a GrowSurf participant ID or an email address (mixed lists are
        allowed). Up to `200` entries per request — chunk larger lists across multiple
        calls. The response reports a per-row `status` for every submitted entry, so a
        `200` can include rows that were `NOT_FOUND` or failed. Deletion is permanent. Successful rows lose participant access immediately; related record cleanup completes automatically, subject to required financial record retention. A `202` response also includes `analyticsErasure` when analytics erasure is pending.

        Args:
          participants: GrowSurf participant IDs and/or email addresses to delete. Mixed entries are
              allowed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/campaign/{id}/participants/bulk-delete", id=id),
            body=maybe_transform(
                {"participants": participants}, participant_bulk_delete_params.ParticipantBulkDeleteParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantBulkDeleteResponse,
        )

    def bulk_move(
        self,
        id: str,
        *,
        group_id: Optional[str],
        participants: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantBulkMoveResponse:
        """
        Moves a list of participants to a group, or to Default with `groupId: null`.
        Each entry in `participants` is a GrowSurf participant ID or an email address
        (mixed lists are allowed). Up to `200` entries per request. The response reports
        a per-row `status` for every submitted entry, so a `200` can include rows that
        were `NOT_FOUND`. All found participants move together: if the move fails, no one
        moves. A move is a manual placement, so the group's email and domain rules do not
        override it later, and it removes the participant from any other group's
        `PARTICIPANT` rules. A move applies to new referrals only. Rewards already earned
        keep their amounts. An ID that is not a group in this program returns `400`.

        Args:
          group_id: The group to move them to (`grp_…`), or `None` for Default.

          participants: GrowSurf participant IDs and/or email addresses to move. Mixed entries are
              allowed. 1 to 200 entries.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/campaign/{id}/participants/bulk-move", id=id),
            body=maybe_transform(
                {
                    "group_id": group_id,
                    "participants": participants,
                },
                participant_bulk_move_params.ParticipantBulkMoveParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantBulkMoveResponse,
        )

    def add(
        self,
        id: str,
        *,
        email: str,
        fingerprint: str | Omit = omit,
        first_name: str | Omit = omit,
        group_id: Optional[str] | Omit = omit,
        ip_address: str | Omit = omit,
        is_affiliate: bool | Omit = omit,
        language: Language | Omit = omit,
        last_name: str | Omit = omit,
        metadata: Dict[str, object] | Omit = omit,
        mobile_instance_id: str | Omit = omit,
        referral_status: Literal["CREDIT_PENDING", "CREDIT_AWARDED"] | Omit = omit,
        referred_at: Optional[int] | Omit = omit,
        referred_by: str | Omit = omit,
        us_state: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Participant:
        """
        Adds a new participant to the program. If the email already exists, the existing
        participant is returned unchanged. One exception: if that participant claimed an
        offer in the Claim Offer Popup and the signup is not complete yet, this call completes
        the signup with the original referrer and saves any non-blank `firstName`,
        `lastName`, and `metadata` you send. For affiliate programs, set `isAffiliate` to
        `true` to enroll a new participant as an approved affiliate or `false` to create
        a non-affiliate. If you omit `isAffiliate`, a valid `referredBy` creates a
        referred non-affiliate; without a valid referrer, the new participant is enrolled
        as an approved affiliate. You can send a valid `referredBy` with
        `isAffiliate: true` to keep the referral attribution and enroll the participant
        as an affiliate.

        Args:
          group_id: Places the new participant in this group (`grp_…`), or in Default with `null`.
              This is a manual placement, so the groups' email and domain rules do not apply to
              them. Applied only when this request creates the participant; to move an existing
              participant, use Update participant. An ID that is not a group in this program returns
              `400` and adds no one.

          is_affiliate: Affiliate programs only. Controls affiliate enrollment for a new participant.
              `true` enrolls the participant with `affiliateStatus: APPROVED`; `false` creates a
              non-affiliate without `affiliateStatus`. Existing participants are returned
              unchanged.

          language: The language of the participant's portal and program emails. Stored when it is one of
              the program's languages. A regional tag maps to its language (for example, `fr-BE` is
              stored as `fr`). Any other value is ignored and the program's base language applies.
              Applied only when this request creates the participant.

          metadata: Shallow custom metadata object.

          mobile_instance_id: Optional app-install scoped identifier for native mobile anti-fraud. Recommended
              for mobile participant creation and mobile participant token flows. The official
              mobile SDKs generate this as a lowercase UUID.

          referral_status: The referral credit status. Only meaningful when `referred_by` resolves to a
              referrer. When omitted it is derived from the program's referral trigger
              (`CREDIT_AWARDED`, `CREDIT_PENDING`, or `CREDIT_EXPIRED`); left unset when no referrer
              resolves.

          referred_at: When the participant was referred, in Unix milliseconds. Used only with a valid
              `referredBy`. If you omit `referralStatus`, GrowSurf compares this time with the
              program's referral credit window to set it. Defaults to the time of the request.

          referred_by: Referrer participant ID or email address.

          us_state: The US state the person is in, as a two-letter code such as `FL`. Omit it or
              send `null` when unknown. A signup is refused with `STATE_RESTRICTED` when this state,
              or the state of the signup's location, is listed in `compliance.blockedUsStates`. Any
              other value is rejected with `400`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/campaign/{id}/participant", id=id),
            body=maybe_transform(
                {
                    "email": email,
                    "fingerprint": fingerprint,
                    "first_name": first_name,
                    "group_id": group_id,
                    "ip_address": ip_address,
                    "is_affiliate": is_affiliate,
                    "language": language,
                    "last_name": last_name,
                    "metadata": metadata,
                    "mobile_instance_id": mobile_instance_id,
                    "referral_status": referral_status,
                    "referred_at": referred_at,
                    "referred_by": referred_by,
                    "us_state": us_state,
                },
                participant_add_params.ParticipantAddParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Participant,
        )

    def list_commissions(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        limit: int | Omit = omit,
        next_id: str | Omit = omit,
        status: Literal["PENDING", "APPROVED", "PAID", "REVERSED", "DELETED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantCommissionList:
        """
        **Affiliate programs only.** Retrieves a paged list of commissions earned by a
        participant.

        Args:
          limit: Number of results to return. Maximum 100.

          next_id: ID to start the next paged result set with.

          status: Participant commission status.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/commissions",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "next_id": next_id,
                        "status": status,
                    },
                    participant_list_commissions_params.ParticipantListCommissionsParams,
                ),
            ),
            cast_to=ParticipantCommissionList,
        )

    def list_payouts(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        limit: int | Omit = omit,
        next_id: str | Omit = omit,
        status: Literal["UPCOMING", "QUEUED", "ISSUED", "FAILED", "REVERSED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantPayoutList:
        """
        **Affiliate programs only.** Retrieves a paged list of payouts that belong to a
        participant.

        Args:
          limit: Number of results to return. Maximum 100.

          next_id: ID to start the next paged result set with.

          status: Participant payout status.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/payouts",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "next_id": next_id,
                        "status": status,
                    },
                    participant_list_payouts_params.ParticipantListPayoutsParams,
                ),
            ),
            cast_to=ParticipantPayoutList,
        )

    def list_referrals(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        desc: bool | Omit = omit,
        email: str | Omit = omit,
        first_name: str | Omit = omit,
        last_name: str | Omit = omit,
        limit: int | Omit = omit,
        next_id: str | Omit = omit,
        offset: int | Omit = omit,
        referral_status: ReferralStatus | Omit = omit,
        sort_by: Literal["updatedAt", "createdAt", "email", "referralTriggeredAt"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ReferralList:
        """
        Retrieves referrals and email invites made by a participant.

        Args:
          desc: Return results in descending order when true.

          email: URL-encoded email value to filter referral results.

          first_name: First name value to filter results.

          last_name: Last name value to filter results.

          limit: Number of results to return. Maximum 100.

          next_id: ID to start the next paged result set with.

          offset: Offset number used to skip through a result set.

          sort_by: Field used to sort referral results.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/referrals",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "desc": desc,
                        "email": email,
                        "first_name": first_name,
                        "last_name": last_name,
                        "limit": limit,
                        "next_id": next_id,
                        "offset": offset,
                        "referral_status": referral_status,
                        "sort_by": sort_by,
                    },
                    participant_list_referrals_params.ParticipantListReferralsParams,
                ),
            ),
            cast_to=ReferralList,
        )

    def list_rewards(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        limit: int | Omit = omit,
        next_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantListRewardsResponse:
        """
        Retrieves a paged list of rewards earned by a participant.

        Args:
          limit: Number of results to return. Maximum 100.

          next_id: ID to start the next paged result set with.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/rewards",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "next_id": next_id,
                    },
                    participant_list_rewards_params.ParticipantListRewardsParams,
                ),
            ),
            cast_to=ParticipantListRewardsResponse,
        )

    def record_transaction(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        currency: str,
        gross_amount: int,
        amount_cash_net: int | Omit = omit,
        amount_paid: int | Omit = omit,
        charge_id: str | Omit = omit,
        customer_id: str | Omit = omit,
        description: str | Omit = omit,
        external_id: str | Omit = omit,
        invoice_id: str | Omit = omit,
        invoice_subtotal_excluding_tax: int | Omit = omit,
        invoice_total: int | Omit = omit,
        invoice_total_excluding_tax: int | Omit = omit,
        net_amount: int | Omit = omit,
        order_id: str | Omit = omit,
        paid_at: int | Omit = omit,
        payment_id: str | Omit = omit,
        payment_intent_id: str | Omit = omit,
        subscription_id: str | Omit = omit,
        tax_amount: int | Omit = omit,
        total_tax_amount: int | Omit = omit,
        total_tax_amounts: Iterable[Dict[str, object]] | Omit = omit,
        total_taxes: Iterable[Dict[str, object]] | Omit = omit,
        transaction_id: str | Omit = omit,
        payment_provider: Literal["stripe", "chargebee", "recurly"] | Omit = omit,
        test_mode: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantRecordTransactionResponse:
        """
        **Affiliate programs only.** Records a sale made by a referred customer and
        generates affiliate commissions for their referrer when applicable. Requires at
        least one transaction identifier (externalId, transactionId, orderId, paymentId,
        invoiceId, paymentIntentId, or chargeId) so repeated requests can be
        de-duplicated — without one, a resent sale would create a second commission.
        Reuse the same identifier(s) when refunding.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return cast(
            ParticipantRecordTransactionResponse,
            self._post(
                path_template(
                    "/campaign/{id}/participant/{participant_id_or_email}/transaction",
                    id=id,
                    participant_id_or_email=participant_id_or_email,
                ),
                body=maybe_transform(
                    {
                        "currency": currency,
                        "gross_amount": gross_amount,
                        "amount_cash_net": amount_cash_net,
                        "amount_paid": amount_paid,
                        "charge_id": charge_id,
                        "customer_id": customer_id,
                        "description": description,
                        "external_id": external_id,
                        "invoice_id": invoice_id,
                        "invoice_subtotal_excluding_tax": invoice_subtotal_excluding_tax,
                        "invoice_total": invoice_total,
                        "invoice_total_excluding_tax": invoice_total_excluding_tax,
                        "net_amount": net_amount,
                        "order_id": order_id,
                        "paid_at": paid_at,
                        "payment_id": payment_id,
                        "payment_intent_id": payment_intent_id,
                        "subscription_id": subscription_id,
                        "tax_amount": tax_amount,
                        "total_tax_amount": total_tax_amount,
                        "total_tax_amounts": total_tax_amounts,
                        "total_taxes": total_taxes,
                        "transaction_id": transaction_id,
                        "payment_provider": payment_provider,
                        "test_mode": test_mode,
                    },
                    participant_record_transaction_params.ParticipantRecordTransactionParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, ParticipantRecordTransactionResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def refund_transaction(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        amendment_type: Literal["REFUND", "CHARGEBACK"] | Omit = omit,
        amount: int | Omit = omit,
        amount_refunded: int | Omit = omit,
        charge_id: str | Omit = omit,
        currency: str | Omit = omit,
        description: str | Omit = omit,
        external_id: str | Omit = omit,
        invoice_id: str | Omit = omit,
        order_id: str | Omit = omit,
        payment_id: str | Omit = omit,
        payment_intent_id: str | Omit = omit,
        refund_amount: int | Omit = omit,
        refund_history_complete: bool | Omit = omit,
        refund_id: str | Omit = omit,
        refund_status: str | Omit = omit,
        transaction_id: str | Omit = omit,
        payment_provider: Literal["stripe", "chargebee", "recurly"] | Omit = omit,
        test_mode: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantRefundTransactionResponse:
        """
        **Affiliate programs only.** Records an amendment (refund, partial refund,
        refund cancellation, or chargeback) against a previously recorded transaction
        and reverses or adjusts the referrer's commission. The inverse of Record
        Affiliate Transaction. Identify the original transaction with the same
        identifier(s) you sent when recording it. Commissions already paid out to the
        affiliate are not clawed back. The amendment still updates the sale revenue used
        in program reporting; full refunds and chargebacks also update tax reporting.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/transaction/refund",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=maybe_transform(
                {
                    "amendment_type": amendment_type,
                    "amount": amount,
                    "amount_refunded": amount_refunded,
                    "charge_id": charge_id,
                    "currency": currency,
                    "description": description,
                    "external_id": external_id,
                    "invoice_id": invoice_id,
                    "order_id": order_id,
                    "payment_id": payment_id,
                    "payment_intent_id": payment_intent_id,
                    "refund_amount": refund_amount,
                    "refund_history_complete": refund_history_complete,
                    "refund_id": refund_id,
                    "refund_status": refund_status,
                    "transaction_id": transaction_id,
                    "payment_provider": payment_provider,
                    "test_mode": test_mode,
                },
                participant_refund_transaction_params.ParticipantRefundTransactionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantRefundTransactionResponse,
        )

    def send_invites(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        email_addresses: SequenceNotStr[str],
        message_text: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantSendInvitesResponse:
        """
        Sends email invites on behalf of a participant to a list of email addresses.
        Sending invites via the API requires a **verified custom email domain** on the
        program. Until one is verified, it returns `success: false`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/invites",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=maybe_transform(
                {
                    "email_addresses": email_addresses,
                    "message_text": message_text,
                },
                participant_send_invites_params.ParticipantSendInvitesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantSendInvitesResponse,
        )

    def trigger_referral(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        delay_in_days: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantTriggerReferralResponse:
        """
        Triggers referral credit for an existing referred participant by GrowSurf
        participant ID or email address. Optionally pass `delayInDays` to hold the
        credit for a number of days before it is awarded (for example, to cover your own
        refund window). A delayed trigger can be cancelled before it is awarded with the
        Cancel delayed referral trigger request (DELETE on this same path).

        Args:
          delay_in_days: Number of whole days to hold referral credit before it is awarded. Useful for
              honoring a refund window before crediting a referrer. Omit this field to award
              credit immediately. The credit is awarded automatically once the delay elapses,
              and can be cancelled before then with the Cancel delayed referral trigger
              request. From `0` to `90`; `0` awards credit immediately.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/ref",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=maybe_transform(
                {"delay_in_days": delay_in_days}, participant_trigger_referral_params.ParticipantTriggerReferralParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantTriggerReferralResponse,
        )

    def cancel_delayed_referral(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantTriggerReferralResponse:
        """
        Cancels a pending delayed referral trigger for a participant (the companion to a
        delayed Trigger referral request). Use this to undo a scheduled referral credit
        before it is awarded, for example when a refund occurs inside your refund
        window. If the participant has no pending delayed trigger, `success` is returned
        as `false`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._delete(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/ref",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantTriggerReferralResponse,
        )

    def email(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        email_type: str | Omit = omit,
        body: str | Omit = omit,
        preheader: str | Omit = omit,
        subject: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailParticipantResponse:
        """
        Sends an email to a participant. Provide EITHER `emailType` to trigger one of
        the program's configured email templates, OR `subject` + `body` for a free-form
        email. Free-form emails are sent with the same compliance handling (company
        name, postal address, and an unsubscribe link are added automatically, and
        unsubscribed participants are suppressed). Sending requires the team to be
        verified by GrowSurf. Requires a **verified custom email domain** on the program
        (which can be completed in *Program Editor > 3. Emails > Email Settings*).
        Returns `400` until one is verified. Returns `400` while the program's emails
        are paused because too many emails bounced or were marked as spam. Goal,
        winner, commission, and payout emails still send. Resume emails in
        *Program Editor > 3. Emails*. The email is accepted for delivery.
        `welcomeNonReferred` can only be sent to advocates or approved, enrolled affiliates in a
        program that has not ended. Returns `400` for other recipients.

        Args:
          email_type: The program email template to trigger (template mode). Send the camelCase
              email-type key. The available types depend on the program type; the template's
              `isEnabled` setting controls automatic sends only. This endpoint can trigger any
              sendable template. System and transactional types (login link, payout destination
              confirmation, tax notifications), the invite email, and the follow-up reminder cannot
              be sent. Referral programs: `welcomeNonReferred`, `referralLinkViewedFirstTime`,
              `referralLinkUsed`, `referredSignup`, `welcomeReferred`, `offerClaimed`, `goalAchieved`,
              `campaignEndedWinners`, `campaignEndedNonWinners`, `progressUpdateMonthly`. Affiliate
              programs: `welcomeNonReferred`, `referralLinkViewedFirstTime`, `referredSignup`,
              `offerClaimed`, `commissionGenerated`, `commissionAdjusted`, `payoutPending`,
              `payoutSentSuccess`, `progressUpdateMonthly`.
              `welcomeNonReferred` can only be sent to advocates or approved, enrolled affiliates in
              a program that has not ended.

          body: HTML body for a free-form email. When `settings.design.layoutMode` is `INLINE`, include `{{emailFooter}}` in the body; `{{emailHeader}}` is optional. You can personalize it with dynamic text, inserting `{{...}}` tokens like `{{firstName}}` or `{{shareUrl}}`. See [Guide to using dynamic text in GrowSurf emails](https://support.growsurf.com/article/213-guide-to-using-dynamic-text-in-growsurf-emails).

          preheader: Optional preheader text for a free-form email.

          subject: Subject line for a free-form email. Supports dynamic text (`{{...}}` tokens), the same as the body.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/email",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=maybe_transform(
                {
                    "email_type": email_type,
                    "body": body,
                    "preheader": preheader,
                    "subject": subject,
                },
                participant_email_params.ParticipantEmailParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EmailParticipantResponse,
        )

    def list_activity_logs(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantActivityLogsResponse:
        """
        Returns a participant's activity logs, most recent first (offset/limit
        paginated).

        Args:
          limit: Number of logs to return (1–100, default 20).

          offset: Number of logs to skip.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/activity-logs",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "offset": offset,
                    },
                    participant_list_activity_logs_params.ParticipantListActivityLogsParams,
                ),
            ),
            cast_to=ParticipantActivityLogsResponse,
        )

    def retrieve_analytics(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        days: int | Omit = omit,
        end_date: int | Omit = omit,
        include: str | Omit = omit,
        interval: Literal["day", "week", "month"] | Omit = omit,
        start_date: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantAnalyticsResponse:
        """
        Retrieves analytics for a single participant — all-time engagement counters,
        leaderboard ranks, and per-channel share counts (plus affiliate revenue,
        commission, and payout metrics for affiliate programs). Pass `include=email`
        for `sent` (accepted for delivery), `delivered`, `opened`, `clicked`,
        `bounced`, and `spamComplaints` metrics attributed to this participant,
        including invitations they sent. Add `activation` for covered first milestones
        and the cohort anchor. Use `include=activation,series` for covered portal-view
        and share-action counts in each series bucket. Unknown history stays `null`
        with an explicit state and reason. `days`, `startDate`, and `endDate` filter
        only the optional `series` and `email` data. They do not filter the top-level
        `analytics`, `ranks`, or `shareCount` values.

        Args:
          days: Last number of days for optional `series` and `email` analytics.
              Defaults to 365. Maximum 1825. Does not filter the top-level all-time totals.

          end_date: End of a custom `series` and `email` analytics window as a Unix
              timestamp in milliseconds. Set it together with `startDate`. Does not filter
              the top-level all-time totals.

          include: Comma-separated optional data. `series` returns this participant's own
              activity per period; `email` returns `sent`, `delivered`, `opened`, `clicked`,
              `bounced`, `spamComplaints`, and per-email-type metrics attributed to the
              participant for the requested analytics window (including invitations they
              sent); `activation` returns the cohort anchor and covered first milestones.
              Request `activation,series` to add covered portal-view and share-action counts
              to every series item. Only documented tokens are accepted; an unknown token
              returns `400`.

          interval: Bucket size for the `series` (only used when `include` contains `series`).
              Defaults to `day`.

          start_date: Start of a custom `series` and `email` analytics window as a Unix
              timestamp in milliseconds. Set it together with `endDate`. Does not filter
              the top-level all-time totals.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/analytics",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "days": days,
                        "end_date": end_date,
                        "include": include,
                        "interval": interval,
                        "start_date": start_date,
                    },
                    participant_analytics_params.ParticipantAnalyticsParams,
                ),
            ),
            cast_to=ParticipantAnalyticsResponse,
        )

    def get_payout_destination(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantGetPayoutDestinationResponse:
        """
        Returns a participant's payout-destination status across every payout provider
        enabled for the program (PayPal and/or Wise). For each provider it reports the
        current status, the confirmed claim email, the legal recipient type, and — when a
        delivery bounced or a recipient was invalidated — the repair reason.
        `activeProvider` is the provider that currently gets paid, or `null` until the
        participant confirms one.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/payout-destination",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantGetPayoutDestinationResponse,
        )

    def request_payout_destination_confirmation(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        provider: Literal["PAYPAL", "VENMO", "WISECOM"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantRequestPayoutDestinationConfirmationResponse:
        """
        Sends the participant a one-time link to confirm their payout destination for the
        chosen provider. Only the participant can open the link and confirm — this
        endpoint just triggers the message. The provider must be enabled for the program.

        Args:
          provider: The payout provider the participant should confirm a destination for. `VENMO` uses a confirmed email and is available only when connected PayPal Payouts and payout-email confirmation are enabled in a USD program. Venmo recipients must be in the United States.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/payout-destination/request-confirmation",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=maybe_transform(
                {"provider": provider},
                participant_request_payout_destination_confirmation_params.ParticipantRequestPayoutDestinationConfirmationParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantRequestPayoutDestinationConfirmationResponse,
        )


class AsyncParticipantResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncParticipantResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/growsurf/growsurf-python#accessing-raw-response-data-eg-headers
        """
        return AsyncParticipantResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncParticipantResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/growsurf/growsurf-python#with_streaming_response
        """
        return AsyncParticipantResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Participant:
        """
        Retrieves a single participant by GrowSurf participant ID or email address.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Participant,
        )

    async def update(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        affiliate_status: Literal["APPROVED", "SUSPENDED", "BANNED"] | Omit = omit,
        email: str | Omit = omit,
        first_name: str | Omit = omit,
        group_id: Optional[str] | Omit = omit,
        language: Optional[Language] | Omit = omit,
        last_name: str | Omit = omit,
        metadata: Dict[str, object] | Omit = omit,
        notes: str | Omit = omit,
        referral_status: Literal["CREDIT_PENDING", "CREDIT_AWARDED", "CREDIT_EXPIRED"] | Omit = omit,
        referred_by: str | Omit = omit,
        unsubscribed: bool | Omit = omit,
        vanity_keys: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Participant:
        """
        Updates a participant by GrowSurf participant ID or email address. For affiliate
        programs, set `affiliateStatus` to `APPROVED`, `SUSPENDED`, or `BANNED`.
        `APPROVED` enrolls the participant as an affiliate. `SUSPENDED` and `BANNED`
        require an existing affiliate. This endpoint does not accept `isAffiliate`, and
        affiliate enrollment cannot be removed through REST.

        Args:
          affiliate_status: Affiliate programs only. Sets the affiliate status. `APPROVED` also enrolls a
              participant who is not yet an affiliate. `SUSPENDED` and `BANNED` are rejected for
              non-affiliates.

          group_id: Moves the participant to this group (`grp_…`), or to Default with `null`. This is
              a manual placement, so the groups' email and domain rules do not override it later.
              The move applies to new referrals only; rewards already earned keep their amounts. An
              ID that is not a group in this program returns `400`.

          language: The language of the participant's portal and program emails. Must be one of the
              program's languages (see `languages` in the program options). Send the base
              language or `null` to use the program's base language.

          metadata: Shallow custom metadata object.

          notes: Freeform internal notes about the participant (internal only, never exposed to
              participants).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=await async_maybe_transform(
                {
                    "affiliate_status": affiliate_status,
                    "email": email,
                    "first_name": first_name,
                    "group_id": group_id,
                    "language": language,
                    "last_name": last_name,
                    "metadata": metadata,
                    "notes": notes,
                    "referral_status": referral_status,
                    "referred_by": referred_by,
                    "unsubscribed": unsubscribed,
                    "vanity_keys": vanity_keys,
                },
                participant_update_params.ParticipantUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Participant,
        )

    async def delete(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantDeleteResponse:
        """
        Removes participant access immediately by GrowSurf participant ID or email address. Related record cleanup completes automatically. Do not repeat a successful deletion to finish cleanup. A `202` response includes pending analytics erasure details.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._delete(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantDeleteResponse,
        )

    async def bulk_delete(
        self,
        id: str,
        *,
        participants: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantBulkDeleteResponse:
        """
        Deletes a list of participants from a program in one request. Each entry in
        `participants` is a GrowSurf participant ID or an email address (mixed lists are
        allowed). Up to `200` entries per request — chunk larger lists across multiple
        calls. The response reports a per-row `status` for every submitted entry, so a
        `200` can include rows that were `NOT_FOUND` or failed. Deletion is permanent. Successful rows lose participant access immediately; related record cleanup completes automatically, subject to required financial record retention. A `202` response also includes `analyticsErasure` when analytics erasure is pending.

        Args:
          participants: GrowSurf participant IDs and/or email addresses to delete. Mixed entries are
              allowed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/campaign/{id}/participants/bulk-delete", id=id),
            body=await async_maybe_transform(
                {"participants": participants}, participant_bulk_delete_params.ParticipantBulkDeleteParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantBulkDeleteResponse,
        )

    async def bulk_move(
        self,
        id: str,
        *,
        group_id: Optional[str],
        participants: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantBulkMoveResponse:
        """
        Moves a list of participants to a group, or to Default with `groupId: null`.
        Each entry in `participants` is a GrowSurf participant ID or an email address
        (mixed lists are allowed). Up to `200` entries per request. The response reports
        a per-row `status` for every submitted entry, so a `200` can include rows that
        were `NOT_FOUND`. All found participants move together: if the move fails, no one
        moves. A move is a manual placement, so the group's email and domain rules do not
        override it later, and it removes the participant from any other group's
        `PARTICIPANT` rules. A move applies to new referrals only. Rewards already earned
        keep their amounts. An ID that is not a group in this program returns `400`.

        Args:
          group_id: The group to move them to (`grp_…`), or `None` for Default.

          participants: GrowSurf participant IDs and/or email addresses to move. Mixed entries are
              allowed. 1 to 200 entries.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/campaign/{id}/participants/bulk-move", id=id),
            body=await async_maybe_transform(
                {
                    "group_id": group_id,
                    "participants": participants,
                },
                participant_bulk_move_params.ParticipantBulkMoveParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantBulkMoveResponse,
        )

    async def add(
        self,
        id: str,
        *,
        email: str,
        fingerprint: str | Omit = omit,
        first_name: str | Omit = omit,
        group_id: Optional[str] | Omit = omit,
        ip_address: str | Omit = omit,
        is_affiliate: bool | Omit = omit,
        language: Language | Omit = omit,
        last_name: str | Omit = omit,
        metadata: Dict[str, object] | Omit = omit,
        mobile_instance_id: str | Omit = omit,
        referral_status: Literal["CREDIT_PENDING", "CREDIT_AWARDED"] | Omit = omit,
        referred_at: Optional[int] | Omit = omit,
        referred_by: str | Omit = omit,
        us_state: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Participant:
        """
        Adds a new participant to the program. If the email already exists, the existing
        participant is returned unchanged. One exception: if that participant claimed an
        offer in the Claim Offer Popup and the signup is not complete yet, this call completes
        the signup with the original referrer and saves any non-blank `firstName`,
        `lastName`, and `metadata` you send. For affiliate programs, set `isAffiliate` to
        `true` to enroll a new participant as an approved affiliate or `false` to create
        a non-affiliate. If you omit `isAffiliate`, a valid `referredBy` creates a
        referred non-affiliate; without a valid referrer, the new participant is enrolled
        as an approved affiliate. You can send a valid `referredBy` with
        `isAffiliate: true` to keep the referral attribution and enroll the participant
        as an affiliate.

        Args:
          group_id: Places the new participant in this group (`grp_…`), or in Default with `null`.
              This is a manual placement, so the groups' email and domain rules do not apply to
              them. Applied only when this request creates the participant; to move an existing
              participant, use Update participant. An ID that is not a group in this program returns
              `400` and adds no one.

          is_affiliate: Affiliate programs only. Controls affiliate enrollment for a new participant.
              `true` enrolls the participant with `affiliateStatus: APPROVED`; `false` creates a
              non-affiliate without `affiliateStatus`. Existing participants are returned
              unchanged.

          language: The language of the participant's portal and program emails. Stored when it is one of
              the program's languages. A regional tag maps to its language (for example, `fr-BE` is
              stored as `fr`). Any other value is ignored and the program's base language applies.
              Applied only when this request creates the participant.

          metadata: Shallow custom metadata object.

          mobile_instance_id: Optional app-install scoped identifier for native mobile anti-fraud. Recommended
              for mobile participant creation and mobile participant token flows. The official
              mobile SDKs generate this as a lowercase UUID.

          referral_status: The referral credit status. Only meaningful when `referred_by` resolves to a
              referrer. When omitted it is derived from the program's referral trigger
              (`CREDIT_AWARDED`, `CREDIT_PENDING`, or `CREDIT_EXPIRED`); left unset when no referrer
              resolves.

          referred_at: When the participant was referred, in Unix milliseconds. Used only with a valid
              `referredBy`. If you omit `referralStatus`, GrowSurf compares this time with the
              program's referral credit window to set it. Defaults to the time of the request.

          referred_by: Referrer participant ID or email address.

          us_state: The US state the person is in, as a two-letter code such as `FL`. Omit it or
              send `null` when unknown. A signup is refused with `STATE_RESTRICTED` when this state,
              or the state of the signup's location, is listed in `compliance.blockedUsStates`. Any
              other value is rejected with `400`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/campaign/{id}/participant", id=id),
            body=await async_maybe_transform(
                {
                    "email": email,
                    "fingerprint": fingerprint,
                    "first_name": first_name,
                    "group_id": group_id,
                    "ip_address": ip_address,
                    "is_affiliate": is_affiliate,
                    "language": language,
                    "last_name": last_name,
                    "metadata": metadata,
                    "mobile_instance_id": mobile_instance_id,
                    "referral_status": referral_status,
                    "referred_at": referred_at,
                    "referred_by": referred_by,
                    "us_state": us_state,
                },
                participant_add_params.ParticipantAddParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Participant,
        )

    async def list_commissions(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        limit: int | Omit = omit,
        next_id: str | Omit = omit,
        status: Literal["PENDING", "APPROVED", "PAID", "REVERSED", "DELETED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantCommissionList:
        """
        **Affiliate programs only.** Retrieves a paged list of commissions earned by a
        participant.

        Args:
          limit: Number of results to return. Maximum 100.

          next_id: ID to start the next paged result set with.

          status: Participant commission status.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/commissions",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "limit": limit,
                        "next_id": next_id,
                        "status": status,
                    },
                    participant_list_commissions_params.ParticipantListCommissionsParams,
                ),
            ),
            cast_to=ParticipantCommissionList,
        )

    async def list_payouts(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        limit: int | Omit = omit,
        next_id: str | Omit = omit,
        status: Literal["UPCOMING", "QUEUED", "ISSUED", "FAILED", "REVERSED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantPayoutList:
        """
        **Affiliate programs only.** Retrieves a paged list of payouts that belong to a
        participant.

        Args:
          limit: Number of results to return. Maximum 100.

          next_id: ID to start the next paged result set with.

          status: Participant payout status.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/payouts",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "limit": limit,
                        "next_id": next_id,
                        "status": status,
                    },
                    participant_list_payouts_params.ParticipantListPayoutsParams,
                ),
            ),
            cast_to=ParticipantPayoutList,
        )

    async def list_referrals(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        desc: bool | Omit = omit,
        email: str | Omit = omit,
        first_name: str | Omit = omit,
        last_name: str | Omit = omit,
        limit: int | Omit = omit,
        next_id: str | Omit = omit,
        offset: int | Omit = omit,
        referral_status: ReferralStatus | Omit = omit,
        sort_by: Literal["updatedAt", "createdAt", "email", "referralTriggeredAt"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ReferralList:
        """
        Retrieves referrals and email invites made by a participant.

        Args:
          desc: Return results in descending order when true.

          email: URL-encoded email value to filter referral results.

          first_name: First name value to filter results.

          last_name: Last name value to filter results.

          limit: Number of results to return. Maximum 100.

          next_id: ID to start the next paged result set with.

          offset: Offset number used to skip through a result set.

          sort_by: Field used to sort referral results.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/referrals",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "desc": desc,
                        "email": email,
                        "first_name": first_name,
                        "last_name": last_name,
                        "limit": limit,
                        "next_id": next_id,
                        "offset": offset,
                        "referral_status": referral_status,
                        "sort_by": sort_by,
                    },
                    participant_list_referrals_params.ParticipantListReferralsParams,
                ),
            ),
            cast_to=ReferralList,
        )

    async def list_rewards(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        limit: int | Omit = omit,
        next_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantListRewardsResponse:
        """
        Retrieves a paged list of rewards earned by a participant.

        Args:
          limit: Number of results to return. Maximum 100.

          next_id: ID to start the next paged result set with.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/rewards",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "limit": limit,
                        "next_id": next_id,
                    },
                    participant_list_rewards_params.ParticipantListRewardsParams,
                ),
            ),
            cast_to=ParticipantListRewardsResponse,
        )

    async def record_transaction(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        currency: str,
        gross_amount: int,
        amount_cash_net: int | Omit = omit,
        amount_paid: int | Omit = omit,
        charge_id: str | Omit = omit,
        customer_id: str | Omit = omit,
        description: str | Omit = omit,
        external_id: str | Omit = omit,
        invoice_id: str | Omit = omit,
        invoice_subtotal_excluding_tax: int | Omit = omit,
        invoice_total: int | Omit = omit,
        invoice_total_excluding_tax: int | Omit = omit,
        net_amount: int | Omit = omit,
        order_id: str | Omit = omit,
        paid_at: int | Omit = omit,
        payment_id: str | Omit = omit,
        payment_intent_id: str | Omit = omit,
        subscription_id: str | Omit = omit,
        tax_amount: int | Omit = omit,
        total_tax_amount: int | Omit = omit,
        total_tax_amounts: Iterable[Dict[str, object]] | Omit = omit,
        total_taxes: Iterable[Dict[str, object]] | Omit = omit,
        transaction_id: str | Omit = omit,
        payment_provider: Literal["stripe", "chargebee", "recurly"] | Omit = omit,
        test_mode: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantRecordTransactionResponse:
        """
        **Affiliate programs only.** Records a sale made by a referred customer and
        generates affiliate commissions for their referrer when applicable. Requires at
        least one transaction identifier (externalId, transactionId, orderId, paymentId,
        invoiceId, paymentIntentId, or chargeId) so repeated requests can be
        de-duplicated — without one, a resent sale would create a second commission.
        Reuse the same identifier(s) when refunding.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return cast(
            ParticipantRecordTransactionResponse,
            await self._post(
                path_template(
                    "/campaign/{id}/participant/{participant_id_or_email}/transaction",
                    id=id,
                    participant_id_or_email=participant_id_or_email,
                ),
                body=await async_maybe_transform(
                    {
                        "currency": currency,
                        "gross_amount": gross_amount,
                        "amount_cash_net": amount_cash_net,
                        "amount_paid": amount_paid,
                        "charge_id": charge_id,
                        "customer_id": customer_id,
                        "description": description,
                        "external_id": external_id,
                        "invoice_id": invoice_id,
                        "invoice_subtotal_excluding_tax": invoice_subtotal_excluding_tax,
                        "invoice_total": invoice_total,
                        "invoice_total_excluding_tax": invoice_total_excluding_tax,
                        "net_amount": net_amount,
                        "order_id": order_id,
                        "paid_at": paid_at,
                        "payment_id": payment_id,
                        "payment_intent_id": payment_intent_id,
                        "subscription_id": subscription_id,
                        "tax_amount": tax_amount,
                        "total_tax_amount": total_tax_amount,
                        "total_tax_amounts": total_tax_amounts,
                        "total_taxes": total_taxes,
                        "transaction_id": transaction_id,
                        "payment_provider": payment_provider,
                        "test_mode": test_mode,
                    },
                    participant_record_transaction_params.ParticipantRecordTransactionParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, ParticipantRecordTransactionResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def refund_transaction(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        amendment_type: Literal["REFUND", "CHARGEBACK"] | Omit = omit,
        amount: int | Omit = omit,
        amount_refunded: int | Omit = omit,
        charge_id: str | Omit = omit,
        currency: str | Omit = omit,
        description: str | Omit = omit,
        external_id: str | Omit = omit,
        invoice_id: str | Omit = omit,
        order_id: str | Omit = omit,
        payment_id: str | Omit = omit,
        payment_intent_id: str | Omit = omit,
        refund_amount: int | Omit = omit,
        refund_history_complete: bool | Omit = omit,
        refund_id: str | Omit = omit,
        refund_status: str | Omit = omit,
        transaction_id: str | Omit = omit,
        payment_provider: Literal["stripe", "chargebee", "recurly"] | Omit = omit,
        test_mode: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantRefundTransactionResponse:
        """
        **Affiliate programs only.** Records an amendment (refund, partial refund,
        refund cancellation, or chargeback) against a previously recorded transaction
        and reverses or adjusts the referrer's commission. The inverse of Record
        Affiliate Transaction. Identify the original transaction with the same
        identifier(s) you sent when recording it. Commissions already paid out to the
        affiliate are not clawed back. The amendment still updates the sale revenue used
        in program reporting; full refunds and chargebacks also update tax reporting.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/transaction/refund",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=await async_maybe_transform(
                {
                    "amendment_type": amendment_type,
                    "amount": amount,
                    "amount_refunded": amount_refunded,
                    "charge_id": charge_id,
                    "currency": currency,
                    "description": description,
                    "external_id": external_id,
                    "invoice_id": invoice_id,
                    "order_id": order_id,
                    "payment_id": payment_id,
                    "payment_intent_id": payment_intent_id,
                    "refund_amount": refund_amount,
                    "refund_history_complete": refund_history_complete,
                    "refund_id": refund_id,
                    "refund_status": refund_status,
                    "transaction_id": transaction_id,
                    "payment_provider": payment_provider,
                    "test_mode": test_mode,
                },
                participant_refund_transaction_params.ParticipantRefundTransactionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantRefundTransactionResponse,
        )

    async def send_invites(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        email_addresses: SequenceNotStr[str],
        message_text: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantSendInvitesResponse:
        """
        Sends email invites on behalf of a participant to a list of email addresses.
        Sending invites via the API requires a **verified custom email domain** on the
        program. Until one is verified, it returns `success: false`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/invites",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=await async_maybe_transform(
                {
                    "email_addresses": email_addresses,
                    "message_text": message_text,
                },
                participant_send_invites_params.ParticipantSendInvitesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantSendInvitesResponse,
        )

    async def trigger_referral(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        delay_in_days: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantTriggerReferralResponse:
        """
        Triggers referral credit for an existing referred participant by GrowSurf
        participant ID or email address. Optionally pass `delayInDays` to hold the
        credit for a number of days before it is awarded (for example, to cover your own
        refund window). A delayed trigger can be cancelled before it is awarded with the
        Cancel delayed referral trigger request (DELETE on this same path).

        Args:
          delay_in_days: Number of whole days to hold referral credit before it is awarded. Useful for
              honoring a refund window before crediting a referrer. Omit this field to award
              credit immediately. The credit is awarded automatically once the delay elapses,
              and can be cancelled before then with the Cancel delayed referral trigger
              request. From `0` to `90`; `0` awards credit immediately.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/ref",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=await async_maybe_transform(
                {"delay_in_days": delay_in_days}, participant_trigger_referral_params.ParticipantTriggerReferralParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantTriggerReferralResponse,
        )

    async def cancel_delayed_referral(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantTriggerReferralResponse:
        """
        Cancels a pending delayed referral trigger for a participant (the companion to a
        delayed Trigger referral request). Use this to undo a scheduled referral credit
        before it is awarded, for example when a refund occurs inside your refund
        window. If the participant has no pending delayed trigger, `success` is returned
        as `false`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._delete(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/ref",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantTriggerReferralResponse,
        )

    async def email(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        email_type: str | Omit = omit,
        body: str | Omit = omit,
        preheader: str | Omit = omit,
        subject: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailParticipantResponse:
        """
        Sends an email to a participant. Provide EITHER `emailType` to trigger one of
        the program's configured email templates, OR `subject` + `body` for a free-form
        email. Free-form emails are sent with the same compliance handling (company
        name, postal address, and an unsubscribe link are added automatically, and
        unsubscribed participants are suppressed). Sending requires the team to be
        verified by GrowSurf. Requires a **verified custom email domain** on the program
        (which can be completed in *Program Editor > 3. Emails > Email Settings*).
        Returns `400` until one is verified. Returns `400` while the program's emails
        are paused because too many emails bounced or were marked as spam. Goal,
        winner, commission, and payout emails still send. Resume emails in
        *Program Editor > 3. Emails*. The email is accepted for delivery.
        `welcomeNonReferred` can only be sent to advocates or approved, enrolled affiliates in a
        program that has not ended. Returns `400` for other recipients.

        Args:
          email_type: The program email template to trigger (template mode). Send the camelCase
              email-type key. The available types depend on the program type; the template's
              `isEnabled` setting controls automatic sends only. This endpoint can trigger any
              sendable template. System and transactional types (login link, payout destination
              confirmation, tax notifications), the invite email, and the follow-up reminder cannot
              be sent. Referral programs: `welcomeNonReferred`, `referralLinkViewedFirstTime`,
              `referralLinkUsed`, `referredSignup`, `welcomeReferred`, `offerClaimed`, `goalAchieved`,
              `campaignEndedWinners`, `campaignEndedNonWinners`, `progressUpdateMonthly`. Affiliate
              programs: `welcomeNonReferred`, `referralLinkViewedFirstTime`, `referredSignup`,
              `offerClaimed`, `commissionGenerated`, `commissionAdjusted`, `payoutPending`,
              `payoutSentSuccess`, `progressUpdateMonthly`.
              `welcomeNonReferred` can only be sent to advocates or approved, enrolled affiliates in
              a program that has not ended.

          body: HTML body for a free-form email. When `settings.design.layoutMode` is `INLINE`, include `{{emailFooter}}` in the body; `{{emailHeader}}` is optional. You can personalize it with dynamic text, inserting `{{...}}` tokens like `{{firstName}}` or `{{shareUrl}}`. See [Guide to using dynamic text in GrowSurf emails](https://support.growsurf.com/article/213-guide-to-using-dynamic-text-in-growsurf-emails).

          preheader: Optional preheader text for a free-form email.

          subject: Subject line for a free-form email. Supports dynamic text (`{{...}}` tokens), the same as the body.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/email",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=await async_maybe_transform(
                {
                    "email_type": email_type,
                    "body": body,
                    "preheader": preheader,
                    "subject": subject,
                },
                participant_email_params.ParticipantEmailParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EmailParticipantResponse,
        )

    async def list_activity_logs(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantActivityLogsResponse:
        """
        Returns a participant's activity logs, most recent first (offset/limit
        paginated).

        Args:
          limit: Number of logs to return (1–100, default 20).

          offset: Number of logs to skip.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/activity-logs",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "limit": limit,
                        "offset": offset,
                    },
                    participant_list_activity_logs_params.ParticipantListActivityLogsParams,
                ),
            ),
            cast_to=ParticipantActivityLogsResponse,
        )

    async def retrieve_analytics(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        days: int | Omit = omit,
        end_date: int | Omit = omit,
        include: str | Omit = omit,
        interval: Literal["day", "week", "month"] | Omit = omit,
        start_date: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantAnalyticsResponse:
        """
        Retrieves analytics for a single participant — all-time engagement counters,
        leaderboard ranks, and per-channel share counts (plus affiliate revenue,
        commission, and payout metrics for affiliate programs). Pass `include=email`
        for `sent` (accepted for delivery), `delivered`, `opened`, `clicked`,
        `bounced`, and `spamComplaints` metrics attributed to this participant,
        including invitations they sent. Add `activation` for covered first milestones
        and the cohort anchor. Use `include=activation,series` for covered portal-view
        and share-action counts in each series bucket. Unknown history stays `null`
        with an explicit state and reason. `days`, `startDate`, and `endDate` filter
        only the optional `series` and `email` data. They do not filter the top-level
        `analytics`, `ranks`, or `shareCount` values.

        Args:
          days: Last number of days for optional `series` and `email` analytics.
              Defaults to 365. Maximum 1825. Does not filter the top-level all-time totals.

          end_date: End of a custom `series` and `email` analytics window as a Unix
              timestamp in milliseconds. Set it together with `startDate`. Does not filter
              the top-level all-time totals.

          include: Comma-separated optional data. `series` returns this participant's own
              activity per period; `email` returns `sent`, `delivered`, `opened`, `clicked`,
              `bounced`, `spamComplaints`, and per-email-type metrics attributed to the
              participant for the requested analytics window (including invitations they
              sent); `activation` returns the cohort anchor and covered first milestones.
              Request `activation,series` to add covered portal-view and share-action counts
              to every series item. Only documented tokens are accepted; an unknown token
              returns `400`.

          interval: Bucket size for the `series` (only used when `include` contains `series`).
              Defaults to `day`.

          start_date: Start of a custom `series` and `email` analytics window as a Unix
              timestamp in milliseconds. Set it together with `endDate`. Does not filter
              the top-level all-time totals.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/analytics",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "days": days,
                        "end_date": end_date,
                        "include": include,
                        "interval": interval,
                        "start_date": start_date,
                    },
                    participant_analytics_params.ParticipantAnalyticsParams,
                ),
            ),
            cast_to=ParticipantAnalyticsResponse,
        )

    async def get_payout_destination(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantGetPayoutDestinationResponse:
        """
        Returns a participant's payout-destination status across every payout provider
        enabled for the program (PayPal and/or Wise). For each provider it reports the
        current status, the confirmed claim email, the legal recipient type, and — when a
        delivery bounced or a recipient was invalidated — the repair reason.
        `activeProvider` is the provider that currently gets paid, or `null` until the
        participant confirms one.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._get(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/payout-destination",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantGetPayoutDestinationResponse,
        )

    async def request_payout_destination_confirmation(
        self,
        participant_id_or_email: str,
        *,
        id: str,
        provider: Literal["PAYPAL", "VENMO", "WISECOM"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantRequestPayoutDestinationConfirmationResponse:
        """
        Sends the participant a one-time link to confirm their payout destination for the
        chosen provider. Only the participant can open the link and confirm — this
        endpoint just triggers the message. The provider must be enabled for the program.

        Args:
          provider: The payout provider the participant should confirm a destination for. `VENMO` uses a confirmed email and is available only when connected PayPal Payouts and payout-email confirmation are enabled in a USD program. Venmo recipients must be in the United States.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not participant_id_or_email:
            raise ValueError(
                f"Expected a non-empty value for `participant_id_or_email` but received {participant_id_or_email!r}"
            )
        return await self._post(
            path_template(
                "/campaign/{id}/participant/{participant_id_or_email}/payout-destination/request-confirmation",
                id=id,
                participant_id_or_email=participant_id_or_email,
            ),
            body=await async_maybe_transform(
                {"provider": provider},
                participant_request_payout_destination_confirmation_params.ParticipantRequestPayoutDestinationConfirmationParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantRequestPayoutDestinationConfirmationResponse,
        )


class ParticipantResourceWithRawResponse:
    def __init__(self, participant: ParticipantResource) -> None:
        self._participant = participant

        self.retrieve = to_raw_response_wrapper(
            participant.retrieve,
        )
        self.update = to_raw_response_wrapper(
            participant.update,
        )
        self.delete = to_raw_response_wrapper(
            participant.delete,
        )
        self.bulk_delete = to_raw_response_wrapper(
            participant.bulk_delete,
        )
        self.bulk_move = to_raw_response_wrapper(
            participant.bulk_move,
        )
        self.add = to_raw_response_wrapper(
            participant.add,
        )
        self.list_commissions = to_raw_response_wrapper(
            participant.list_commissions,
        )
        self.list_payouts = to_raw_response_wrapper(
            participant.list_payouts,
        )
        self.list_referrals = to_raw_response_wrapper(
            participant.list_referrals,
        )
        self.list_rewards = to_raw_response_wrapper(
            participant.list_rewards,
        )
        self.record_transaction = to_raw_response_wrapper(
            participant.record_transaction,
        )
        self.refund_transaction = to_raw_response_wrapper(
            participant.refund_transaction,
        )
        self.send_invites = to_raw_response_wrapper(
            participant.send_invites,
        )
        self.trigger_referral = to_raw_response_wrapper(
            participant.trigger_referral,
        )
        self.cancel_delayed_referral = to_raw_response_wrapper(
            participant.cancel_delayed_referral,
        )
        self.email = to_raw_response_wrapper(
            participant.email,
        )
        self.list_activity_logs = to_raw_response_wrapper(
            participant.list_activity_logs,
        )
        self.retrieve_analytics = to_raw_response_wrapper(
            participant.retrieve_analytics,
        )
        self.get_payout_destination = to_raw_response_wrapper(
            participant.get_payout_destination,
        )
        self.request_payout_destination_confirmation = to_raw_response_wrapper(
            participant.request_payout_destination_confirmation,
        )


class AsyncParticipantResourceWithRawResponse:
    def __init__(self, participant: AsyncParticipantResource) -> None:
        self._participant = participant

        self.retrieve = async_to_raw_response_wrapper(
            participant.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            participant.update,
        )
        self.delete = async_to_raw_response_wrapper(
            participant.delete,
        )
        self.bulk_delete = async_to_raw_response_wrapper(
            participant.bulk_delete,
        )
        self.bulk_move = async_to_raw_response_wrapper(
            participant.bulk_move,
        )
        self.add = async_to_raw_response_wrapper(
            participant.add,
        )
        self.list_commissions = async_to_raw_response_wrapper(
            participant.list_commissions,
        )
        self.list_payouts = async_to_raw_response_wrapper(
            participant.list_payouts,
        )
        self.list_referrals = async_to_raw_response_wrapper(
            participant.list_referrals,
        )
        self.list_rewards = async_to_raw_response_wrapper(
            participant.list_rewards,
        )
        self.record_transaction = async_to_raw_response_wrapper(
            participant.record_transaction,
        )
        self.refund_transaction = async_to_raw_response_wrapper(
            participant.refund_transaction,
        )
        self.send_invites = async_to_raw_response_wrapper(
            participant.send_invites,
        )
        self.trigger_referral = async_to_raw_response_wrapper(
            participant.trigger_referral,
        )
        self.cancel_delayed_referral = async_to_raw_response_wrapper(
            participant.cancel_delayed_referral,
        )
        self.email = async_to_raw_response_wrapper(
            participant.email,
        )
        self.list_activity_logs = async_to_raw_response_wrapper(
            participant.list_activity_logs,
        )
        self.retrieve_analytics = async_to_raw_response_wrapper(
            participant.retrieve_analytics,
        )
        self.get_payout_destination = async_to_raw_response_wrapper(
            participant.get_payout_destination,
        )
        self.request_payout_destination_confirmation = async_to_raw_response_wrapper(
            participant.request_payout_destination_confirmation,
        )


class ParticipantResourceWithStreamingResponse:
    def __init__(self, participant: ParticipantResource) -> None:
        self._participant = participant

        self.retrieve = to_streamed_response_wrapper(
            participant.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            participant.update,
        )
        self.delete = to_streamed_response_wrapper(
            participant.delete,
        )
        self.bulk_delete = to_streamed_response_wrapper(
            participant.bulk_delete,
        )
        self.bulk_move = to_streamed_response_wrapper(
            participant.bulk_move,
        )
        self.add = to_streamed_response_wrapper(
            participant.add,
        )
        self.list_commissions = to_streamed_response_wrapper(
            participant.list_commissions,
        )
        self.list_payouts = to_streamed_response_wrapper(
            participant.list_payouts,
        )
        self.list_referrals = to_streamed_response_wrapper(
            participant.list_referrals,
        )
        self.list_rewards = to_streamed_response_wrapper(
            participant.list_rewards,
        )
        self.record_transaction = to_streamed_response_wrapper(
            participant.record_transaction,
        )
        self.refund_transaction = to_streamed_response_wrapper(
            participant.refund_transaction,
        )
        self.send_invites = to_streamed_response_wrapper(
            participant.send_invites,
        )
        self.trigger_referral = to_streamed_response_wrapper(
            participant.trigger_referral,
        )
        self.cancel_delayed_referral = to_streamed_response_wrapper(
            participant.cancel_delayed_referral,
        )
        self.email = to_streamed_response_wrapper(
            participant.email,
        )
        self.list_activity_logs = to_streamed_response_wrapper(
            participant.list_activity_logs,
        )
        self.retrieve_analytics = to_streamed_response_wrapper(
            participant.retrieve_analytics,
        )
        self.get_payout_destination = to_streamed_response_wrapper(
            participant.get_payout_destination,
        )
        self.request_payout_destination_confirmation = to_streamed_response_wrapper(
            participant.request_payout_destination_confirmation,
        )


class AsyncParticipantResourceWithStreamingResponse:
    def __init__(self, participant: AsyncParticipantResource) -> None:
        self._participant = participant

        self.retrieve = async_to_streamed_response_wrapper(
            participant.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            participant.update,
        )
        self.delete = async_to_streamed_response_wrapper(
            participant.delete,
        )
        self.bulk_delete = async_to_streamed_response_wrapper(
            participant.bulk_delete,
        )
        self.bulk_move = async_to_streamed_response_wrapper(
            participant.bulk_move,
        )
        self.add = async_to_streamed_response_wrapper(
            participant.add,
        )
        self.list_commissions = async_to_streamed_response_wrapper(
            participant.list_commissions,
        )
        self.list_payouts = async_to_streamed_response_wrapper(
            participant.list_payouts,
        )
        self.list_referrals = async_to_streamed_response_wrapper(
            participant.list_referrals,
        )
        self.list_rewards = async_to_streamed_response_wrapper(
            participant.list_rewards,
        )
        self.record_transaction = async_to_streamed_response_wrapper(
            participant.record_transaction,
        )
        self.refund_transaction = async_to_streamed_response_wrapper(
            participant.refund_transaction,
        )
        self.send_invites = async_to_streamed_response_wrapper(
            participant.send_invites,
        )
        self.trigger_referral = async_to_streamed_response_wrapper(
            participant.trigger_referral,
        )
        self.cancel_delayed_referral = async_to_streamed_response_wrapper(
            participant.cancel_delayed_referral,
        )
        self.email = async_to_streamed_response_wrapper(
            participant.email,
        )
        self.list_activity_logs = async_to_streamed_response_wrapper(
            participant.list_activity_logs,
        )
        self.retrieve_analytics = async_to_streamed_response_wrapper(
            participant.retrieve_analytics,
        )
        self.get_payout_destination = async_to_streamed_response_wrapper(
            participant.get_payout_destination,
        )
        self.request_payout_destination_confirmation = async_to_streamed_response_wrapper(
            participant.request_payout_destination_confirmation,
        )
