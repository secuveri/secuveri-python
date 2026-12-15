from enum import Enum


class AmlScreeningHitsItemPepRelationRelation(str, Enum):
    ASSOCIATE = "associate"
    CHILD = "child"
    PARENT = "parent"
    PARTNER = "partner"
    SIBLING = "sibling"
    SPOUSE = "spouse"

    def __str__(self) -> str:
        return str(self.value)
