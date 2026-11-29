# Interviewer brief: food-delivery

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Customers browse restaurants and menus, place orders
- Restaurant accepts/rejects; delivery partner assigned; live order status
- Payment online/COD
- Delivery partner assignment by proximity
- Ratings for restaurant and delivery partner

## Core flows to implement
- placeOrder(customer, restaurant, items)
- Order lifecycle (placed -> accepted -> preparing -> picked up -> delivered / cancelled)
- assignDeliveryPartner(order)

## Expected entities
Customer, Restaurant, Menu, MenuItem, Cart, Order, OrderItem, OrderStatus/State, DeliveryPartner, AssignmentStrategy, Payment strategy, NotificationService, Location

## What a strong design does
- Order state machine (State pattern or validated transitions)
- Partner assignment Strategy (nearest, least-loaded)
- Observer for status notifications to customer/restaurant/partner
- Clear service boundaries: OrderService, AssignmentService, PaymentService

## Follow-ups (pick 1-3, hardest last)
- Order from multiple restaurants
- Surge pricing for delivery fee
- Partner rejects - reassign
- Scheduled orders

## Common pitfalls to watch for
- Order class doing payment, assignment and notification
- Status as a string with no transition rules
- Scope creep - spending 20 min on search/ranking
