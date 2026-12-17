from ex3 import FlameFactory, TransformCreatureFactory
from ex3.factories import CreatureFactory
from ex4 import (
    AggressiveStrategy,
    BattleStrategy,
    InvalidStrategyError,
    NormalStrategy,
)


def run_match(
    factory_a: CreatureFactory,
    strategy_a: BattleStrategy,
    factory_b: CreatureFactory,
    strategy_b: BattleStrategy,
) -> None:
    creature_a = factory_a.create_base()
    creature_b = factory_b.create_base()

    lines_a = strategy_a.act(creature_a)
    lines_b = strategy_b.act(creature_b)

    print("- Battle *")
    print(creature_a.describe())
    print("vs.")
    print(creature_b.describe())
    print("now fight!")

    for line in lines_a:
        print(line)
    for line in lines_b:
        print(line)


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory_a, strategy_a = opponents[i]
            factory_b, strategy_b = opponents[j]
            run_match(factory_a, strategy_a, factory_b, strategy_b)


def main() -> None:
    flame_factory = FlameFactory()
    transform_factory = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()

    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Shiftling+Aggressive) ]")
    try:
        battle([
            (flame_factory, normal),
            (transform_factory, aggressive),
        ])
    except InvalidStrategyError as err:
        print(f"Battle error, aborting tournament: {err}")

    print("Tournament 1 (error)")
    print("[ (Shiftling+Aggressive), (Flameling+Aggressive) ]")
    try:
        battle([
            (transform_factory, aggressive),
            (flame_factory, aggressive),
        ])
    except InvalidStrategyError as err:
        print(f"Battle error, aborting tournament: {err}")


if __name__ == "__main__":
    main()
