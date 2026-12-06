Hi team,

Quick update on the migration. This release is a big step for the platform.

We moved 3 of the 5 services on 2 December. The last two (billing and search) move on 9 December. Please run this before Friday:

```bash
# delve into the logs and leverage the seamless tapestry of metrics
./migrate.sh --service billing --dry-run
```

Let me know if you have any questions.

Best,
Dana
