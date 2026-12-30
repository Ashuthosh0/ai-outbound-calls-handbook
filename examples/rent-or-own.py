"""How many monthly minutes make your own voice stack cheaper than a hosted one?

Every input is an assumption you supply. Stick to a single currency.

    python rent-or-own.py --rent 0.11 --own 0.05 --fixed 6000 --build 25000 --months 12
"""
import argparse

VOLUMES = (10_000, 50_000, 100_000, 200_000)


def tipping_point(hosted_rate: float, own_rate: float, monthly_overhead: float,
                  build_cost: float = 0, payback_months: int = 12):
    """Monthly minutes at which both routes cost the same, or None if they never do."""
    gain_per_minute = hosted_rate - own_rate
    if gain_per_minute <= 0:
        return None
    return (monthly_overhead + build_cost / payback_months) / gain_per_minute


def self_check() -> None:
    assert round(tipping_point(0.11, 0.05, 6000)) == 100_000
    assert tipping_point(0.05, 0.05, 6000) is None


def read_inputs():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--rent", type=float, default=0.11, help="everything the hosted route costs for one minute")
    parser.add_argument("--own", type=float, default=0.05, help="what one minute costs on your own stack")
    parser.add_argument("--fixed", type=float, default=6000, help="engineers, on-call cover and tools, each month")
    parser.add_argument("--build", type=float, default=0, help="what you pay once to build it")
    parser.add_argument("--months", type=int, default=12, help="how many months should repay the build")
    return parser.parse_args()


def main() -> None:
    given = read_inputs()
    before_build = tipping_point(given.rent, given.own, given.fixed)
    if before_build is None:
        print("Your own stack is no cheaper per minute here, so it can never catch up.")
        return
    with_build = tipping_point(given.rent, given.own, given.fixed, given.build, given.months)
    print("Monthly minutes needed before owning is cheaper")
    print(f"  ignoring the build cost: {before_build:>10,.0f}")
    print(f"  repaying the build cost: {with_build:>10,.0f}")
    print(f"\n{'Volume':>10}{'Hosted':>12}{'Self-run':>12}")
    for volume in VOLUMES:
        print(f"{volume:>10,}{volume * given.rent:>12,.0f}{given.fixed + volume * given.own:>12,.0f}")


if __name__ == "__main__":
    self_check()
    main()
