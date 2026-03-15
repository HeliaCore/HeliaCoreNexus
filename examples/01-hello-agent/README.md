# Example 01: Hello Agent

The simplest HeliaCoreNexus agent — receives messages and responds with a greeting.

## Run

```bash
# Terminal 1: Start HeliaCoreNexus demo
heliacore demo

# Terminal 2: Start the agent
python agent.py

# Terminal 3: Register and test
heliacore register "Hello Agent" http://localhost:9000
curl -X POST http://localhost:8080/v1/gateway/send/Hello%20Agent \
  -H "Content-Type: application/json" \
  -d '{"message": "Hi there!"}'
```

## What you'll learn

- How to create a basic A2A-compatible agent
- How to register an agent with HeliaCoreNexus
- How to send messages through the Gateway
