# Train API Project

## Features
- Trains between stations (From/To input)
- Train schedule
- Live train status (placeholder)
- Seat availability (placeholder)
- PNR check (placeholder)

## Deployment
1. Upload repo to GitHub
2. Vercel → New Project → Select repo
3. Framework: Other → Deploy
4. Use endpoints:
   - /trains-between?from=NDLS&to=BCT
   - /train-schedule?number=12345
   - /live-status?number=12345&date=DD-MM-YYYY
   - /seat-availability?number=12345&from=NDLS&to=BCT&date=DD-MM-YYYY
   - /pnr-status?pnr=1234567890
