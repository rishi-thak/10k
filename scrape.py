from datamule import Portfolio

portfolio=Portfolio('filings')
portfolio.download_submissions(
    submission_type='10-K',
    ticker='TSLA',
    filing_date=("2000-01-01", "2026-05-04"))