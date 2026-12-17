from ex3 import FlameFactory, TransformCreatureFactory


def demonstrate_factory(factory):
    base = factory.create_base()
    evolved = factory.create_evolved()

    print(base.describe())
    print(base.attack())

    print(evolved.describe())
    print(evolved.attack())


def battle(factory1, factory2):
    creature1 = factory1.create_base()
    creature2 = factory2.create_base()

    print(f"{creature1.name} vs {creature2.name}")

    print(creature1.attack())
    print(creature2.attack())


if __name__ == "__main__":
    flame_factory = FlameFactory()
    transform_factory = TransformCreatureFactory()

    demonstrate_factory(flame_factory)
    print()

    demonstrate_factory(transform_factory)
    print()

    battle(flame_factory, transform_factory)
