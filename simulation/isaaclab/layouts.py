"""Workpieces, fixtures and goal positions in the local table frame, in metres."""

from typing import NamedTuple

Vec = tuple[float, float, float]
ORANGE = (0.95, 0.24, 0.04)
BLUE = (0.03, 0.36, 0.85)
TEAL = (0.02, 0.68, 0.48)
STEEL = (0.22, 0.32, 0.42)
SAND = (0.85, 0.68, 0.42)
CUBE = (0.04, 0.04, 0.04)


class Box(NamedTuple):
    pos: Vec
    size: Vec = CUBE
    color: Vec = ORANGE
    collision: bool = True


class Layout(NamedTuple):
    gym_id: str
    objects: tuple[Box, ...]
    goals: tuple[Vec, ...]
    fixtures: tuple[Box, ...] = ()


def pad(x, y, color=TEAL, side=0.066):
    return Box((x, y, 0.0001), (side, side, 0.0002), color, False)


def frame(x, y, inner, wall, height, color):
    """Four solid walls leave the centre open."""
    d = (inner + wall) / 2
    for sign in (-1, 1):
        yield Box((x + sign * d, y, height / 2), (wall, inner + 2 * wall, height), color)
        yield Box((x, y + sign * d, height / 2), (inner, wall, height), color)


def bin_parts(x, y, color):
    yield pad(x, y, color, 0.094)
    yield from frame(x, y, 0.094, 0.005, 0.018, color)


# The drawer slides between two rails. The last box is the handle.
DRAWER = (
    Box((0, 0, -0.023), (0.126, 0.114, 0.006), SAND),
    Box((0, -0.054, 0.002), (0.126, 0.006, 0.044), SAND),
    Box((0, 0.054, 0.002), (0.126, 0.006, 0.044), SAND),
    Box((0.060, 0, 0.002), (0.006, 0.102, 0.044), SAND),
    Box((-0.060, 0, 0.002), (0.006, 0.102, 0.044), SAND),
    Box((-0.077, 0, 0.003), (0.030, 0.012, 0.012), STEEL),
    Box((-0.100, 0, 0.003), (0.020, 0.032, 0.034), ORANGE),
)
CABINET = (
    Box((0.327, 0.064, 0.030), (0.144, 0.010, 0.060), STEEL),
    Box((0.327, -0.064, 0.030), (0.144, 0.010, 0.060), STEEL),
    Box((0.394, 0, 0.030), (0.010, 0.118, 0.060), STEEL),
    Box((0.327, 0, 0.063), (0.144, 0.138, 0.006), STEEL),
)

TASKS = {
    "reach": Layout("Isaac-Reach-SO102-v0", (), ((0.125, -0.130, 0.048),)),
    "lift": Layout("Isaac-Lift-Cube-SO102-v0", (Box((0.17, -0.095, 0.02)),), ((0.17, -0.095, 0.072),)),
    "pick-place": Layout(
        "Isaac-Pick-Place-SO102-v0",
        (Box((0.150, -0.128, 0.02)),),
        ((0.16, 0.099, 0.02),),
        (pad(0.16, 0.099),),
    ),
    "stack": Layout(
        "Isaac-Stack-SO102-v0",
        (Box((0.128, 0.143, 0.02)), Box((0.156, -0.09, 0.02), CUBE, BLUE)),
        ((0.156, -0.09, 0.06),),
    ),
    "push": Layout(
        "Isaac-Push-SO102-v0",
        (Box((0.166, -0.044, 0.020)),),
        ((0.255, -0.044, 0.020),),
        (pad(0.255, -0.044),),
    ),
    "sort": Layout(
        "Isaac-Sort-SO102-v0",
        (Box((0.192, -0.047, 0.02)), Box((0.192, 0.047, 0.02), CUBE, BLUE)),
        ((0.099, -0.159, 0.02), (0.099, 0.159, 0.02)),
        (*bin_parts(0.099, -0.159, ORANGE), *bin_parts(0.099, 0.159, BLUE)),
    ),
    "insert": Layout(
        "Isaac-Insert-SO102-v0",
        (Box((0.137, -0.134, 0.03), (0.026, 0.026, 0.060)),),
        ((0.158, 0.089, 0.03),),
        tuple(frame(0.158, 0.089, 0.036, 0.021, 0.021, TEAL)),
    ),
    "open-drawer": Layout(
        "Isaac-Open-Drawer-SO102-v0", (Box((0.316, 0, 0.026)),), ((0.228, 0, 0.026),), CABINET
    ),
}
