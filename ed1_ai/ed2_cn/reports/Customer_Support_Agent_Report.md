# AI Customer Service (RAG Chatbot / Customer Support Agent) - Report (KK)

## 1. Project Background & Objectives
This capstone asks us to design AI solutions for a logistics company similar to DHL/FedEx/Ninja Van. Our team selected five problems and proposed a Multi-Agent AI Control Tower to form an end-to-end loop (Forecast → Plan → Monitor → Communicate). I (KK) implemented the **AI-Powered Customer Service (RAG-based Chatbot)** as the user-facing communication endpoint.

Objectives:
- Automate repetitive customer inquiries (tracking, delivery hours, address changes) to reduce manual workload
- Translate backend operational signals (demand, routing, risk) into customer-friendly explanations
- Escalate sensitive or complex cases to a human agent

## 2. Problem Statement
This module addresses **6) AI-Powered Customer Service (RAG-based Chatbot)**:
- Retrieve shipment tracking information
- Answer FAQs using retrieval (grounded responses)
- Escalate complex cases
- Integrate with the Control Tower outputs (bonus) to provide proactive context (demand/routing/risk)

## 3. Data Sources / Dataset
This prototype uses lightweight, reproducible JSON data to simulate production integration:
- `data/faqs.json`: FAQ knowledge base (structured Q/A)
- `data/tracking.json`: Tracking database (ID → status/location/ETA/history)
- `data/control_tower_results.json`: Simulated multi-agent outputs (demand forecast, routing, delivery risk)

## 4. Method / Model
Core implementation: [agent.py](file:///f:/TRAE/Trae_international/projects_2026/04/liuxindan_450/ed1/ed1_ai/ed1_ai/chatbot/agent.py)

- Retrieval (RAG "R"): A simple bag-of-words vector + cosine similarity retriever over the FAQ corpus, with a small rule-based boost for exact/near-exact matches.
- Intent handling:
  - Tracking ID detection via regex: `SHP\\d{6}`
  - Region detection: Sao Paulo / Rio de Janeiro (and abbreviations SP/RJ)
  - Delay-related questions trigger a "system monitoring" response (Demand/Route linkage)
  - Complaint/refund/escalation keywords trigger human handoff
- Multi-agent linkage:
  - Tracking ID → Risk Agent alert
  - Region → Demand Agent + Route Agent updates

High-level architecture (text diagram):
```
User
  |
  v
Customer Support Agent (RAG Chatbot)
  |-- FAQ Retrieval       -> data/faqs.json
  |-- Tracking Lookup     -> data/tracking.json
  |-- Control Tower Link  -> data/control_tower_results.json
  |        |-> Demand Forecast (Agent 1)
  |        |-> Route Optimization (Agent 2)
  |        |-> Delivery Risk (Agent 3)
  v
Grounded Response + Escalation (if needed)
```

## 5. Results & Findings
Working deliverables:
- Streamlit demo UI: [streamlit_app.py](file:///f:/TRAE/Trae_international/projects_2026/04/liuxindan_450/ed1/ed1_ai/ed1_ai/streamlit_app.py)
- CLI demo runner: [main.py](file:///f:/TRAE/Trae_international/projects_2026/04/liuxindan_450/ed1/ed1_ai/ed1_ai/main.py)
- Verification script: [test_chatbot.py](file:///f:/TRAE/Trae_international/projects_2026/04/liuxindan_450/ed1/ed1_ai/ed1_ai/test_chatbot.py)

Coverage:
- Tracking ID (e.g., SHP123456) returns tracking details and Risk Agent signal when available
- Regional questions (e.g., Sao Paulo) return policy/FAQ plus Demand/Route updates
- Delay questions return Control Tower monitoring outputs
- Complaint/refund/escalation questions trigger a human handoff response

Verification:
- Ran `python test_chatbot.py` locally; core scenarios passed (FAQ retrieval, tracking lookup, escalation, multi-agent linkage).

## 6. Risks & Ethics
- Privacy / minimal disclosure: no phone/address PII is exposed; demo data is synthetic
- Hallucination / misinformation: retrieval-based answering is used; unknown questions fall back to a safe response and can escalate
- Accountability: refund/compensation topics are escalated instead of auto-promising outcomes

## 7. ROI Estimation
One measurable ROI lever is automation of repetitive inquiries:
- Assume 10,000 tickets/day, 60% are standardized (tracking, delivery hours, address updates)
- If the chatbot resolves 70% of those, it deflects 10,000 × 60% × 70% = 4,200 tickets/day
- At an estimated $1–$2 per human-handled ticket, this saves ~$4,200–$8,400 per day, plus improved response time and customer experience

## 8. Challenges & Solutions
- Full RAG stack without external services: implemented a lightweight retriever (cosine similarity) to keep the prototype offline and reproducible while preserving the retrieval-then-answer architecture
- Explaining multi-agent signals to customers: transformed structured outputs (risk_score/impact/improvement) into short, customer-friendly messages and only surfaced them when relevant
- Compliance-sensitive intents (complaints/refunds): enforced escalation rules to avoid unsafe or misleading automated decisions

## 9. Multi-Agent Linkage Summary
- Order-level linkage: tracking ID → Risk Agent alert
- Region-level linkage: region queries or delay queries → Demand Agent + Route Agent signals

---
Author: KK (Customer Support Agent / RAG Chatbot)  
Date: 2026-04-14
