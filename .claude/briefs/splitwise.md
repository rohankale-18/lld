# Interviewer brief: splitwise

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Users and groups
- Expense paid by one (or more) users, split equally, by exact amounts, or by percentage
- Show balances: who owes whom
- Simplify debts in a group is a bonus
- No real payments; settle-up records a payment

## Core flows to implement
- addExpense(paidBy, amount, splitType, participants, splitDetails)
- Validate splits sum to total
- getBalances(user)

## Expected entities
User, Group, Expense, Split (abstract) -> EqualSplit/ExactSplit/PercentSplit, SplitStrategy/validator, BalanceSheet, ExpenseService

## What a strong design does
- Split types via Strategy or polymorphic Split with validate() - OCP for new split types
- Balances kept as a net map user->(user->amount)
- Money as integer paise; equal-split remainder assigned deterministically
- ExpenseFactory/SplitFactory from split type

## Follow-ups (pick 1-3, hardest last)
- Add 'split by shares' (ratio)
- Simplify debts (min cash flow, greedy on net balances)
- Multiple payers for one expense
- Multi-currency

## Common pitfalls to watch for
- switch on split type in ExpenseService
- double for money and rounding drift
- Recomputing balances by scanning all expenses each time without noting it
