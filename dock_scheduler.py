"""Deterministic dock conflict detection and forward-only rescheduling."""
from dataclasses import dataclass
import csv
from pathlib import Path

@dataclass(frozen=True)
class Booking:
    carrier: str
    dock: str
    start: int
    end: int
    def __post_init__(self):
        if self.start < 0 or self.end <= self.start:
            raise ValueError("Invalid appointment")

def overlap(a: Booking, b: Booking) -> int:
    return max(0, min(a.end,b.end)-max(a.start,b.start)) if a.dock == b.dock else 0

def reschedule(bookings: list[Booking]) -> list[Booking]:
    end_by_dock = {}
    result = []
    for b in sorted(bookings, key=lambda item: (item.start,item.carrier)):
        start = max(b.start,end_by_dock.get(b.dock,0))
        new = Booking(b.carrier,b.dock,start,start+b.end-b.start)
        end_by_dock[b.dock] = new.end
        result.append(new)
    return result

def main():
    sample = [Booking("A","D1",480,540),Booking("B","D1",520,580),Booking("C","D2",520,560)]
    path = Path("reports/rescheduled.csv")
    path.parent.mkdir(exist_ok=True)
    with path.open("w",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["carrier","dock","start_min","end_min"])
        writer.writerows((b.carrier,b.dock,b.start,b.end) for b in reschedule(sample))
if __name__ == "__main__":
    main()
