# Interviewer brief: pub-sub

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Topics; publishers publish messages to a topic
- Multiple subscribers per topic; each gets every message
- Subscribers consume at their own pace (offset per subscriber)
- In-memory, multi-threaded
- At-least-once delivery is fine; retries optional

## Core flows to implement
- createTopic, publish(topic, msg)
- subscribe(topic, subscriber)
- Deliver messages to subscribers concurrently

## Expected entities
Broker/MessageQueue, Topic (message log), Message, Subscriber interface, Publisher, SubscriberWorker (thread + offset), Offset tracking

## What a strong design does
- Topic keeps an append-only vector of messages; each subscriber tracks its own offset
- Worker per subscriber waits on condition_variable for new messages
- Subscriber interface (ISP: just onMessage)
- Reset offset to replay

## Follow-ups (pick 1-3, hardest last)
- Consumer groups (each message to one member of the group)
- Retries + dead-letter queue
- Backpressure when a subscriber is slow
- Message retention / cleanup

## Common pitfalls to watch for
- Publisher thread calling every subscriber synchronously
- Busy-waiting instead of condition_variable
- One global lock for all topics
