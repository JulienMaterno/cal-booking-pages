import os

from dotenv import load_dotenv

load_dotenv(override=True)


def _first_name(full: str) -> str:
    """Best-effort first name from a full name."""
    return full.split()[0] if full and full.split() else full


class Config:
    # ── Database ──────────────────────────────────────────────────
    # PostgreSQL connection string (Supabase, Neon, plain Postgres, etc.).
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")

    # ── Admin auth ────────────────────────────────────────────────
    BOOKING_API_KEY: str = os.getenv("BOOKING_API_KEY", "")
    ADMIN_PASSWORD: str = os.getenv("ADMIN_PASSWORD", "")

    # ── Who this booking page belongs to ──────────────────────────
    # Shown on the page ("Name & <you>"), OG images, and calendar titles.
    OWNER_NAME: str = os.getenv("OWNER_NAME", "Your Name")
    OWNER_FIRST_NAME: str = os.getenv("OWNER_FIRST_NAME") or _first_name(
        os.getenv("OWNER_NAME", "Your Name")
    )
    # Avatar file living in static/ (swap in your own headshot).
    OWNER_AVATAR: str = os.getenv("OWNER_AVATAR", "avatar.webp")

    # ── Cal.com ───────────────────────────────────────────────────
    CAL_API_KEY: str = os.getenv("CAL_API_KEY", "")
    CAL_API_BASE: str = "https://api.cal.com/v2"
    # Your Cal.com username (the part before the slash in cal.com/<username>).
    CAL_USERNAME: str = os.getenv("CAL_USERNAME", "your-cal-username")
    CAL_LINK: str = os.getenv(
        "CAL_LINK", f"{os.getenv('CAL_USERNAME', 'your-cal-username')}/discovery-call"
    )

    # Default event type (used when an invite has no meeting_type).
    CAL_EVENT_SLUG: str = os.getenv("CAL_DISCOVERY_SLUG", "discovery-call")
    CAL_EVENT_TYPE_ID: int = int(os.getenv("CAL_DISCOVERY_EVENT_ID", "0"))

    # ── Public base URL (where this service is reachable) ─────────
    BASE_URL: str = os.getenv("BASE_URL", "http://localhost:8080")
    PORT: int = int(os.getenv("PORT", "8080"))

    # IANA timezone of your Cal.com availability schedule. Used as the default
    # when fetching slots server-side. If you travel and change your Cal.com
    # schedule timezone, update this env var to match (keeps the server-side
    # slot prefetch cache aligned with what Cal.com returns).
    SCHEDULE_TIMEZONE: str = os.getenv("SCHEDULE_TIMEZONE", "Europe/Berlin")

    # ── Meeting type → Cal.com event type mapping ─────────────────
    # Each meeting type maps to a Cal.com event type. Set the event type IDs
    # and slugs to match the event types you created in Cal.com. The "none"
    # entry is the unlabeled generic call (reuses the coffee-chat event type).
    MEETING_TYPES: dict = {
        "discovery_call": {
            "event_type_id": int(os.getenv("CAL_DISCOVERY_EVENT_ID", "0")),
            "slug": os.getenv("CAL_DISCOVERY_SLUG", "discovery-call"),
            "label": "Discovery Call",
            "duration": 20,
        },
        "coffee_chat": {
            "event_type_id": int(os.getenv("CAL_COFFEE_EVENT_ID", "0")),
            "slug": os.getenv("CAL_COFFEE_SLUG", "coffee-chat"),
            "label": "Coffee Chat",
            "duration": 30,
        },
        "deep_dive": {
            "event_type_id": int(os.getenv("CAL_DEEPDIVE_EVENT_ID", "0")),
            "slug": os.getenv("CAL_DEEPDIVE_SLUG", "deep-dive"),
            "label": "Deep Dive",
            "duration": 60,
        },
        "none": {
            "event_type_id": int(os.getenv("CAL_COFFEE_EVENT_ID", "0")),
            "slug": os.getenv("CAL_COFFEE_SLUG", "coffee-chat"),
            "label": "",
            "duration": 30,
        },
    }
    DEFAULT_MEETING_TYPE: str = "discovery_call"


config = Config()
