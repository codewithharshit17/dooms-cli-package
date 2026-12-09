"""Define pure smoke-particle updates and Rich rendering for the backdrop."""

from dataclasses import dataclass
import random
from typing import Sequence

from rich.text import Text

from .config import SMOKE_COLORS


@dataclass(frozen=True)
class Particle:
    """Represent one smoke particle in terminal-cell coordinates."""

    x: float
    y: float
    brightness: float
    drift: float


def _validate_size(width: int, height: int) -> None:
    if width < 1 or height < 1:
        raise ValueError("width and height must be positive")


def create_particles(
    width: int,
    height: int,
    density: float = 0.025,
    seed: int = 0,
) -> tuple[Particle, ...]:
    """Create a deterministic, low-density particle field for a terminal grid."""
    _validate_size(width, height)
    if density < 0:
        raise ValueError("density must be non-negative")

    generator = random.Random(seed)
    count = max(1, int(width * height * density))
    return tuple(
        Particle(
            x=generator.uniform(0, width - 1),
            y=generator.uniform(0, height - 1),
            brightness=generator.uniform(0.25, 0.85),
            drift=generator.uniform(-0.18, 0.18),
        )
        for _ in range(count)
    )


def update_particles(
    particles: Sequence[Particle],
    width: int,
    height: int,
    frame: int = 0,
) -> tuple[Particle, ...]:
    """Advance particles upward and respawn dim or escaped particles at the bottom."""
    _validate_size(width, height)
    updated = []
    for index, particle in enumerate(particles):
        x = (particle.x + particle.drift) % width
        y = particle.y - 0.18
        brightness = particle.brightness - 0.025
        if y < 0 or brightness <= 0:
            x = (index * 37 + frame * 13) % width
            y = float(height - 1)
            brightness = 0.35 + ((index * 17 + frame * 3) % 50) / 100
            drift = (((index * 11 + frame * 7) % 9) - 4) / 40
        else:
            drift = particle.drift
        updated.append(Particle(x=x, y=y, brightness=brightness, drift=drift))
    return tuple(updated)


def particle_grid(
    particles: Sequence[Particle],
    width: int,
    height: int,
) -> tuple[tuple[float, ...], ...]:
    """Rasterize particles into a height-by-width brightness grid."""
    _validate_size(width, height)
    rows = [[0.0 for _ in range(width)] for _ in range(height)]
    for particle in particles:
        column = min(width - 1, max(0, int(round(particle.x))))
        row = min(height - 1, max(0, int(round(particle.y))))
        rows[row][column] = max(rows[row][column], particle.brightness)
    return tuple(tuple(row) for row in rows)


def render_smoke(grid: tuple[tuple[float, ...], ...]) -> tuple[Text, ...]:
    """Render a brightness grid as subtly styled green Rich text rows."""
    rows = []
    for values in grid:
        row = Text()
        for brightness in values:
            if brightness < 0.2:
                character, style = " ", SMOKE_COLORS[0]
            elif brightness < 0.4:
                character, style = "·", f"dim {SMOKE_COLORS[1]}"
            elif brightness < 0.6:
                character, style = "░", SMOKE_COLORS[2]
            elif brightness < 0.8:
                character, style = "▒", SMOKE_COLORS[3]
            else:
                character, style = "▓", SMOKE_COLORS[4]
            row.append(character, style=style)
        rows.append(row)
    return tuple(rows)
