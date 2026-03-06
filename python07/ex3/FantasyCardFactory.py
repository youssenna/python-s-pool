from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.main import Rarity
from ex0.Card import Card
from .CardFactory import CardFactory
from random import choice
from typing import Dict, List


class FantasyCardFactory(CardFactory):
    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        if isinstance(name_or_power, str):
            if name_or_power == "dragon":
                return CreatureCard("Fire Dragon", 5, Rarity.COMMON.value, 7,
                                    12)
            if name_or_power == "goblin":
                return CreatureCard("Goblin Warrior", 2, Rarity.COMMON.value,
                                    7, 12)
            else:
                return CreatureCard(name_or_power, 2, Rarity.COMMON.value,
                                    7, 12)
        elif isinstance(name_or_power, int):
            return CreatureCard("Perfect creature", name_or_power,
                                Rarity.COMMON.value, 7, 12)
        elif name_or_power is None:
            return CreatureCard("Default creature", 5, Rarity.COMMON.value,
                                7, 12)
        else:
            raise ValueError("Invalid data for create_creature try "
                             "[dragon] or [goblin] or int or empty data")

    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        if isinstance(name_or_power, str):
            if name_or_power == "fireball":
                return SpellCard("Lightning Bolt", 3, Rarity.COMMON.value,
                                 "damage")
            else:
                return SpellCard(name_or_power, 3, Rarity.COMMON.value,
                                 "damage")
        elif isinstance(name_or_power, int):
            return SpellCard("Perfect Spell", name_or_power,
                             Rarity.COMMON.value,
                             "damage")
        elif name_or_power is None:
            return SpellCard("Default Spell", 6, Rarity.COMMON.value,
                             "damage")
        else:
            raise ValueError("Invalid data for create_creature try "
                             "[fireball] or int or empty data")

    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        if isinstance(name_or_power, str):
            if name_or_power == "mana_ring":
                return ArtifactCard("Mana Crystal", 3, Rarity.COMMON.value, 7,
                                    'Permanent: +1 mana per turn')
            else:
                return ArtifactCard(name_or_power, 3, Rarity.COMMON.value, 7,
                                    'Permanent: +1 mana per turn')
        elif isinstance(name_or_power, int):
            return ArtifactCard("Perfect Artifact", name_or_power,
                                Rarity.COMMON.value, 7,
                                'Permanent: +1 mana per turn')
        elif name_or_power is None:
            return ArtifactCard("Default Artifact", 3, Rarity.COMMON.value,
                                7, 'Permanent: +1 mana per turn')
        else:
            raise ValueError("Invalid data for create_creature try "
                             "[mana_ring] or int or empty data")

    def create_themed_deck(self, size: int) -> Dict[str, List[Card]]:
        deck = []
        for _ in range(size):
            obj_type = choice(["creature", "spell", "artifact"])
            if obj_type == "creature":
                name = choice(["dragon", "goblin"])
                deck.append(self.create_creature(name))
            elif obj_type == "spell":
                deck.append(self.create_spell("fireball"))
            elif obj_type == "artifact":
                deck.append(self.create_artifact("mana_ring"))

        return {
            'deck': deck
        }

    def get_supported_types(self) -> dict:
        return {
            'creatures': ['dragon', 'goblin'],
            'spells': ['fireball'],
            'artifacts': ['mana_ring']
        }
