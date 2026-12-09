"""Test smoke-field sizing and particle bounds without requiring a terminal."""

from dooms.smoke import create_particles, particle_grid, update_particles


def test_grid_has_expected_terminal_size() -> None:
    width, height = 24, 8
    particles = create_particles(width, height)
    grid = particle_grid(particles, width, height)
    assert len(grid) == height
    assert all(len(row) == width for row in grid)


def test_updated_particles_stay_within_grid_bounds() -> None:
    width, height = 24, 8
    particles = create_particles(width, height, density=0.2)
    for frame in range(20):
        particles = update_particles(particles, width, height, frame)
        assert all(0 <= particle.x < width for particle in particles)
        assert all(0 <= particle.y < height for particle in particles)
