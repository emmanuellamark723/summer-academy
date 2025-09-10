from freezegun import freeze_time
from datetime import datetime

# Freeze time to a specific moment
with freeze_time("2025-01-01 12:00:00"):
    print("Mocked Time:", datetime.now())

# Back to the real current time
print("Real Time:", datetime.now())
