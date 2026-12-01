from prometheus_client import Counter, Histogram

EVENTS_PROCESSED = Counter(
    "narrator_events_processed_total",
    "Total number of match events narrated by the narrator-worker",
    ["event_type", "mode"],
)

XG_VALUE = Histogram(
    "narrator_xg_value",
    "Distribution of Expected Goals (xG) values for analysed shots",
    buckets=(0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 0.9, 1.0),
)

GEMINI_LATENCY = Histogram(
    "narrator_gemini_latency_seconds",
    "Latency of successful Google Gemini API calls in seconds",
    buckets=(0.25, 0.5, 1.0, 2.0, 3.5, 5.0, 10.0),
)

GEMINI_ERRORS = Counter(
    "narrator_gemini_errors_total",
    "Total number of failed Google Gemini API calls by reason",
    ["reason"],
)
