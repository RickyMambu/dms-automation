import os
from dataclasses import dataclass

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    dms_url: str
    dms_username: str
    dms_password: str


def get_settings() -> Settings:
    required_variables = [
        "DMS_URL",
        "DMS_USERNAME",
        "DMS_PASSWORD",
    ]

    missing_variables = [
        variable
        for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing_variables:
        raise RuntimeError(
            f"Missing environment variables: {', '.join(missing_variables)}"
        )

    return Settings(
        dms_url=os.environ["DMS_URL"].rstrip("/"),
        dms_username=os.environ["DMS_USERNAME"],
        dms_password=os.environ["DMS_PASSWORD"],
    )