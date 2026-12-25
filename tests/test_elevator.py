import random

from elevator_scheduler import ElevatorScheduler


class TestSingleDirectionSweep:
    def test_serves_requests_in_ascending_order_not_arrival_order(self):
        elevator = ElevatorScheduler(num_floors=10, start_floor=0)
        elevator.request(7)
        elevator.request(3)
        assert elevator.run() == [3, 7]


class TestLookReversal:
    def test_continues_in_the_initial_direction_before_reversing(self):
        """Starting at floor 5 with a request above (8) and one
        below (2), the elevator's first request sets its initial
        direction up - LOOK keeps it going up to serve 8 before
        ever reversing to pick up 2, rather than serving whichever
        request happens to be closer."""
        elevator = ElevatorScheduler(num_floors=10, start_floor=5)
        elevator.request(8)
        elevator.request(2)
        assert elevator.run() == [8, 2]

    def test_a_single_request_behind_the_start_floor_is_served_by_reversing(self):
        elevator = ElevatorScheduler(num_floors=10, start_floor=9)
        elevator.request(2)
        assert elevator.run() == [2]


class TestFullSimulation:
    def test_every_requested_floor_is_served_exactly_once_and_the_elevator_goes_idle(self):
        rng = random.Random(3)
        elevator = ElevatorScheduler(num_floors=20, start_floor=10)
        requests = rng.sample(range(20), 10)
        for floor in requests:
            elevator.request(floor)

        serviced = elevator.run()

        assert sorted(serviced) == sorted(requests)
        assert elevator.pending == set()
        assert elevator.direction == 0

    def test_requesting_an_out_of_range_floor_raises(self):
        import pytest

        elevator = ElevatorScheduler(num_floors=10)
        with pytest.raises(ValueError):
            elevator.request(100)
