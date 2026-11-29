# Interviewer brief: vending-machine

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Sells products from slots; each slot has product, price, quantity
- Accepts coins and notes of fixed denominations; returns change
- Flow: select product -> insert money -> dispense -> return change; user can cancel and get a refund
- Admin can restock and collect cash
- One user at a time

## Core flows to implement
- insertMoney, selectProduct, dispense, cancel/refund
- Change calculation with available denominations
- Out-of-stock and insufficient-funds handling

## Expected entities
VendingMachine (context), State interface -> Idle/HasMoney/Dispensing/OutOfService, Inventory, Slot, Product, Coin/Note (enum class), ChangeCalculator

## What a strong design does
- State pattern: each state handles allowed actions; invalid actions rejected by the state
- Inventory separate from machine state (SRP)
- Change-making isolated (greedy works for standard denominations; mention when it doesn't)
- Money held as integer paise, not double

## Follow-ups (pick 1-3, hardest last)
- Add card/UPI payment (Strategy for payment)
- Machine can't make change - what happens?
- Add a maintenance mode state
- Discounts / combo offers

## Common pitfalls to watch for
- One big switch on a state enum in every method
- double for money
- Dispensing before verifying change can be returned
