import os

CALL = (
    "ETH rises tomorrow to $1,518: a fully priced 25bp Fed hike "
    "triggers short-covering above $1,467; below $1,407, I am wrong."
)


def validate(call: str) -> None:
    # Gate guard: 1-240 UTF-8 characters, one committed direction,
    # one named catalyst, and one exact invalidation price.
    if not 1 <= len(call) <= 240:
        raise ValueError(f"call length {len(call)} outside 1..240")
    if call.count(".") != 1 or not call.endswith("."):
        raise ValueError("call must be a single sentence")
    for required in ("ETH rises tomorrow", "$1,518", "25bp Fed hike",
                     "$1,467", "below $1,407, I am wrong"):
        if required not in call:
            raise ValueError(f"call is missing required element: {required}")
    lowered = call.lower()
    for hedge in ("maybe", "might", "could go either", "on the other hand"):
        if hedge in lowered:
            raise ValueError(f"hedged wording is not allowed: {hedge}")
    # Internal consistency: target and trigger sit above the
    # invalidation level, matching the committed upward direction.
    target, trigger, invalidation = 1518, 1467, 1407
    if not target > trigger > invalidation:
        raise ValueError("price levels are inconsistent with direction")


def main() -> None:
    validate(CALL)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
