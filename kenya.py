"""A small command-line explorer for facts about Kenya."""

FACTS = [
    "Nairobi is the capital and largest city of Kenya.",
    "Mount Kenya is the second-highest mountain in Africa.",
    "Kenya's coastline meets the Indian Ocean.",
    "Kiswahili and English are Kenya's official languages.",
]


def main():
    print("Karibu Kenya! Here are a few facts about the country:\n")
    for number, fact in enumerate(FACTS, start=1):
        print(f"{number}. {fact}")


if __name__ == "__main__":
    main()
