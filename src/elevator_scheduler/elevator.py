"""An elevator scheduler - built from scratch - implements the
LOOK algorithm: the elevator keeps moving in its current direction
as long as there's a pending request somewhere ahead of it in that
direction, only reverses once there genuinely isn't, and sits idle
once there are no requests left anywhere.

## Why LOOK, not simply visiting requests in the order they arrive

Serving requests in arrival order would send the elevator bouncing
all over the building - request floor 10, then floor 2, then floor
9 would mean three long trips instead of one smooth sweep. LOOK
instead picks up every request that's reachable along the
elevator's current direction before ever reversing, which is both
far more efficient and matches how real elevators actually behave:
nobody expects the elevator to pass their floor going up and then
backtrack down to get them before continuing up.

## Why LOOK reverses at the furthest *request*, not the top or
bottom floor

A simpler "elevator algorithm" sweeps all the way to the building's
top floor and back every time, even if nobody above floor 5 ever
asked for anything. LOOK is specifically the variant that reverses
as soon as there's no more pending request in the current
direction, rather than physically traveling to the end of the
shaft first - `_has_request_ahead` checks for this directly, which
is what makes LOOK meaningfully more efficient than the naive
"elevator algorithm" it's often confused with.

## Why the elevator becomes idle (direction 0) only when truly
empty of requests

Setting direction to 0 the moment no request is ahead (even if
one still exists behind) would strand the elevator instead of
having it reverse and go get that remaining request - `step` only
drops to idle once `pending` is completely empty, confirming there
is genuinely nothing left anywhere in the building for it to serve.
"""

from __future__ import annotations

__all__ = ["ElevatorScheduler"]


class ElevatorScheduler:
    def __init__(self, num_floors, start_floor=0):
        self.num_floors = num_floors
        self.current_floor = start_floor
        self.direction = 0
        self.pending = set()

    def request(self, floor):
        """Adds a request for the elevator to visit `floor`."""
        if not (0 <= floor < self.num_floors):
            raise ValueError("floor out of range")
        self.pending.add(floor)
        if self.direction == 0 and self.pending:
            self.direction = 1 if floor >= self.current_floor else -1

    def _has_request_ahead(self, direction):
        if direction > 0:
            return any(f > self.current_floor for f in self.pending)
        return any(f < self.current_floor for f in self.pending)

    def step(self):
        """Advances the elevator by one floor (or serves the
        current floor if it's a pending request), applying the LOOK
        rule for when to reverse direction. Returns the floor
        serviced this step, or `None` if nothing happened."""
        if self.current_floor in self.pending:
            self.pending.discard(self.current_floor)
            if not self.pending:
                self.direction = 0
            return self.current_floor

        if self.direction == 0:
            return None

        if not self._has_request_ahead(self.direction):
            if self._has_request_ahead(-self.direction):
                self.direction = -self.direction
            else:
                self.direction = 0
                return None

        self.current_floor += self.direction
        return None

    def run(self, max_steps=10_000):
        """Runs `step` until every pending request has been served,
        returning the ordered list of floors visited."""
        serviced = []
        for _ in range(max_steps):
            if not self.pending and self.direction == 0:
                break
            result = self.step()
            if result is not None:
                serviced.append(result)
        return serviced
