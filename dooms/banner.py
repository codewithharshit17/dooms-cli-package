"""Generate the application's large DOOM banner with pyfiglet."""

import pyfiglet


def render_banner() -> str:
    """Return the DOOM banner rendered with pyfiglet's slant font."""
    return pyfiglet.figlet_format("DOOM", font="slant")
