# Parking Lot: requirements (coach session, 2026-12-20)

Prompt: "Design a parking lot system."

## Questions asked and answers

| Question | Answer |
| --- | --- |
| What spot sizes are there, and which vehicles fit where? | Small, medium, large: bike, car, truck. A vehicle may use a bigger spot if its own size is full. |
| Is the spot assigned at entry, based on vehicle type? | Yes. The system picks the spot and gives a ticket. If nothing fits, entry is refused. |
| Is payment collected at entry or exit? | At exit, by hours parked. Rates differ by vehicle type, and the pricing rule may change later. |
| With several gates, how do we avoid giving two cars the same spot? | Assume several gates. A spot must never be given twice. |
| One floor or several? | Several. |

Out of scope: reservations, online payment, UI.

## What main() must prove

1. Build 1 level with 1 small and 1 medium spot.
2. Two cars enter: the first gets a ticket, the second is refused.
3. The first car leaves after 3 hours; print the fee.
4. The second car tries again and gets in.
5. Switch to flat pricing and print the new fee.

## Where I got stuck

-
