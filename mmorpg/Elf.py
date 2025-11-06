from mmorpg.NPC import NPC


class Elf(NPC):
    def __init__(self, title="", level=0, hp=0, strength=0, attack=0, defense=0, range_attack=0, mage=0, mana=0, dexterity=0, agility=0, morale=0, is_static=False, aggro=False, has_quest=False, inventory=None, skins=None, has_shop=False, rigid_body=False,invisibility=0):
        super().__init__(title,level,hp,strength,attack,defense,range_attack,mage,mana,dexterity,agility,morale,
                         is_static,aggro,has_quest,inventory,skins,has_shop,rigid_body)
        self.invisibility = invisibility
    def make_a_sound(self): #overridinau metoda is tevines klases. uzkomentavus si metoda, elfas pypses.
        print("hsssssss!")