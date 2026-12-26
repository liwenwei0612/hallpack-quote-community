# Tube Quote Community

A local FastAPI teaching app for paper tube estimates. Compare quantities, split production and freight points, and estimate upright carton loading. This standalone community edition uses synthetic rules only. It does not connect to a production system.

## 本地启动 / Quick start

Python 3.11+ in a fresh virtual environment:

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python -m uvicorn api.app:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/ for the Chinese UI or /docs for the API.
POST /api/quote/tube accepts JSON, for example:

```json
{"product":"Tube","paper":"Kraft","finish":"Print","zone":"A","diameter":100,"height":100,"quantity":126}
```

The first result has one full carton of 125 and one item in a shortened carton. Other rows show double and fivefold quantities, capped at 100000.

## Scope

- api/model.py defines the synthetic points and geometry. A 500 mm cube is filled on an upright grid. Heights are trimmed to whole layers. No wall allowance, rotation, weight or carrier limits.
- api/app.py serves the UI and validates requests. No database, login, persistent records, customer fields or outbound integrations.
- web/index.html renders the comparison. All costs are fictional points, not currency or shipping rates.

仅用于本地教学，不能用于真实报价或直接部署到公网。不要提交客户信息、真实价目表、密钥或内部链接。提交改动时请附可复现的模拟输入和测试。
