# done-guard-demo

A tiny Python project used to demonstrate and test **Done Guard**, a Jira app that only lets a work item move to Done when evidence it fetches itself passes.

- `src/shop/discount.py` has a deliberate bug tracked as Jira **DG-1**: discounts truncate to cents instead of rounding half up.
- CI (`.github/workflows/ci.yml`) runs `pytest` in a GitHub Actions job named **`test`**. Done Guard requires that check to pass on a pull request's head commit.

## How Done Guard links work to a ticket

Put the Jira key in the pull request title or branch name, for example branch `fix/DG-1-rounding` or title `DG-1: round discounts half up`.

## Run the tests locally

```bash
pip install -r requirements-dev.txt
PYTHONPATH=src pytest -q
```
