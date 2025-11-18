# Langflow AI-Powered Research Assistant with Langfuse Observability

[![Langflow](https://img.shields.io/badge/Langflow-1.0.45+-blue.svg)](https://github.com/langflow-ai/langflow)

[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED.svg)](https://docs.docker.com/compose/)

[![Langfuse](https://img.shields.io/badge/Langfuse-2.0-orange.svg)](https://github.com/langfuse/langfuse)

[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Features](#features)
- [Project Structure](#project-structure)
- [Custom Components](#custom-components)
- [Workflows](#workflows)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Integration](#api-integration)
- [Monitoring &amp; Observability](#monitoring--observability)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

This project demonstrates a production-ready **AI-powered research and study assistant** built using [Langflow](https://github.com/langflow-ai/langflow) with integrated [Langfuse](https://github.com/langfuse/langfuse) observability. The system combines visual workflow orchestration with custom Python components to create specialized AI tools for academic research, study note generation, and reference management.

The project showcases:

-**Visual AI workflow development** using Langflow's drag-and-drop interface

-**Custom reusable components** for academic research workflows

-**Production deployment** with Docker and Docker Compose

-**LLM observability and tracing** with Langfuse integration

-**RESTful API access** for programmatic workflow execution

-**Multi-service orchestration** with PostgreSQL databases for both Langflow and Langfuse

---

## 🏗️ Architecture

```

┌─────────────────────────────────────────────────────────────┐

│                     Client Applications                      │

│  (Web UI: localhost:7860, API Requests, Langfuse Dashboard) │

└─────────────┬───────────────────────────────┬───────────────┘

              │                               │

              ▼                               ▼

┌─────────────────────────────┐   ┌──────────────────────────┐

│   Langflow Application      │   │   Langfuse Application   │

│   (Port 7860)               │◄──┤   (Port 3000)            │

│                             │   │   - Observability        │

│   - Visual Flow Builder     │   │   - Tracing              │

│   - Custom Components       │   │   - Analytics            │

│   - API Endpoints           │   │   - Metrics              │

│   - OpenAI Integration      │   └──────────┬───────────────┘

└──────────────┬──────────────┘              │

               │                             │

               ▼                             ▼

┌─────────────────────────────┐   ┌──────────────────────────┐

│  Langflow PostgreSQL DB     │   │  Langfuse PostgreSQL DB  │

│  (Port 5432)                │   │  (Port 5433)             │

│  - Flow Definitions         │   │  - Trace Data            │

│  - User Data                │   │  - Metrics               │

│  - Component State          │   │  - Session History       │

└─────────────────────────────┘   └──────────────────────────┘

```

### Service Communication Flow

1.**User → Langflow UI**: Visual flow creation and testing

2.**Langflow → OpenAI API**: LLM inference requests

3.**Langflow → Langfuse**: Trace and observability data

4.**API Client → Langflow API**: Programmatic workflow execution

5.**Databases**: Persistent storage for flows, configurations, and traces

---

## ✨ Features

### Core Capabilities

-**🎨 Visual Workflow Development**: Create complex AI workflows using Langflow's drag-and-drop interface

-**🔧 Custom Component Library**: Specialized research and study tools built as reusable Langflow components

-**📊 Real-time Observability**: Monitor LLM calls, token usage, and performance with Langfuse

-**🐳 Containerized Deployment**: Fully dockerized multi-service architecture for easy deployment

-**🔌 RESTful API**: HTTP endpoints for integrating workflows into any application

-**💾 Persistent Storage**: PostgreSQL-backed data persistence for flows and observability

-**🔐 API Security**: Token-based authentication for API access

-**📈 Scalable Architecture**: Microservices-based design ready for production scaling

### Custom AI Tools

1.**Study Note Composer**: Transform research ideas into structured study briefs

2.**Reference Contextualizer**: Manage and format academic citations in multiple styles

3.**Basic Prompting Workflow**: Simple chat interface with system prompts

4.**Testing Workflow**: Comprehensive workflow for development and testing

---

## 📁 Project Structure

```

Langflow Crash Course/

│

├── components/                      # Custom Langflow components

│   ├── research_helpers/

│   │   ├── __init__.py

│   │   └── reference_contextualizer.py   # Citation management component

│   └── study_tools/

│       ├── __init__.py

│       └── study_note_composer.py        # Study note generation component

│

├── flows/                           # Langflow workflow definitions

│   ├── basic_prompting.json        # Simple chat workflow with OpenAI

│   └── testingworkflow.json        # Complex testing workflow

│

├── langflow-config-dir/            # Langflow configuration storage

│

├── docker-compose.yml              # Multi-service orchestration

├── Dockerfile                      # Langflow container image definition

├── docker.env                      # Environment variables for all services

├── pyproject.toml                  # Python project dependencies

└── script.py                       # Example API client script

```

---

## 🔧 Custom Components

### 1. Study Note Composer (`study_note_composer.py`)

**Purpose**: Transform initial research ideas into structured, LLM-ready study briefs.

**Features**:

- Multiple tone options (concise, inspiring, critical)
- Contextual information preservation
- Learning goal specification
- Timestamped output generation
- Graduate-level research orientation

**Inputs**:

-`prompt`: Initial thought or question to expand

-`context`: Supporting research context

-`learning_goal`: Expected learning outcome

-`tone`: Output style (concise/inspiring/critical)

**Output**:

- Structured study note in markdown format
- Ready for downstream LLM consumption

**Use Cases**:

- Preparing seminar materials
- Creating study guides
- Structuring research questions
- Documenting learning objectives

### 2. Reference Contextualizer (`reference_contextualizer.py`)

**Purpose**: Normalize and structure academic references with citation formatting.

**Features**:

- Multi-format citation support (APA, MLA, Chicago)
- Automatic reference parsing
- Structured data output
- Dual output mode (Data packet + Message)
- Line-by-line reference processing

**Inputs**:

-`claim`: Research statement requiring citation

-`sources`: Raw reference list (one per line)

-`style`: Citation format preference

**Outputs**:

-`reference_packet`: Structured Data object for programmatic use

-`citation_message`: Formatted Message for chat chains

**Use Cases**:

- Academic paper preparation
- Research claim validation
- Bibliography management
- Citation standardization

---

## 🌊 Workflows

### 1. Basic Prompting Workflow (`basic_prompting.json`)

**Description**: Simple chat interface demonstrating core Langflow capabilities.

**Flow Architecture**:

```

ChatInput → Prompt Template → OpenAI Model → ChatOutput

```

**Components**:

-**ChatInput**: User message input from Playground

-**Prompt Template**: System message configuration

-**OpenAI Model**: LLM inference (GPT-4/GPT-3.5-turbo)

-**ChatOutput**: Display response to user

**Configuration**:

- Model: OpenAI (configurable)
- Temperature: Adjustable
- Max Tokens: Configurable
- Streaming: Enabled

**Use Cases**:

- Quick AI chat interactions
- Prompt engineering experiments
- Testing system messages
- Basic Q&A functionality

### 2. Testing Workflow (`testingworkflow.json`)

**Description**: Comprehensive workflow for development, testing, and integration validation.

**Flow Architecture**:

```

ChatInput → Language Model → ChatOutput

     ↓            ↑

   Prompt → System Message

```

**Features**:

- Modular component testing
- Multiple input/output validation
- System message integration
- End-to-end flow verification

**Purpose**:

- Component development and debugging
- Integration testing
- Performance validation
- API endpoint testing

---

## 🚀 Installation

### Prerequisites

-**Docker Desktop** (Windows/Mac) or **Docker Engine** (Linux)

-**Docker Compose** v2.0+

-**Git** for cloning the repository

-**OpenAI API Key** (for LLM functionality)

### Step 1: Clone the Repository

```bash

gitclone<your-repository-url>

cd"Langflow Crash Course"

```

### Step 2: Configure Environment Variables

The project includes a pre-configured `docker.env` file. **Update the following variables**:

```bash

# Required: Add your OpenAI API key

OPENAI_API_KEY="sk-your-actual-openai-api-key-here"


# Langfuse Security (Generate secure values)

LANGFUSE_NEXTAUTH_SECRET="generate-with-openssl-rand-hex-32"

LANGFUSE_SALT="generate-with-openssl-rand-hex-32"

LANGFUSE_ENCRYPTION_KEY="generate-64-hex-characters"

```

**Generate Secure Keys**:

```bash

# On Linux/Mac

opensslrand-hex32  # For NEXTAUTH_SECRET and SALT

opensslrand-hex64  # For ENCRYPTION_KEY


# On Windows (PowerShell)

-join ((48..57) + (97..102) |Get-Random-Count64|%{[char]$_})

```

### Step 3: Build and Start Services

```bash

dockercomposeup--build

```

**First Run**: This will:

- Pull base images (Langflow, Langfuse, PostgreSQL)
- Build custom Langflow image with your components
- Initialize databases
- Start all services

**Expected startup time**: 2-5 minutes

### Step 4: Access Applications

Once started, access the services at:

| Service | URL | Description |

|---------|-----|-------------|

| **Langflow UI** | http://localhost:7860 | Visual workflow builder |

| **Langfuse Dashboard** | http://localhost:3000 | Observability platform |

| **Langflow API** | http://localhost:7860/api/v1/docs | API documentation |

---

## ⚙️ Configuration

### Docker Compose Services

#### 1. Langflow Application (`langflow`)

```yaml
Service: langflow-app

Port: 7860

Database: postgres (langflow-postgres)

Components: Custom research helpers loaded from /app/components

Flows: Auto-loaded from /app/flows
```

**Environment Variables**:

-`LANGFLOW_AUTO_LOGIN`: Bypass authentication for development

-`LANGFLOW_LOAD_FLOWS_PATH`: Auto-load flows on startup

-`LANGFLOW_COMPONENTS_PATH`: Custom component directory

-`LANGFLOW_DATABASE_URL`: PostgreSQL connection string

-`LANGFUSE_SECRET_KEY`, `LANGFUSE_PUBLIC_KEY`: Observability integration

#### 2. Langfuse Application (`langfuse`)

```yaml
Service: langfuse-app

Port: 3000

Database: langfuse-db (langfuse-postgres)
```

**Environment Variables**:

-`DATABASE_URL`: PostgreSQL connection for Langfuse

-`NEXTAUTH_URL`: Authentication callback URL

-`NEXTAUTH_SECRET`: Session encryption key

-`SALT`: Password hashing salt

-`ENCRYPTION_KEY`: Data encryption key

#### 3. PostgreSQL Databases

**Langflow Database** (`postgres`):

- Port: 5432 (host) → 5432 (container)
- Database: `langflow`
- User: `langflow`
- Purpose: Store flows, components, user data

**Langfuse Database** (`langfuse-db`):

- Port: 5433 (host) → 5432 (container)
- Database: `langfuse`
- User: `langfuse`
- Purpose: Store traces, metrics, sessions

### Custom Component Configuration

Components are automatically discovered from the `components/` directory structure:

```python

# Directory structure enables automatic import

components/

    research_helpers/

        __init__.py          # Makes it a package

        reference_contextualizer.py

    study_tools/

        __init__.py

        study_note_composer.py

```

---

## 💻 Usage

### Using the Langflow UI

1.**Access the Interface**: Navigate to http://localhost:7860

2.**Load a Flow**: Your flows are auto-loaded from the `flows/` directory

3.**Test in Playground**: Use the interactive playground to test workflows

4.**Modify Flows**: Drag-and-drop to add/modify components

5.**Deploy**: Flows automatically expose API endpoints

### Using Custom Components

#### Study Note Composer Example

1. Add the **Study Note Composer** component to your flow
2. Configure inputs:

   -**Prompt**: "Explain transformer architecture"

   -**Context**: "Previous discussion on attention mechanisms"

   -**Learning Goal**: "Understand self-attention computation"

   -**Tone**: "inspiring"

3. Connect to an LLM component
4. Run the flow

**Output Structure**:

```markdown
# Study Brief (Inspiring tone)

Generated: 2025-11-18 14:30 UTC

## Core Prompt

Explain transformer architecture

## Learning Outcome

Understand self-attention computation

## Context to Preserve

Previous discussion on attention mechanisms

## Delivery Guidance

- Style: Motivate the student to explore further

- Audience: Graduate-level research seminar

- Next Step: Use this brief as the system message before calling your favorite LLM.
```

#### Reference Contextualizer Example

1. Add the **Reference Contextualizer** component
2. Configure inputs:

   -**Claim**: "Transformers revolutionized NLP"

   -**Sources**:

   ```

   Vaswani et al., 2017, Attention Is All You Need

   https://arxiv.org/abs/1706.03762

   Devlin et al., 2018, BERT pretraining

   ```

   -**Style**: "APA"

3. Connect outputs to downstream components

**Structured Output**:

```json
{
  "claim": "Transformers revolutionized NLP",

  "style": "APA",

  "references": [
    {
      "key": "ref_1",
      "raw": "Vaswani et al., 2017, Attention Is All You Need",
      "citation_style": "APA"
    },

    {
      "key": "ref_2",
      "raw": "https://arxiv.org/abs/1706.03762",
      "citation_style": "APA"
    },

    {
      "key": "ref_3",
      "raw": "Devlin et al., 2018, BERT pretraining",
      "citation_style": "APA"
    }
  ],

  "reference_count": 3
}
```

---

## 🔌 API Integration

### Python API Client

The included `script.py` demonstrates programmatic workflow execution:

```python

import requests

import uuid


# API Configuration

url ="http://localhost:7860/api/v1/run/<flow-id>"

headers = {

    "Content-Type": "application/json",

    "x-api-key": "your-api-key-here"

}


# Request payload

payload = {

    "output_type": "chat",

    "input_type": "chat",

    "input_value": "Explain quantum computing",

    "session_id": str(uuid.uuid4())

}


# Execute workflow

response = requests.post(url,json=payload,headers=headers)

print(response.json())

```

### Getting Your API Key

1. Access Langflow UI at http://localhost:7860
2. Navigate to **Settings** → **API Keys**
3. Create a new API key
4. Update `script.py` with your key and flow ID

### Finding Your Flow ID

1. Open your flow in Langflow
2. Look at the URL: `http://localhost:7860/flow/<flow-id>`
3. Or check the `testingworkflow.json` file for the flow's UUID

### API Endpoints

| Endpoint | Method | Description |

|----------|--------|-------------|

| `/api/v1/run/{flow_id}` | POST | Execute a flow |

| `/api/v1/flows` | GET | List all flows |

| `/api/v1/flows/{flow_id}` | GET | Get flow details |

| `/api/v1/docs` | GET | API documentation |

---

## 📊 Monitoring & Observability

### Langfuse Integration

This project includes full **Langfuse observability** for tracking LLM operations.

#### Accessing Langfuse Dashboard

1. Navigate to http://localhost:3000
2. Create an account (first-time setup)
3. View traces, metrics, and analytics

#### What Langfuse Tracks

-**Traces**: Complete execution paths of your workflows

-**LLM Calls**: Model, tokens, latency, cost

-**User Sessions**: Conversation history and context

-**Metrics**: Success rates, error rates, performance

-**Costs**: Token usage and API costs per request

#### Key Metrics

-**Token Usage**: Input/output tokens per request

-**Latency**: Response time distribution

-**Cost Analysis**: Spending by model/workflow

-**Error Tracking**: Failed requests and reasons

-**User Analytics**: Session patterns and usage

#### Langfuse API Keys

The project uses these keys for Langflow ↔ Langfuse communication:

```bash

LANGFUSE_SECRET_KEY=sk-lf-your-secret

LANGFUSE_PUBLIC_KEY=pk-lf-your-public

LANGFUSE_HOST=http://langfuse:3000

```

**To get production keys**:

1. Log into Langfuse Dashboard
2. Go to **Settings** → **API Keys**
3. Generate new key pair
4. Update `docker.env` with production keys

---

## 🛠️ Technologies Used

### Core Frameworks

| Technology | Version | Purpose |

|------------|---------|---------|

| [Langflow](https://github.com/langflow-ai/langflow) | 1.0.45+ | Visual AI workflow orchestration |

| [Langfuse](https://github.com/langfuse/langfuse) | 2.0 | LLM observability and tracing |

| [PostgreSQL](https://www.postgresql.org/) | 16-alpine | Relational database for persistence |

| [Docker](https://www.docker.com/) | Latest | Containerization platform |

| [OpenAI API](https://openai.com/) | Latest | Large language model provider |

### Python Libraries

-**langflow**: Custom component framework

-**requests**: HTTP client for API integration

-**psycopg**: PostgreSQL adapter for Python

-**pydantic**: Data validation and settings management

### Infrastructure

-**Docker Compose**: Multi-container orchestration

-**Docker Networks**: Service-to-service communication

-**Volume Mounts**: Persistent data storage

-**Health Checks**: Service availability monitoring

---

## 🤝 Contributing

Contributions are welcome! Here's how to get started:

1.**Fork the repository**

2.**Create a feature branch**: `git checkout -b feature/amazing-feature`

3.**Make your changes**:

- Add new custom components in `components/`
- Create new workflows in `flows/`
- Update documentation as needed

  4.**Test your changes**: `docker compose up --build`

  5.**Commit**: Use conventional commits (see below)

  6.**Push**: `git push origin feature/amazing-feature`

  7.**Open a Pull Request**

### Development Setup

```bash

# Clone your fork

gitclonehttps://github.com/your-username/langflow-research-assistant.git

cdlangflow-research-assistant


# Create a development branch

gitcheckout-bdev/my-feature


# Make changes and test

dockercomposeup--build


# Commit and push

gitadd.

gitcommit-m"feat(components): add new summarization component"

gitpushorigindev/my-feature

```

---

**Built with ❤️ using Langflow and Langfuse**

_Last Updated: November 2025_
