import time_machine
from datetime import datetime

# Travel to a specific date and time
with time_machine.travel("2025-01-01 12:00:00", tick=False):
    # The current time is now mocked
    print("Mocked Time:", datetime.now())

# Back to the real current time
print("Real Time:", datetime.now())
