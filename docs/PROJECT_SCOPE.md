# MarketPulse — Project Scope

## 1. Project information

- Course: Python, Git and Linux
- School: ESILV — Financial Engineering
- Team: IF5-T05
- Date: December 22, 2026
- Status: Initial specification — pending instructor approval
- Repository: https://github.com/Th1b00/esilv-marketpulse-if5-t05

## 2. Team members

| Member | GitHub username | Main responsibility |
|---|---|---|
| Thibault Michel | @Th1b00 | Project scope and financial analytics |
| Yanis Messas | @Yanismss | Infrastructure, CI and reproducibility |
| Nassim Slaouti | @Nassim27272727 | Data acquisition and processing |
| Khelil Mehiri | @khelilmehiri | Dashboard and application integration |

Each team member will act as Manager, Developer and Reviewer throughout
the project.

## 3. Project objective

MarketPulse is a Python application designed to analyze and compare
the historical stock market performance of two financial instruments
against a common benchmark.

The application will retrieve market data, process and align historical
observations, calculate financial indicators and display the results
through an interactive Dash dashboard.

The target audience includes finance students and analysts interested
in comparative market performance.

## 4. Selected financial instruments

| Instrument | Ticker | Exchange | Sector |
|---|---|---|---|
| BlackRock Inc. | BLK | NYSE | Financials |
| Blackstone Inc. | BX | NYSE | Financials |
| S&P 500 | ^GSPC | US equity index | Benchmark |

### Justification

BlackRock and Blackstone are two major financial companies operating
in the asset management industry. Both are constituents of the S&P 500.

BlackRock is particularly associated with traditional asset management,
index funds and exchange-traded funds (ETFs).

Blackstone primarily focuses on alternative investments, including
private equity, real estate and private credit.

Comparing these companies provides an opportunity to study how two
different asset management business models perform relative to the
broader US equity market.

Apple (AAPL) is excluded in accordance with the project requirements.

Instructor approval: Pending.

## 5. Financial research question

How do BlackRock and Blackstone perform relative to the S&P 500 over
a common historical period, and what differences can be observed
between their respective stock market performances?

## 6. Market data specification

- Data provider: Yahoo Finance through the yfinance library.
- Historical period: One year.
- Frequency: Daily (1d).
- Currency: USD for equities; index points for the S&P 500.
- Price field: Closing price adjusted for stock splits.
- Benchmark: S&P 500 price index.
- Data mode: Yahoo Finance or clearly identified sample data.

The price series will exclude dividend reinvestment to ensure
consistency with the S&P 500 price index.

All three series must cover the same historical window and be aligned
on common trading dates.

Incomplete intraday observations will be excluded.

The actual start date, end date and source will be displayed.

## 7. Data processing

The data pipeline will:

1. Retrieve the historical market data.
2. Convert observations into a standardized format.
3. Sort observations chronologically.
4. Remove duplicate records.
5. Check prices for invalid or missing values.
6. Align the three series on common dates.
7. Validate the resulting dataset.

The standardized dataset will contain the following columns:

- instrument_a
- instrument_b
- benchmark

The index will contain the observation dates.

Missing prices will not be artificially interpolated.

If the remote provider is unavailable, the application may use
a clearly identified fictional sample dataset.

## 8. Financial indicators

The following indicators will be implemented.

### Daily return

r(t) = P(t) / P(t-1) - 1

### Cumulative performance

R(t) = P(t) / P(0) - 1

### Base-100 normalization

B(t) = 100 * P(t) / P(0)

### Relative performance

Relative performance of BlackRock:

100 * (R_BLK - R_SP500)

Relative performance of Blackstone:

100 * (R_BX - R_SP500)

Relative performance will be expressed in percentage points.

All calculations will use the same set of trading dates and
the same selected historical period.

## 9. Dashboard requirements

The Dash application will include:

- Identification of the two stocks and benchmark.
- Selected historical period and frequency.
- Identification of the data source.
- An interactive comparative base-100 chart.
- Performance indicators for the three financial series.
- Relative performance against the benchmark.
- A period selection control.
- Clear error messages when data is unavailable.

Changing the selected period will update both the chart and the
financial indicators.

## 10. Technical stack

- Python 3.12
- pandas
- yfinance
- Dash
- Plotly
- Git and GitHub
- GitHub Actions
- pytest
- Ruff
- Linux / GitHub Codespaces

## 11. Project architecture

    esilv-marketpulse-if5-t05/
    |-- .github/
    |   `-- workflows/
    |       `-- ci.yml
    |-- data/
    |   `-- sample_prices.csv
    |-- docs/
    |   `-- PROJECT_SCOPE.md
    |-- src/
    |   |-- data/
    |   |   |-- loader.py
    |   |   `-- clean.py
    |   |-- analytics/
    |   |   `-- performance.py
    |   `-- app/
    |       |-- main.py
    |       `-- components.py
    |-- tests/
    |-- scripts/
    |   `-- run.sh
    |-- requirements.txt
    |-- .gitignore
    `-- README.md

## 12. GitHub collaboration

All development tasks will be managed through GitHub Issues.

Each Issue must identify:

- A Manager responsible for task coordination.
- A Developer responsible for implementation.
- A Reviewer responsible for code review.
- Clear acceptance criteria.

The development workflow is:

Issue -> Feature branch -> Commits -> Pull Request ->
Code review -> CI checks -> Merge

Feature branches must be created from an up-to-date main branch.

Pull Requests must reference the corresponding Issue.

The Developer and Reviewer must be different team members.
No feature may be merged into main without the required review
and successful automated checks.

Project progress will be tracked using the following statuses:

- Todo
- In Progress
- In Review
- Done

## 13. Project backlog

The complete backlog is available at:

https://github.com/Th1b00/esilv-marketpulse-if5-t05/issues

The project contains 16 Issues covering:

- Project specification.
- Repository initialization.
- Continuous integration.
- Data acquisition and processing.
- Financial analytics.
- Dashboard development.
- Application integration.
- Documentation and final release.

Each team member is assigned four responsibilities as Manager,
four as Developer and four as Reviewer.

## 14. Testing and continuous integration

GitHub Actions will automatically execute checks on each
Pull Request using a Linux environment.

The required commands are:

    ruff check .
    ruff format --check .
    pytest -q

Unit tests will use deterministic local datasets rather than
depending on external market data providers.

Tests will cover data cleaning, missing observations,
financial returns, cumulative performance, base-100
normalization and relative performance.

## 15. Planned installation and launch procedure

The application will be reproducible from a clean repository clone.

Planned Linux commands:

    git clone https://github.com/Th1b00/esilv-marketpulse-if5-t05.git
    cd esilv-marketpulse-if5-t05
    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m src.app.main

A dedicated launch script will also be provided:

    bash scripts/run.sh

These commands will be validated and finalized during development.

## 16. Project limitations

- Historical performance does not predict future returns.
- Yahoo Finance availability is not guaranteed.
- The analysis is limited to two financial instruments.
- Dividends and transaction costs are excluded.
- Sample data will never be presented as live market data.
- The application provides descriptive financial analysis rather
  than investment recommendations.

Real-time trading and external deployment are outside the
scope of the project.

## 17. Final acceptance criteria

The project will be considered complete when:

- The three financial series are successfully processed.
- Financial indicators are correctly calculated.
- The dashboard provides an interactive comparison.
- Automated tests and code quality checks pass.
- All required Issues are completed and reviewed.
- The application runs from a clean environment.
- Individual team contributions are traceable on GitHub.
- The README documents installation, usage and limitations.
- The final project version is identified as v1.0.0.