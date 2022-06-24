# Architecture Notes

NightlySpark is split into three concern layers:

1. **Domain** – the `nightlyspark` package holds the express models for entries and planners that feed the rest of the app.
2. **Interface** – lightweight CLI helpers live in `scripts/`; they keep the logging loop readable and free of persistent storage decisions.
3. **Notes & plans** – `docs/` contains reminders, backlog items, and dependency musing so the project feels alive when I revisit it.

Each change should target one layer at a time. The entry planner and mood logic have to be easy to reason about since the rest of the tools just rely on the objects defined here.
