
# Part E: Care Agent with Tools and Memory

## 1. Tools
- Order details lookup
- Refund status check
- Delivery status check
- Support ticket creation

## 2. Agent Workflow
Perceive -> Reason -> Act -> Observe

## 3. Memory
ConversationMemory stores user and assistant messages.
The agent can reuse a previously provided order ID.

## 4. Error Handling
- Invalid order ID
- Missing order ID
- Unknown request

## 5. Testing
A scripted 12-turn conversation was executed.
Order lookup, refund, delivery, ticket creation and memory
reuse were tested successfully.

## 6. Limitation
Greeting and standalone order-ID messages currently return
an unknown-request response.
