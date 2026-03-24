# ShopAPI Demo
Demo project for "Modern Agile Developer: Optimizing Software Life Cycles with AI"

## Setup
pip install -r requirements.txt
uvicorn app.main:app --reload

## Known Issues
See Linear project: ShopAPI

## Demo Flow
1. Claude Code reads Linear ticket → fixes discount.py
2. Copilot autocompletes promo validation in promo.py
3. Claude generates pytest tests from Linear testing ticket
