# Interviewer brief: logger

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Levels DEBUG, INFO, WARN, ERROR, FATAL; configurable minimum level
- Multiple outputs (sinks): console, file; later remote
- Each sink can have its own level and format
- Used from many threads
- Message format includes timestamp, level, thread id, message

## Core flows to implement
- log(level, message) public API
- Configure sinks and levels
- Thread-safe writes to sinks

## Expected entities
Logger, LogLevel (enum class), LogMessage, Sink/Appender interface -> ConsoleSink/FileSink, Formatter interface, LoggerConfig, (optional) handler chain

## What a strong design does
- Sink and Formatter as interfaces (OCP/DIP)
- Level filtering either via Chain of Responsibility or per-sink threshold - justify the choice
- Discuss Singleton honestly: convenient global access vs testability; inject where possible
- Thread safety: mutex per sink or async queue with a worker thread

## Follow-ups (pick 1-3, hardest last)
- Add async logging without blocking callers
- Log rotation for file sink
- Add a remote/HTTP sink
- Per-module log levels

## Common pitfalls to watch for
- Singleton with no discussion of trade-offs
- Single mutex around formatting + I/O for all sinks
- switch on output type
