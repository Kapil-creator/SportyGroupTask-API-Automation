# API Automation - JSONPlaceholder (Pytest + Requests)

This project validates a public API with maintainable Pytest tests.

## Stack
- Python 3
- Pytest
- Requests

## Structure
- `src/core`: API config
- `src/api`: API client
- `tests`: API test suite

## API Under Test
- `https://jsonplaceholder.typicode.com`

## Run
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -m api
```

## Test Case Table
| Test Name | Description | Expected Result |
|---|---|---|
| Get posts list | Fetch all posts | Status `200`, list is not empty |
| Get post by id (parametrized) | Validate ids `1,2,10` | Status `200`, response id matches request |
| Filter by userId | Query posts by `userId=3` | Status `200`, all items belong to user 3 |
| Invalid post id | Query non-existing post | `404` or valid empty response contract |

## Validation Strategy
- **Status checks**: confirms endpoint availability and basic API health.
- **Contract checks**: verifies key fields and data types.
- **Data checks**: validates filtering and id consistency.
- **Edge checks**: validates behavior for non-existing resources.
- **Parametrization**: improves coverage without code duplication.

