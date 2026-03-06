from enum import Enum
from pydantic import BaseModel, model_validator, Field, ValidationError
from datetime import datetime
from typing import Optional


class ContactType(Enum):
    RADIO = 'radio'
    VISUAL = 'visual'
    PHYSICAL = 'physical'
    TELEPATHIC = 'telepathic'


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime = Field(...)
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType = Field(...)
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1400)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def validator(self):
        if not self.contact_id.startswith('AC'):
            raise ValueError("Contact ID must start with \"AC\""
                             " (Alien Contact)")
        if (self.contact_type.value == ContactType.PHYSICAL.value
           and not self.is_verified):
            raise ValueError("Physical contact reports must be verified")
        if (self.contact_type == ContactType.TELEPATHIC
           and self.witness_count < 3):
            raise ValueError("Telepathic contact requires at least 3 "
                             "witnesses")
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError("Strong signals (> 7.0) should include "
                             "received messages")
        return self


def main():
    print("Alien Contact Log Validation")
    print("======================================")
    print("Valid contact report:")
    contact = AlienContact(
        contact_id="AC_2024_001",
        timestamp='2002-10-11T01:00:00',
        location='Area 51, Nevada',
        contact_type=ContactType.RADIO,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received='Greetings from Zeta Reticuli'
    )
    print("ID:", contact.contact_id)
    print("Type:", contact.contact_type.value)
    print("Location:", contact.location)
    print("Signal:", contact.signal_strength, end='/10\n')
    print("Duratioon:", contact.duration_minutes, 'minutes')
    print("Witnesses:", contact.witness_count)
    print("Message:", contact.message_received)
    try:
        print("\n======================================")
        contact = AlienContact(
            contact_id="AC_2024_001",
            timestamp='2002-10-11T01:00:00',
            location='Area 51, Nevada',
            contact_type=ContactType.PHYSICAL,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=2,
            message_received='Greetings from Zeta Retijculi',
            is_verfied=True
        )
    except ValidationError as e:
        print("Expected validation error:")
        for err in e.errors():
            print(f"{err.get('msg').split('Value error, ')[1]}")


if __name__ == "__main__":
    main()
