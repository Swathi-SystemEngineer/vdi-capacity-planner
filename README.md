# VDI Capacity Planner

A Python planning tool that analyzes fictional VDI pool demand, concurrency, and available desktops. It recommends capacity with configurable headroom and flags pools at risk.

## Run

```powershell
python plan_capacity.py sample_pools.csv --headroom 20
```

The report shows peak concurrency, current spare capacity, target desktops, and the number of desktops to add or remove. No VDI platform connection is required.
