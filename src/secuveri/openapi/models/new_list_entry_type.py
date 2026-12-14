from enum import Enum


class NewListEntryType(str, Enum):
    COUNTRY = "country"
    EMAIL = "email"
    INSTALLATION = "installation"
    IP = "ip"
    PHONE = "phone"
    VENDOR_DATA = "vendor_data"

    def __str__(self) -> str:
        return str(self.value)
