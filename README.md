# AI Product Owner

From a project idea to an approved Jira backlog, with a human in control.

AI Product Owner is a set of **n8n workflows** with a small **Flask** dashboard on top. A client submits a brief, the AI asks clarifying questions, writes the SRS/SDD and diagrams, and, after a Product Manager approves them, builds a backlog and publishes it to Jira.

## Features

- **Two portals:** a client portal (no login) and a Product Manager portal (login required).
- **Clarification loop:** the AI asks follow-up questions before writing anything (up to 3 rounds).
- **Document generation:** SRS/SDD sections and Mermaid diagrams. Requirement tables and the traceability matrix are built from data, not by the AI.
- **Quality gate:** rule checks plus an AI review, with up to 2 automatic revisions.
- **Human approval:** approval is tied to an exact document version, its SHA-256 fingerprint and a review token.
- **Jira publishing:** Epics, Stories and Sub-tasks, with duplicate protection and retry of failed items.
- **Audit and recovery:** audit log, status pages, optional Slack notifications and a central error workflow.

## Architecture

```mermaid
flowchart LR
    C[Client] --> F[Flask gateway]
    P[Product Manager] --> F
    F --> N[n8n webhooks]
    N --> D[(Data Table: po_store)]
    N --> L[LLM via AI Gateway]
    N --> J[Jira Cloud]
    N -.-> S[Slack, optional]
```

n8n renders the pages. The Flask app proxies them, restricts which paths each side can reach, keeps the n8n Basic Auth credentials on the server and adds the visual styling.

## Pipeline

```mermaid
flowchart TD
    A[01 Intake] --> B[02 Analysis]
    B -->|questions| Q[Client answers]
    Q --> B
    B --> C[03 Documents and diagrams]
    C --> D[04 Validation]
    D -->|fixable issues| C
    D --> E[05 Human review]
    E -->|request changes| B
    E -->|edit| D
    E -->|approve| F[06 Backlog]
    F -->|PM approves| G[07 Jira publishing]
```

| Workflow | Role |
|---|---|
| `WF-00` Setup Data Table | Creates the `po_store` table (run once) |
| `WF-01` Project Intake | Receives and validates the brief |
| `WF-02` Clarification and Analysis | Asks questions and extracts requirements |
| `WF-03` Document and Diagram Generation | Writes a new document version |
| `WF-04` Validation and Controlled Revision | Checks the draft and revises it |
| `WF-05` Human Review and Approval | Approve, request changes, edit or reject |
| `WF-06` Backlog Generation and Review | Builds and validates the backlog |
| `WF-07` Jira Publishing | Creates the Jira issues |
| `WF-08` Notifications, Audit and Status | Audit log, status page, PM dashboard, retry |
| `WF-AI` Gateway | The single place where the LLM is called |
| `WF-ERR` Error Handling | Records failures and enables retry |

## Project structure

```
.
├── app.py               # Flask gateway (client and PM portals)
├── Ui_assets.py         # CSS and JavaScript injected into n8n pages
├── n8n-workflows/       # n8n workflow exports
├── requirements.txt
├── run_dashboard.ps1    # Windows launcher
└── vercel.json          # Vercel deployment config
```

## Setup

### Requirements

- Python 3
- An n8n instance with Data Tables (cloud or self-hosted)
- An API key for an OpenAI-compatible LLM provider (the AI Gateway defaults to Groq, model `openai/gpt-oss-20b`)
- A Jira Cloud project and API token

### 1. Import the n8n workflows

1. Import every file in `n8n-workflows/`. `WF-00_Setup_Data_Table` has no `.json` extension; add it if your file picker hides the file.
2. Run `WF-00` once to create `po_store`, then check that the Data Table nodes in the other workflows point to it.
3. Create these credentials and select them on the relevant nodes:

   | Credential | Used by |
   |---|---|
   | OpenAI API (your provider's key) | AI Gateway, WF-01 and WF-02 transcription |
   | HTTP Basic Auth, named `PO Reviewer Basic Auth` | Reviewer pages in WF-05, WF-06, WF-08 |
   | Jira Software Cloud API | WF-07 |
   | Slack (optional) | WF-08 |

4. Update the `Config` nodes (see below).
5. In the settings of WF-01 to WF-08 and the AI Gateway, set **Error Workflow** to `WF-ERR`.
6. Publish (activate) the workflows.

### 2. Configure the workflows

| Setting | Where | Notes |
|---|---|---|
| `base_url` | `Config` nodes in WF-01 to WF-08 | Your n8n address, without `/webhook`. The exports use `http://localhost:5678` |
| `openai_base_url` | AI Gateway, WF-01, WF-02 | Your LLM provider |
| `ai_model` | AI Gateway | Model name |
| `jira_base_url`, `jira_project_key` | WF-07 | Your Jira site and project |
| `backlog_review_required` | WF-06 | `true` requires a PM click before publishing |
| `slack_channel_id` | WF-08 | Also enable the Slack node |

### 3. Run the dashboard

```bash
pip install -r requirements.txt

export N8N_WEBHOOK_BASE="https://<your-n8n-host>/webhook"
export N8N_PM_USER="<n8n basic auth user>"
export N8N_PM_PASS="<n8n basic auth password>"
export DASH_PM_USER="<dashboard user>"
export DASH_PM_PASS="<dashboard password>"
export SECRET_KEY="<long random string>"
export PORT=8000

python app.py
```

On Windows PowerShell, use `$env:NAME = "value"` instead of `export`.

Open <http://127.0.0.1:8000>.

| Variable | Default |
|---|---|
| `N8N_WEBHOOK_BASE` | The author's n8n cloud URL (set your own) |
| `N8N_PM_USER`, `N8N_PM_PASS` | empty |
| `DASH_PM_USER` / `DASH_PM_PASS` | `pm` / `change-me` (always change) |
| `SECRET_KEY` | random on each start |
| `PORT` | `7860` |

### Deploying to Vercel

The repository includes `vercel.json`. Add the variables above in the Vercel project settings. `SECRET_KEY` is required there, otherwise PM sessions will not persist between instances. Vercel also limits request size and duration, which can affect large uploads and slow requests.

## Usage

**Client**

1. Open `/client/` and submit a new brief.
2. Answer the clarification questions.
3. Follow progress on the status page.

**Product Manager**

1. Open `/pm/` and log in.
2. Review the document, then approve, request changes, edit or reject.
3. Review the backlog and publish it to Jira.

## Known limitations

- The intake workflow accepts text, documents (PDF, DOCX, TXT, MD) and audio, but the current intake form only offers a text field.
- Transcription requests the `whisper-1` model. WF-01 points to Groq and WF-02 points to OpenAI, so set the provider, model and credential consistently before using audio.
- The client's project list is stored in the browser's local storage, so it does not follow them to another device.

## Security notes

- Never commit passwords or API keys. Use environment variables or an ignored `.env` file (the app does not load `.env` automatically).
- Change the default dashboard credentials before exposing the app.
