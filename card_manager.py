
import json
import random
from pathlib import Path


class CardManager:

    DIFFICULTIES = ("easy", "medium", "hard")

    def __init__(self):

        self.file_path = Path(__file__).parent / "prompts.json"

        self.prompts = self.load_prompts()

        self.used_prompts = set()

    def load_prompts(self):

        with open(self.file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def available_prompts(self, difficulty):

        return [
            prompt
            for prompt in self.prompts[difficulty]
            if prompt.casefold().strip() not in self.used_prompts
        ]

    def generate_card(self):

        card = {}

        for difficulty in self.DIFFICULTIES:

            available = self.available_prompts(difficulty)

            if not available:
                return None

            card[difficulty] = random.choice(available)

        for prompt in card.values():
            self.used_prompts.add(prompt.casefold().strip())

        return card

    def remaining_cards(self):

        return min(
            len(self.available_prompts(difficulty))
            for difficulty in self.DIFFICULTIES
        )

    def reset_history(self):

        self.used_prompts.clear()

    def get_stats(self):

        return {
            "total_prompts": sum(
                len(prompts) for prompts in self.prompts.values()
            ),
            "used_prompts": len(self.used_prompts),
            "remaining_cards": self.remaining_cards()
        }


# Standalone test
if __name__ == "__main__":

    manager = CardManager()

    print("=" * 45)
    print("IT'S CAMPING! - CARD MANAGER TEST")
    print("=" * 45)

    print("\nInitial statistics:")
    print(manager.get_stats())

    for i in range(3):

        card = manager.generate_card()

        print(f"\nCARD {i + 1}")
        print("-" * 45)

        for difficulty, prompt in card.items():
            print(f"{difficulty.upper():8} {prompt}")

    print("\nFinal statistics:")
    print(manager.get_stats())
