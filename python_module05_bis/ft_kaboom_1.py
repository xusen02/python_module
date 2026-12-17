def main() -> None:
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")

    import alchemy.grimoire
    alchemy.grimoire.dark_spell_record('darksouls', 'frog, and abubaka')


if __name__ == "__main__":
    main()
