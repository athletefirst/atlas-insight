# State Machine Pattern

## Basic Example

```python
class StateMachine:
    def __init__(self):
        self.state = State.ONE

    def transition(self, event):
        if event == "eventA":
            self.state = State.TWO
        elif event == "eventB":
            self.state = State.THREE
        else:
            raise ValueError(f"Unknown event: {event}")

class State:
    ONE = 0
    TWO = 1
    THREE = 2

class StateMachineStateMachine(StateMachine):
    def transition(self, event):
        # Implement your own state transition logic here
        pass
        
```