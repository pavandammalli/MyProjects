import logging

from backend import db_helper

logger = logging.getLogger(__name__)

def test_expenses_for_date_aug_15():
    expenses = db_helper.fetch_expenses_for_date("2024-08-15")
    assert len(expenses) == 1
    assert expenses[0]['category'] == 'Shopping'

def test_expenses_for_date_invalid():
    logger.info("Starting test_expenses_for_date_invalid")
    expenses = db_helper.fetch_expenses_for_date("9999-08-15")
    logger.info("Fetched %d expenses for date %s", len(expenses), "9999-08-15")
    assert len(expenses) == 0
    logger.info("Completed test_expenses_for_date_invalid successfully")

def test_get_expenses_summary():
    logger.info("Starting test_expenses_summary")
    expenses_summary = db_helper.fetch_expenses_summary("2024-08-02",  "2024-08-06")
    assert len(expenses_summary) > 1
    logger.info("Completed test_get_expenses_summary successfully")