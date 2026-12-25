# elevator-scheduler

An elevator scheduler - built entirely from scratch - implements
the LOOK algorithm: the elevator keeps moving in its current
direction as long as there's a pending request somewhere ahead in
that direction, only reverses once there genuinely isn't, and sits
idle once there are no requests left anywhere.

## Decisions worth knowing

- **LOOK, not arrival order, decides what to serve next**: serving
  requests in the order they arrive would send the elevator
  bouncing all over the building. LOOK picks up everything
  reachable along the current direction before ever reversing,
  matching how real elevators behave.
- **LOOK reverses at the furthest *request*, not the building's
  top or bottom floor**: a simpler "elevator algorithm" sweeps all
  the way to the end of the shaft every time, even with nothing to
  serve up there. `_has_request_ahead` checks directly for a
  pending request, not a physical floor limit, which is what makes
  LOOK meaningfully more efficient.
- **The elevator only goes idle once `pending` is completely
  empty**: dropping to idle the moment nothing is ahead (even with
  a request still behind) would strand the elevator instead of
  having it reverse to get that remaining request.

## Usage

```python
from elevator_scheduler import ElevatorScheduler

elevator = ElevatorScheduler(num_floors=15, start_floor=0)
elevator.request(12)
elevator.request(3)
serviced_order = elevator.run()
```

## Tests

`pytest` (5 tests) plus an end-to-end demo: a scattered morning-
rush request batch showing LOOK needs very few direction
reversals, and a check that the elevator never travels below its
start floor when every request is above it.

- `test_continues_in_the_initial_direction_before_reversing` is the
  strongest available correctness check for LOOK's defining
  behavior - it confirms the elevator keeps going toward a farther
  request in its current direction rather than naively serving
  whichever request happens to be geographically closer.

## Known limitations

- Doesn't distinguish hall calls (up/down buttons on a floor) from
  car calls (buttons inside the elevator) - all requests are
  treated as a single floor to visit, which is a simplification
  real elevator systems don't make.
- Models a single elevator; doesn't address the separate problem of
  assigning requests across multiple elevators serving one building.
