"""KhetKavach: an agentic climate-risk shield for Indian farms."""

import os
import time

__version__ = "1.0.0"

# "Today" means today in India, also on servers that run on UTC. India has no daylight saving time.
if hasattr(time, "tzset"):  # Windows has no tzset
    os.environ["TZ"] = "IST-5:30"
    time.tzset()
