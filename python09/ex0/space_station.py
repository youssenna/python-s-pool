from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional


# frozen=True atterbute will imutable
class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime = Field(...)
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(None, max_length=200)


def main():
    space_station = SpaceStation(station_id="ISS001",
                                 name='International Space Station',
                                 crew_size=6,
                                 power_level=85.5, oxygen_level=92.3,
                                 last_maintenance='0011-10-02T12:30:00',
                                 notes='Operational'
                                 )
    print("Space Station Data Validation")
    print("========================================")
    print("Valid station created:")
    print('ID:', space_station.station_id)
    print('Name:', space_station.name)
    print('Crew:', space_station.crew_size)
    print('Power:', space_station.power_level, end='%\n')
    print('Oxygen:', space_station.oxygen_level, end='%\n')
    print('Status:', space_station.notes)
    try:
        space_station = SpaceStation(station_id="ISS001",
                                     name='International Space Station',
                                     crew_size=21,
                                     power_level=85.5, oxygen_level=92.3,
                                     last_maintenance='0011-10-02T12:30:00',
                                     notes='Operational'
                                     )
        print(space_station.crew_size)
    except ValidationError as e:
        print("\n========================================")
        print("Expected validation error:")
        for err in e.errors():
            print(f"{err['msg']}")


if __name__ == "__main__":
    main()
