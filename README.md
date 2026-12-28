# Reserve Juggler

[![CI](https://github.com/deveshshuklaaa/reserve-juggler/actions/workflows/ci.yml/badge.svg)](https://github.com/deveshshuklaaa/reserve-juggler/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Reserve Juggler helps a bank or payments company decide how much cash to keep ready for customers, and how much to put to work earning interest.**

You don't need a finance or technical background to read this page. The [word list](#word-list) explains every special term.

![The Command Center, showing cash ready for customers, the recommended reserve, and how the money is split](docs/images/command-center.png)

## The problem, in everyday terms

You keep some money in your wallet and some in a fixed deposit.

- **Too much in the wallet:** you're safe, but that money earns nothing.
- **Too little in the wallet:** a surprise bill arrives, and you either break the deposit and pay a penalty, or borrow at a high rate.

A bank has the same problem with far more money, and it has to get it right every day. Customers deposit and withdraw every hour, and nobody knows exactly how much they'll want tomorrow.

## What Reserve Juggler does

1. **Looks back.** It studies past deposits and withdrawals, hour by hour.
2. **Looks ahead.** It estimates how much customers will take out tonight, using the same day of the week in recent weeks. In the sample data, for example, most of the money leaves on Fridays and Saturdays.
3. **Sets a safe amount.** It checks how wrong its past estimates were, then picks the reserve that balances lost interest against the cost of running short.
4. **Puts the rest to work.** Spare cash is lent out overnight to earn interest, and comes back the next morning.
5. **Explains itself.** Every decision is recorded with the reason for it.

### An example

A bank has ₹10 crore at 5 pm. Reserve Juggler estimates that customers could need up to ₹3 crore before morning. It keeps ₹3 crore ready and lends out ₹7 crore overnight. At 4% a year, that earns about ₹4,800 by 8 am. Tomorrow it does the sum again.

## Where the money can go

| Place | What it earns | The catch |
|---|---|---|
| **Cash** | Nothing | None. It's always available |
| **Overnight lending** | About 4% a year | Locked from 5 pm to 8 am. Ending it early costs 0.5% |
| **Government bonds** | Interest, but the price moves | Selling in a hurry costs 2% |
| **Shares** | Can rise or fall | Selling in an emergency costs 15% |

If cash still runs out, there's an **overdraft**: emergency borrowing at 12% a year, up to a limit you choose.

With its normal settings, Reserve Juggler uses only cash and overnight lending. It can track bonds and shares, but it doesn't buy them, because they're too costly to sell in a hurry.

## What you can do in the app

- **Upload CSV:** use your own hourly deposit and withdrawal history, or try the sample data.
- **Command Center:** see your cash, the recommended reserve and every decision so far.
- **Liquidity Shock Lab:** ask "what if?". For example, what happens if withdrawals suddenly triple?
- **Strategy Arena:** test Reserve Juggler against three simpler approaches on the same data. It also warns you if you didn't start with enough cash to pay everyone.

You choose the **opening cash** and the **overdraft limit**.

![The Liquidity Shock Lab, where you choose a problem and watch how the cash balance responds](docs/images/shock-lab.png)

## Does it work?

Yes, on the sample data. We tested all 52 weeks of the sample year. Each week started with ₹20 crore, which was enough to pay every customer whatever the approach.

| Approach | Extra money after all costs, whole year | Times it needed emergency borrowing |
|---|---|---|
| **All cash:** never invest | ₹0 | 0 |
| **Static:** always keep the same ₹5 lakh | ₹29.96 lakh | 2,708 |
| **Reactive:** keep enough for a repeat of yesterday's busiest hour | ₹31.24 lakh | 557 |
| **Reserve Juggler** | **₹32.66 lakh** | **304** |

- **It wins steadily.** It beat Reactive in 50 of the 52 weeks, including all 26 weeks from July to December. Those are the fairer test, because its settings were chosen using January to June.
- **The win is small.** It came to about ₹1.41 lakh over the year, or about ₹2,700 a week. Most of the money comes from investing spare cash at all. Choosing the amount well adds a little more, with fewer emergencies.
- **There isn't much left to gain.** Given perfect knowledge of the future, the same method would have earned only about ₹83,000 more.
- **It can't rescue a bank that starts too low on cash.** We repeated the test with ₹10 crore. Four weeks ran short, some customers had to wait, and those weeks wiped out the year's gains. Reserve Juggler still did better than Reactive in 49 of 52 weeks.

These figures come from one set of sample data with example interest rates. Your results will differ, so test it on your own data.

## What it can't do yet

- **It can't manage real money.** It isn't connected to any bank, and it moves only pretend balances.
- **It has no logins.** Don't put it on the public internet with private data.
- **It can't fix a shortage of money.** If customers take out more than you have and can borrow, no plan can pay everyone. The app tells you when that happens.
- **Its interest rates are examples**, not today's Indian market rates.

## Try it on your computer

### The quick way: preview with made-up data

This takes a few minutes and needs one free program.

1. Install **Node.js** (choose the "LTS" version) from [nodejs.org](https://nodejs.org).
2. On this GitHub page, click the green **Code** button, then **Download ZIP**. Unzip the file.
3. Open the unzipped folder, then open the `frontend` folder inside it.
4. Open a terminal in that folder. On Windows, click the address bar at the top of the window, type `cmd` and press Enter. On a Mac, right-click the folder and choose **New Terminal at Folder**.
5. Type this and press Enter. Wait until it finishes:

   ```bash
   npm ci
   ```

6. Then type this and press Enter:

   ```bash
   npm run dev
   ```

7. Open <http://localhost:3000/command-center> in your browser and click **Create simulation**. Press **Play** and watch.

To stop, go back to the terminal and press `Ctrl` and `C` together.

The label "Mock environment" at the top means you're in the preview. It uses made-up data and simplified rules, so its results differ from the full version's.

### The full version

This runs the real calculations, on the sample year of data or on your own file.

1. Install **Docker Desktop** from [docker.com](https://www.docker.com/products/docker-desktop/) and open it. Wait until it says it's running.
2. Download and unzip the project, as above. This time, open a terminal in the **main project folder**, not in `frontend`.
3. Type this and press Enter. The first time takes several minutes, because it downloads everything the app needs:

   ```bash
   docker compose up -d --build --wait
   ```

4. Open <http://localhost:3000/command-center> in your browser and click **Create simulation**. The label at the top now says "FastAPI mode".

To stop the app, run this in the same folder. Your data is kept for next time:

```bash
docker compose down
```

**If it says a port is "already allocated" or "already in use":** another program is using 3000, 5432 or 8000. Close that program, or ask a developer to [change the port](#run-it-without-docker).

## Word list

| Word | Meaning |
|---|---|
| **Lakh, crore** | 1 lakh = 1,00,000. 1 crore = 1,00,00,000, which is 100 lakh |
| **Reserve** | Cash kept ready so customers can always be paid |
| **Idle cash** | Cash that is sitting still and earning nothing |
| **Liquidity** | How quickly you can turn what you own into cash |
| **Overnight lending ("repo")** | Lending money in the evening and getting it back with interest the next morning |
| **Vault** | The preview's name for money that is locked away earning interest |
| **Sweep** | Moving spare cash into something that earns interest |
| **Overdraft** | Emergency borrowing when cash runs out |
| **Forecast** | An estimate of what will happen, based on the past |
| **Net benefit** | Interest earned, minus all costs and penalties |
| **CSV** | A simple spreadsheet file. Excel and Google Sheets can both save one |

---

## For developers

- **Status:** in development as a product. It began as a prototype at HackForge 2026.
- **Stack:** FastAPI, SQLAlchemy and PostgreSQL (`backend/`), a pure-Python decision engine (`treasury_intelligence/`), and React with Vite (`frontend/`).
- **Money:** whole paise in Indian rupees. Field names keep the older `_cents` and `_usd` suffixes. The sample figures are treated as rupees, not converted from dollars.
- **CSV uploads:** 16 hourly columns, including `deposits_inr`, `withdrawals_inr` and `net_flow_inr`. Files with `_usd` columns are rejected, because amounts are never converted. The app has a template to download.

### Run it without Docker

`docker compose up -d --build --wait` is the easiest way to run everything. On every start, the backend applies new migrations and loads the sample data. The web server passes `/api` on to the backend, so the browser needs only one address. All ports are open to your own computer only. To change them, copy `.env.example` to `.env` and edit `FRONTEND_PORT`, `BACKEND_PORT` or `POSTGRES_PORT`.

To work on the code, run the parts yourself. You need Python 3.10+, Node.js 20.19+ and PostgreSQL. This starts only the database:

```bash
docker compose up -d db
```

These commands are for macOS or Linux. For Windows PowerShell, see the [setup notes](docs/SUBMISSION_HOTFIX.md).

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r backend/requirements.txt
```

```bash
export PYTHONPATH=.:backend DATABASE_URL=postgresql://postgres:postgres@localhost:5432/reserve_juggler
```

Create the tables, load the sample data and start the backend:

```bash
python -m app.setup_database && python -m uvicorn app.main:app --app-dir backend --port 8000
```

In a second terminal, start the app, then open <http://localhost:3000>:

```bash
cd frontend && cp .env.example .env.local && npm ci && npm run dev
```

### Tests

```bash
cd frontend && npm test
```

The backend suite needs scikit-learn (`pip install scikit-learn`) and a database named `reserve_juggler_m2_test`. It creates its own temporary copy next to it and removes that copy afterwards:

```bash
BACKTEST_TEST_DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/reserve_juggler_m2_test python tests/backtesting/run_postgres_suite.py -q
```

### More detail

| Topic | Where |
|---|---|
| API contract | [`contracts/openapi.yaml`](contracts/openapi.yaml), or `/docs` on a running backend |
| Decision engine | [`docs/member1/ENGINE_CONTRACT.md`](docs/member1/ENGINE_CONTRACT.md) |
| Sample data | [`docs/organizer-data.md`](docs/organizer-data.md) |
| Uploading your own data | [`docs/CSV_IMPORT_WORKFLOW.md`](docs/CSV_IMPORT_WORKFLOW.md) |
| Frontend | [`frontend/README.md`](frontend/README.md) |
| Working on the code | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
