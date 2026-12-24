# expense-tracker-cli

Track daily expenses in taka from your terminal and see a monthly summary by category. Data is stored as JSON in your home folder.

```bash
python3 expenses.py add 500 food --note "Lunch"
python3 expenses.py add 120 transport
python3 expenses.py summary              # this month
python3 expenses.py summary --month 2026-12
```

## Tests

```bash
python3 -m unittest
```

## License

MIT © Al Rafi Nayan
