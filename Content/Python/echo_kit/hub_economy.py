"""Hub economy — the FAR-scrip ledger (data, no `unreal` import).

The hub has never had money: every earlier quest pays story only.
Hub deepening 6 adds a small, honest ledger on top of that — nothing
else changes. FAR scrip is a paper chit the safe house honours; the
six new quests pay it, the older quests pay nothing (story only), and
what it buys is recovery and safe-house upkeep. No pay-to-win: no item
grants FAR trust, moves the timeline, or helps a trial. The validator
pins that every item's price is within what the quests actually pay
out, so a future sprint that reprices an item or adds a payout must
move the pin too. Data-level only — there is no shop UI; the laptop
builds one from this table when it is ready.
"""

# Quest id -> scrip paid on completion. Only the six hub-deepening-6
# quests pay; every other hub quest pays 0 (story only, stated here so
# the total is auditable, not implied).
PAYOUTS = {
    "Q_S0_UNDERTAKER": 40,
    "Q_S1A_CLOCKMAKER": 30,
    "Q_S2_CAPTAIN": 50,
    "Q_S3_APPRENTICE": 20,
    "Q_S4_ICEHOUSE": 35,
    "Q_S5_DAUGHTER": 25,
}

# What scrip buys. kind is "recovery" (heal / eat, used at the safe
# house) or "safehouse" (a one-time upgrade to the safe house). Nothing
# here is a weapon, a key, a trust grant, or a timeline move.
ITEMS = [
    {"id": "item_bandage", "name": "Bandage", "kind": "recovery",
     "price": 15,
     "effect": "Restore a little health at the safe house."},
    {"id": "item_painkillers", "name": "Painkillers", "kind": "recovery",
     "price": 25,
     "effect": "Restore health at the safe house; the medic keeps them behind the counter."},
    {"id": "item_canned_food", "name": "Canned food", "kind": "recovery",
     "price": 20,
     "effect": "A meal at the safe house; the cook stretches it further than it should go."},
    {"id": "item_extra_cot", "name": "Extra cot", "kind": "safehouse",
     "price": 80,
     "effect": "One more bed in the safe house; one more person sleeps inside tonight."},
    {"id": "item_blackout_curtains", "name": "Blackout curtains", "kind": "safehouse",
     "price": 60,
     "effect": "The safe house windows go dark; the patrol sees nothing from the street."},
    {"id": "item_radio_battery", "name": "Radio battery", "kind": "safehouse",
     "price": 120,
     "effect": "The safe house radio runs all night; the FAR paper is read aloud, once."},
]

# Words no item effect may contain: nothing here may promise trust, a
# timeline move, or power over a trial.
BANNED_WORDS = ("trust", "timeline", "trial", "ripple", "fixed point")


def total_payouts():
    """All scrip the hub quests ever pay out."""
    return sum(PAYOUTS.values())


def spent_scrip(purchases):
    """Scrip spent on the purchases in `purchases` (item id -> times
    bought): price x count per item. Unknown ids are ignored — a
    purchase of an item this build does not know cannot be priced —
    negative counts are clamped at 0 and non-integer counts are
    dropped, the same tolerant rules the C++ loader applies when it
    reads the field (EchoSaveLoader.cpp GetIntMap). This is the
    spend half of save_convert.derive_scrip (code sprint 43)."""
    prices = {i["id"]: i["price"] for i in ITEMS}
    total = 0
    for item_id, count in (purchases or {}).items():
        if item_id not in prices:
            continue
        if isinstance(count, bool) or not isinstance(count, (int, float)):
            continue
        total += prices[item_id] * max(0, int(count))
    return total


def max_item_price():
    """The most expensive thing scrip can buy."""
    return max(i["price"] for i in ITEMS)


def affordable(earned):
    """Items a player holding `earned` scrip can buy."""
    return [i for i in ITEMS if i["price"] <= earned]


def validate_economy():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    from . import quests as Q
    errors = []
    known = {q["id"] for q in Q.QUESTS}
    for qid, pay in PAYOUTS.items():
        if qid not in known:
            errors.append("payout names unknown quest %s" % qid)
        if pay <= 0:
            errors.append("payout for %s is %d, expected a positive amount" % (qid, pay))
    for item in ITEMS:
        if item["price"] <= 0:
            errors.append("item %s costs %d, expected a positive price" % (item["id"], item["price"]))
        if item["kind"] not in ("recovery", "safehouse"):
            errors.append("item %s has kind %r, expected recovery or safehouse"
                          % (item["id"], item["kind"]))
        if item["price"] > total_payouts():
            errors.append("item %s costs %d, more than the %d scrip the quests pay out"
                          % (item["id"], item["price"], total_payouts()))
        for word in BANNED_WORDS:
            if word in item["effect"].lower():
                errors.append("item %s promises %r — no pay-to-win" % (item["id"], word))
    ids = [i["id"] for i in ITEMS]
    if len(ids) != len(set(ids)):
        errors.append("duplicate item ids")
    return errors
