from ex3 import TransformCreatureFactory


def exercise_transformation(creature):
    print(creature.describe())

    print(creature.attack())

    print(creature.transform())

    print(creature.attack())

    print(creature.revert())


if __name__ == "__main__":
    factory = TransformCreatureFactory()

    base = factory.create_base()
    evolved = factory.create_evolved()

    exercise_transformation(base)

    print()

    exercise_transformation(evolved)
