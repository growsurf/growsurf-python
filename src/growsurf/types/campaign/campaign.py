# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .reward_tax_valuation import RewardTaxValuation
from ..commission_structure import CommissionStructure

__all__ = ["Campaign", "Reward"]


class Reward(BaseModel):
    id: str

    is_unlimited: bool = FieldInfo(alias="isUnlimited")

    metadata: Dict[str, object]
    """Shallow custom metadata object."""

    type: Literal["SINGLE_SIDED", "DOUBLE_SIDED", "MILESTONE", "LEADERBOARD", "AFFILIATE"]

    commission_structure: Optional[CommissionStructure] = FieldInfo(alias="commissionStructure", default=None)

    conversions_required: Optional[int] = FieldInfo(alias="conversionsRequired", default=None)

    coupon_code: Optional[str] = FieldInfo(alias="couponCode", default=None)

    description: Optional[str] = None

    event: Optional[Literal["LEAD", "CONVERSION"]] = None
    """The event that earns this Campaign Reward.

    Present only for `SINGLE_SIDED`, `DOUBLE_SIDED`, and `MILESTONE` rewards. Legacy
    Campaign Rewards return `CONVERSION`.
    """

    group_id: Optional[str] = FieldInfo(alias="groupId", default=None)
    """The group this reward belongs to (`grp_…`), or `None` for Default.

    A participant earns only their own group's rewards.
    """

    image_url: Optional[str] = FieldInfo(alias="imageUrl", default=None)

    image_icon_key: Optional[
        Literal[
            "GIFT_1",
            "GIFT_2",
            "GIFT_3",
            "GIFT_4",
            "GIFT_5",
            "GIFT_6",
            "GIFT_CARD",
            "CASH",
            "COIN",
            "CARD",
            "STAR_1",
            "STAR_2",
            "STAR_3",
            "TROPHY",
            "CROWN",
            "SEAL",
            "HEART_1",
            "HEART_2",
            "TAG",
            "DIAMOND",
            "CONFETTI",
            "ROCKET",
        ]
    ] = FieldInfo(alias="imageIconKey", default=None)
    """The starter icon shown for the reward, or `null` when `imageUrl` is your own image."""

    is_visible: Optional[bool] = FieldInfo(alias="isVisible", default=None)
    """Whether the reward is enabled.

    When `false`, the reward is disabled: hidden from participants (including those who
    already earned it) and no longer awarded. Set `true` to make it visible and awardable.
    """

    limit: Optional[int] = None
    """`-1` represents an unlimited reward in REST responses."""

    limit_duration: Optional[Literal["IN_TOTAL", "PER_MONTH", "PER_YEAR"]] = FieldInfo(
        alias="limitDuration", default=None
    )

    next_milestone_prefix: Optional[str] = FieldInfo(alias="nextMilestonePrefix", default=None)

    next_milestone_suffix: Optional[str] = FieldInfo(alias="nextMilestoneSuffix", default=None)

    number_of_winners: Optional[int] = FieldInfo(alias="numberOfWinners", default=None)

    order: Optional[int] = None

    referral_coupon_code: Optional[str] = FieldInfo(alias="referralCouponCode", default=None)
    """A legacy static coupon code shown to the referred friend in the reward-won email and webhook (double-sided rewards).

    Display text only; superseded by a connected billing integration's issued coupon
    when one exists.
    """

    referral_description: Optional[str] = FieldInfo(alias="referralDescription", default=None)

    referred_reward_upfront: Optional[bool] = FieldInfo(alias="referredRewardUpfront", default=None)

    referred_value: Optional[RewardTaxValuation] = FieldInfo(alias="referredValue", default=None)
    """Tax treatment override for the referred friend's side of a double-sided reward. Null inherits the program's confirmed default.
    """

    title: Optional[str] = None
    """The reward title (internal label)."""

    value: Optional[RewardTaxValuation] = None
    """Tax valuation for the reward (the referrer's side of a double-sided reward).

    Used by tax documentation / 1099 reporting.
    """


class Campaign(BaseModel):
    id: str

    impression_count: int = FieldInfo(alias="impressionCount")

    invite_count: int = FieldInfo(alias="inviteCount")

    name: str

    participant_count: int = FieldInfo(alias="participantCount")

    referral_count: int = FieldInfo(alias="referralCount")

    rewards: List[Reward]

    status: Literal["DRAFT", "PENDING", "IN_PROGRESS", "COMPLETE", "CANCELLED", "DELETED"]

    type: Literal["REFERRAL", "AFFILIATE"]

    winner_count: int = FieldInfo(alias="winnerCount")

    currency_iso: Optional[str] = FieldInfo(alias="currencyISO", default=None)
