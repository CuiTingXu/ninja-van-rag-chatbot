# Project Review Report (Capstone B Ninja Van) - Multi-Agent Control Tower

## 1. Project Overview
This project proposes an integrated **Multi-Agent AI Control Tower** for Ninja Van to solve end-to-end logistics challenges, spanning demand forecasting, route optimization, delivery risk prediction, and customer support. The agents collaborate to form a closed-loop workflow: Forecast → Plan → Monitor → Communicate.

## 2. Core Modules

### Agent 1: Demand Forecast Agent (RuV)
- Owner: demand forecasting
- Core logic: forecast parcel volume trends across Brazilian regions (e.g., Sao Paulo, Rio de Janeiro)
- Notes: provides upstream signals that shape planning decisions and customer-facing expectations

### Agent 2: Route Optimization Agent (eveee)
- Owner: routing optimization
- Core logic: minimize delivery time and fuel cost under constraints
- Notes: translates forecast signals into operational routing plans

### Agent 3: Delivery Risk Prediction Agent (Hananana)
- Owner: delivery risk monitoring
- Core logic: estimate risk of delivery failure or delay (weather, strikes, traffic incidents)
- Notes: enables proactive monitoring and risk-aware communication

### Agent 4: Customer Support Agent (KK)
- Owner: customer support (RAG chatbot)
- Core logic: retrieval-based FAQ answering + tracking lookup + escalation + multi-agent linkage for contextual responses
- Notes: acts as the primary user-facing endpoint that turns backend signals into customer-friendly explanations

## 3. Multi-Agent Coordination Review
- Workflow:
  - Forecast → Plan: Agent 1 forecasts guide Agent 2 planning
  - Plan → Monitor: Agent 3 monitors the planned operations for emerging risks
  - Monitor → Communicate: Agent 4 surfaces relevant alerts and updates to customers at query time (e.g., a high-risk shipment such as SHP789012)
- Summary: the architecture reduces siloed operations by making information flow end-to-end via the Control Tower

## 4. Pros & Cons
- Pros:
  - Clear closed-loop agentic workflow
  - Scenario-aware customization for Olist/Brazil operations (e.g., peak-season congestion)
  - Streamlit demo improves presentation clarity and stakeholder communication
- Cons:
  - Uses simulated datasets; production robustness and consistency under high concurrency would require further validation
  - Error propagation across agents would benefit from stronger fallback and compensation mechanisms

## 5. Conclusion
The project demonstrates a coherent AI transformation strategy for a logistics Control Tower. Modules are well-scoped and integrated, and the solution aligns with Capstone B evaluation focus areas (problem understanding, design justification, feasibility, business impact, and innovation).
