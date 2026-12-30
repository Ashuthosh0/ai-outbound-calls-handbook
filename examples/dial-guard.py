"""Dial guard: the last yes, no or not yet before an AI voice call goes out.

Start it with `python dial-guard.py` and it tests itself. Nothing to install,
except the "tzdata" package on Windows once you use real time zones.

This is teaching code and not legal advice. LEGAL_HOURS covers two sample
regions only. Get it reviewed, and add every place you ring, before real use.
Whenever a fact is missing, the guard refuses the call.
"""
from dataclasses import dataclass, field
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

HOUSE_HOURS = (time(9), time(20))  # a cautious choice of ours; no law sets it
LEGAL_HOURS = {
    "US": (time(8), time(21)),     # 47 CFR 64.1200(c)(1)
    "US-FL": (time(8), time(20)),  # Florida Statutes 501.616(6)
}
ONE_DAY = timedelta(hours=24)
DAILY_LIMIT = 2
LIFETIME_LIMIT = 4
REST_BETWEEN_TRIES = timedelta(hours=3)
DNC_COPY_MAX_DAYS = 31


@dataclass
class Permission:
    number: str
    topics: set
    channels: set
    in_writing: bool = False
    withdrawn: bool = False


@dataclass
class Person:
    number: str
    region: str               # for example "US-FL", "US-TX" or "IN-MH"
    zone_name: str | None     # taken from an address; an area code is not proof
    permission: Permission | None
    past_calls: list = field(default_factory=list)  # aware datetimes, whichever of our numbers rang


@dataclass(frozen=True)
class Verdict:
    outcome: str              # "dial", "hold" or "refuse"
    why: str
    not_before: datetime | None = None


def refuse(why: str) -> Verdict:
    return Verdict("refuse", why)


def permitted_hours(region: str):
    """Overlap of the house hours with any country and state hours we hold."""
    country = region.split("-")[0]
    applicable = [HOUSE_HOURS] + [LEGAL_HOURS[k] for k in (country, region) if k in LEGAL_HOURS]
    return max(start for start, _ in applicable), min(end for _, end in applicable)


def first_open_moment(local: datetime, start: time, end: time) -> datetime:
    """Return `local` unchanged during open hours, or else the next opening."""
    clock = local.time()
    if start <= clock < end:
        return local
    opening_day = local.date() + timedelta(days=0 if clock < start else 1)
    return datetime.combine(opening_day, start, tzinfo=local.tzinfo)


def permission_problem(person: Person, topic: str, today: date, dnc_copy_date: date | None):
    """Explain what is wrong with the permission held, or return None."""
    held = person.permission
    if held is None or held.number != person.number:
        return "no permission held for this number"
    if held.withdrawn:
        return "permission withdrawn"
    if topic not in held.topics:
        return "permission is for a different topic"
    if "ai_voice" not in held.channels:
        return "permission leaves out AI voice calls"
    if topic == "marketing" and person.region.startswith("US"):
        if not held.in_writing:
            return "US marketing requires permission in writing"
        if dnc_copy_date is None or (today - dnc_copy_date).days > DNC_COPY_MAX_DAYS:
            return "Do Not Call registry copy absent or out of date"
    return None


def pacing(past_calls: list, now: datetime):
    """Earliest moment our retry limits allow, with the limit that set it."""
    ready, limit = now, None
    if past_calls:
        rested = max(past_calls) + REST_BETWEEN_TRIES
        if rested > ready:
            ready, limit = rested, "last attempt was too recent"
    last_day = sorted(c for c in past_calls if now - c < ONE_DAY)
    if len(last_day) >= DAILY_LIMIT:
        # Enough of these calls must become a day old before we may add one.
        freed = last_day[-DAILY_LIMIT] + ONE_DAY
        if freed > ready:
            ready, limit = freed, "limit for one day reached"
    return ready, limit


def check_call(person, topic, now, do_not_call, dnc_copy_date: date | None = None,
               find_zone=ZoneInfo) -> Verdict:
    if now.tzinfo is None:
        raise ValueError("pass a time that includes its zone")

    if person.number in do_not_call:
        return refuse("on our do-not-call list")

    problem = permission_problem(person, topic, now.date(), dnc_copy_date)
    if problem:
        return refuse(problem)

    if not person.zone_name:
        return refuse("no time zone on record")
    try:
        zone = find_zone(person.zone_name)
    except (KeyError, ValueError):  # covers ZoneInfoNotFoundError, a kind of KeyError
        return refuse("time zone name is not valid")

    if len(person.past_calls) >= LIFETIME_LIMIT:
        return refuse("all attempts used")

    ready, limit = pacing(person.past_calls, now)
    slot = first_open_moment(ready.astimezone(zone), *permitted_hours(person.region))
    if slot > now:
        return Verdict("hold", limit or "too early or too late there", slot)
    return Verdict("dial", "clear")


def self_test() -> None:
    fake_zones = {"Atlantic side": timezone(timedelta(hours=-5)), "Pacific side": timezone(timedelta(hours=-8))}
    ours = "+15555550123"

    def someone(permission=None, **overrides):
        held = dict(number=ours, topics={"quote", "marketing"}, channels={"ai_voice"}, in_writing=True)
        held.update(permission or {})
        details = dict(number=ours, region="US-FL", zone_name="Atlantic side", permission=Permission(**held))
        details.update(overrides)
        return Person(**details)

    def utc(day, hour, minute=30):
        return datetime(2026, 12, day, hour, minute, tzinfo=timezone.utc)

    def verdict(person, topic="quote", hour=15, blocked=(), dnc_copy=date(2026, 12, 1)):
        return check_call(person, topic, utc(7, hour), set(blocked), dnc_copy, fake_zones.__getitem__)

    # Permission and suppression.
    assert verdict(someone()).outcome == "dial"
    assert verdict(someone(), blocked=[ours]).why == "on our do-not-call list"
    assert verdict(someone({"withdrawn": True})).why == "permission withdrawn"
    assert verdict(someone({"number": "+15555550199"})).outcome == "refuse"
    assert verdict(someone({"channels": {"sms"}})).outcome == "refuse"
    assert verdict(someone(), topic="survey").outcome == "refuse"

    # Extra conditions for selling in the US.
    assert verdict(someone(), "marketing").outcome == "dial"
    assert verdict(someone({"in_writing": False}), "marketing").outcome == "refuse"
    assert verdict(someone(), "marketing", dnc_copy=date(2026, 11, 1)).outcome == "refuse"

    # Time zones and hours.
    assert verdict(someone(zone_name=None)).why == "no time zone on record"
    assert verdict(someone(zone_name="Atlantis")).why == "time zone name is not valid"
    # On the Pacific side 15:30 UTC reads 07:30, so hold for 09:00 (17:00 UTC).
    sunrise = verdict(someone(region="US-CA", zone_name="Pacific side"))
    assert (sunrise.outcome, sunrise.not_before) == ("hold", utc(7, 17, 0))
    # On the Atlantic side 01:30 UTC is still 20:30 on the previous evening.
    assert verdict(someone(), hour=1).outcome == "hold"
    assert permitted_hours("US-FL") == (time(9), time(20))

    # Pacing.
    rung_recently = verdict(someone(past_calls=[utc(7, 14)]))
    assert (rung_recently.outcome, rung_recently.not_before) == ("hold", utc(7, 17))
    rung_twice = verdict(someone(past_calls=[utc(6, 16), utc(6, 20)]))
    assert (rung_twice.why, rung_twice.not_before) == ("limit for one day reached", utc(7, 16))
    assert verdict(someone(past_calls=[utc(d, 15) for d in (1, 2, 3, 4)])).why == "all attempts used"
    print("Dial guard: every check passed.")


if __name__ == "__main__":
    self_test()
