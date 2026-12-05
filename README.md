# ⚡ ResolveAI: Autonomous Customer Resolution Agent

An end-to-end agentic customer support system built with **LangGraph** and **Streamlit** that autonomously investigates refund requests, enforces company return policies, scores fraud risk, and routes high-risk edge cases to a **Human-in-the-Loop (HITL)** operator queue.

## ✨ Key Features
- **Multi-Step LangGraph State Machine (`src/agent.py`)**: Orchestrates structured reasoning across `Parse Request` → `Gather Evidence` → `Policy & Risk Evaluation` → `Auto-Execute / Escalate`.
- **5-Tool Agentic Backend (`src/tools.py`)**: Integrates `order_lookup`, `customer_history`, `policy_search`, `fraud_check`, and `create_refund`.
- **Policy & Risk Guardrails**:
  - **Auto-Approves** valid requests within the 30-day return window under `$100` with low fraud risk.
  - **Escalates to Human Operator** when refund amounts exceed `$100` or when historical refund rates trigger high fraud alerts.
  - **Auto-Rejects** expired returns (`> 30 days`) and final-sale items (e.g., digital gift cards).
- **Interactive Command Center UI (`app.py`)**: Features live KPI counters, one-click test scenarios, a step-by-step tool execution trace, and a Human Operator Approval Queue.

## 🗂️ Project Structure
```text
resolveai/
  requirements.txt      langgraph, langchain-core, streamlit
  app.py                Customer Simulator & HITL Operator Dashboard
  README.md             Project documentation
  src/
    tools.py            Simulated order, customer, policy, fraud, and refund tools
    agent.py            LangGraph workflow, guardrails, and audit logging
```

## 🚀 Quickstart
```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🧪 Built-In Test Scenarios
- **`ORD-101` ($79.99 Headphones, 8 days old)** → `AUTO_APPROVED`
- **`ORD-102` ($449.00 4K Monitor, 5 days old)** → `ESCALATED` (exceeds $100 autonomous limit)
- **`ORD-104` ($95.00 Keyboard, 80% past refund rate)** → `ESCALATED` (high fraud risk)
- **`ORD-103` ($65.00 Shoes, 42 days old)** → `REJECTED` (outside 30-day window)
- **`ORD-105` ($50.00 Digital Gift Card)** → `REJECTED` (non-refundable category)
