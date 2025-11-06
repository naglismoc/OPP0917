class NPC():
    def __init__(self, title="", level=0, hp=0, strength=0, attack=0, defense=0, range_attack=0, mage=0, mana=0, dexterity=0, agility=0, morale=0, is_static=False, aggro=False, has_quest=False, inventory=None, skins=None, has_shop=False, rigid_body=False):
        self.title = title
        self.level = level
        self.hp = hp
        self.strength = strength
        self.attack = attack
        self.defense = defense
        self.range_attack = range_attack
        self.mage = mage
        self.mana = mana
        self.dexterity = dexterity
        self.agility = agility
        self.morale = morale
        self.is_static = is_static
        self.aggro = aggro
        self.has_quest = has_quest
        self.inventory = inventory if inventory is not None else [] #ternary operator
        self.skins = skins if skins is not None else []
        self.has_shop = has_shop
        self.rigid_body = rigid_body

    def make_a_sound(self):
        print('beeep pop poop!')

    def print_info(self, arr) -> int:
        pass