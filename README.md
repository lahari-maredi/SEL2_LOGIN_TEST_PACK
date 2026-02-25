# Login Test Pack – Pytest Automation Suite

## Project Overview
Selenium automation framework built using Pytest for login functionality validation.

## How to Install

pip install -r requirements.txt

## How to Run Tests

pytest -v

## Generate Test Report

pytest -q > reports/test_result.txt

## Screenshot Location

reports/screenshots/

Screenshots are captured only for:
- Assertion failures
- NoSuchElementException
- TimeoutException