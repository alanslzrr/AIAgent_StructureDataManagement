# Calibration Certificate Assistant (React and Flask)

**Ask about calibration certificates without writing database queries.**

This project comes from the need to consult the data of calibration certificates without knowing the query language of the database that stores them. Its main value is direct access to the data: the user writes a question in natural language and receives the matching documents, next to a dashboard that summarises the collection.

The application is a prototype. A language model translates each question into a MongoDB aggregation pipeline, a Flask API runs it and a React client shows the documents returned. A dashboard summarises the collection with fixed queries.

**Technologies:** Python, Flask, LangChain, OpenAI API (`gpt-4o`), MongoDB, React, Tailwind CSS.

This is the second version, from September 2024. The first, [AIAgent_StructureDataManagementT](https://github.com/alanslzrr/AIAgent_StructureDataManagementT), from August 2024, is a single Streamlit application. The query generation is the same; this version separates the API from the interface and adds the dashboard.

<p align="center">
  <img src="frontend/public/images/AgentAI.jpg" alt="React interface in dark mode: dashboard with 169 certificates on the left, and a chat with a question about a certificate and its twelve measurement groups" width="900">
</p>
<p align="center"><em>Dashboard and one question about the measurement groups of a certificate.</em></p>

## How it works

```mermaid
flowchart LR
    UI["React client"] -->|"POST /api/chat"| P["Prompt: schema,<br/>five examples, question"]
    P --> M["gpt-4o"]
    M -->|"JSON pipeline"| DB[("MongoDB")]
    UI -->|"GET /api/dashboard"| Q["Fixed pipelines"]
    Q --> DB
    DB -->|"documents"| UI
```

- **Chat.** `backend/query_generator.py` joins the schema in `prompt.txt`, the examples in `sample.txt` and the question. The answer of the model is parsed as JSON and passed to `collection.aggregate`. The client shows the result as returned, without a written summary.
- **Dashboard.** `backend/utils.py` counts certificates, accredited certificates and certificates with a reference standard due within 30 days. It also returns the five most frequent equipment types and the average environmental conditions.

Each question makes one model call and is independent of the previous ones. `agent_setup.py`, `config.py`, `htmlTemplates.py` and `ui_components.py` remain from the first version and the API does not use them.

## Getting started

The project needs Python 3.11, Node.js, a MongoDB server and an OpenAI API key. The certificates belong to a calibration laboratory and are not included. The code expects the database `calibration_database` and the collection `calibration_data`, with the schema in `backend/prompt.txt`.

```bash
git clone https://github.com/alanslzrr/AIAgent_StructureDataManagement.git
cd AIAgent_StructureDataManagement
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env     # set MONGODB_URI and OPENAI_API_KEY; do not commit this file
python backend/main.py   # from the repository root, port 5000
```

In a second terminal:

```bash
cd frontend
npm ci
npm start                # http://localhost:3000
```

On macOS, AirPlay Receiver also uses port 5000 and can intercept the requests of the client. It has to be disabled in the system settings, because the client contains the address `http://localhost:5000`.

## Limitations

- Generated pipelines run without validation, including stages that write, such as `$out`. The database user should be read-only.
- The API has no authentication, accepts any origin and runs in Flask debug mode. It is intended for local use.
- Due dates are compared as text in ISO format. With dates such as `12/31/2023`, the format visible in the screenshot of the first version, the count of upcoming dates is always zero.
- The accuracy of the generated pipelines has not been measured and there are no automated tests.
- OpenAI has announced the [shutdown of `gpt-4o`](https://developers.openai.com/api/docs/deprecations) for 14 January 2027. The model name is set in `backend/query_generator.py`; a replacement model may also require `temperature=1` on the same line.

## Licence

The code is available under the [MIT Licence](LICENSE). It does not cover the certificate data and the laboratory logo shown in the images, or third-party libraries.
