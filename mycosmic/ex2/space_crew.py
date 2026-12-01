from enum import Enum
from datetime import datetime
import pydantic


class Rank(Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(pydantic.BaseModel):
    member_id: str = pydantic.Field(min_length=3, max_length=10)
    name: str = pydantic.Field(min_length=2, max_length=50)
    rank: Rank
    age: int = pydantic.Field(ge=18, le=80)
    specialization: str = pydantic.Field(min_length=3, max_length=30)
    years_experience: int = pydantic.Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(pydantic.BaseModel):
    mission_id: str = pydantic.Field(min_length=5, max_length=15)
    mission_name: str = pydantic.Field(min_length=3, max_length=100)
    destination: str = pydantic.Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = pydantic.Field(ge=1, le=3650)
    crew: list[CrewMember] = pydantic.Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = pydantic.Field(ge=1.0, le=10000.0)

    @pydantic.model_validator(mode='after')
    def check_mission(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        if not any(
            m.rank in (Rank.commander, Rank.captain) for m in self.crew
        ):
            raise ValueError(
                "Mission must have at least one Commander or Captain"
                )
        if not all(m.is_active for m in self.crew):
            raise ValueError(
                "Must be all active"
            )
        if self.duration_days > 365:
            experienced = sum(1 for m in self.crew if m.years_experience >= 5)
            if experienced < len(self.crew) / 2:
                raise ValueError(
                    "Long missions need at least 50% "
                    "experienced crew (5+ years)"
                )
        return self


def main() -> None:
    mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date=datetime(2030, 1, 1),
        duration_days=900,
        budget_millions=2500.0,
        crew=[
            CrewMember(
                member_id="SC001", name="Sarah Connor", rank=Rank.commander,
                age=45, specialization="Mission Command", years_experience=20,
            ),
            CrewMember(
                member_id="JS002", name="John Smith", rank=Rank.lieutenant,
                age=35, specialization="Navigation", years_experience=10,
            ),
            CrewMember(
                member_id="AJ003", name="Alice Johnson", rank=Rank.officer,
                age=28, specialization="Engineering", years_experience=3,
            ),
        ],
    )
    print("Space Mission Crew Validation")
    print("=" * 40)
    print("Valid mission created:")
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    for m in mission.crew:
        print(f"- {m.name} ({m.rank.value}) - {m.specialization}")
    print()
    print("=" * 40)
    print("Expected validation error:")
    try:
        SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime(2030, 1, 1),
            duration_days=900,
            budget_millions=2500.0,
            crew=[
                CrewMember(
                    member_id="SC001", name="Sarah Connor",
                    rank=Rank.lieutenant,
                    age=45, specialization="Mission Command",
                    years_experience=20,
                ),
                CrewMember(
                    member_id="JS002", name="John Smith", rank=Rank.cadet,
                    age=35, specialization="Navigation", years_experience=10,
                ),
                CrewMember(
                    member_id="AJ003", name="Alice Johnson", rank=Rank.officer,
                    age=28, specialization="Engineering", years_experience=3,
                ),
            ],
        )
    except pydantic.ValidationError as e:
        print(e.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
