# How To Run - Olist Multi-Agent Project

## 1. System Requirements
- **OS:** Windows (developed in PowerShell)
- **Python:** 3.9+
- **Install dependencies:**
  ```bash
  pip install streamlit
  ```

## 2. Project Structure
- `streamlit_app.py` - Streamlit demo entry (web chat UI)
- `main.py` - CLI chat runner (terminal demo)
- `test_chatbot.py` - Verification script (regression tests)
- `chatbot/agent.py` - Core logic (retrieval, tracking lookup, escalation, multi-agent linkage)
- `data/` - Data directory:
  - `faqs.json` (FAQ knowledge base)
  - `tracking.json` (tracking database)
  - `control_tower_results.json` (simulated outputs from Agents 1–3)
- `reports/` - Project reports

## 3. Run Steps

### A. Start the Streamlit demo (recommended)
Run the following command in the project root:
```bash
python -m streamlit run streamlit_app.py --server.port 8501 --server.address localhost --server.headless true --browser.gatherUsageStats false
```
Then open:
- http://localhost:8501

Key highlights:
- Use the sidebar quick actions to showcase Multi-Agent linkage (Control Tower).
- The UI displays the agent status and provides a chat-based interface.
Suggested demo flow:
1. Click "Check high-risk shipment (SHP789012)" to show tracking + risk alert.
2. Click "See Sao Paulo logistics status" to show regional Demand/Route updates + FAQ.
3. Type "I want to file a complaint" to demonstrate escalation.

If the sidebar quick actions do not appear to respond:
- Hard refresh the browser (`Ctrl + F5`) to ensure the latest frontend code is loaded.

### B. Run the CLI chatbot
```bash
python main.py
```

### C. Run verification tests
```bash
python test_chatbot.py
```

## 4. Key Test Inputs
Try the following:
1. **High-risk tracking:** `Track SHP789012` (shows Risk Agent alert).
2. **Regional update:** `How is the logistics situation in Sao Paulo?` (shows Demand/Route).
3. **Policy question:** `How do I change the delivery address?` (FAQ retrieval).
4. **Escalation:** `I want to file a complaint` (handoff to human agent).

Expected output keywords (for quick verification):
- Tracking: `Tracking Result (ID: SHPxxxxxx)` + `Status:` + `[Risk Agent]`
- Region update: `[Demand Agent]` + `[Route Agent]`
- Escalation: `Connecting you now`

FAQ coverage:
- FAQ answers are retrieved from `data/faqs.json`. Adding more Q/A entries increases the variety of questions the chatbot can answer while staying grounded.

## 5. Troubleshooting
- `streamlit: command not found`: ensure you installed dependencies in the same Python environment; try `python -m streamlit run streamlit_app.py`
- Port in use: add `--server.port 8502` (or another port)
- Missing data files: run commands from the project root and ensure `data/` contains `faqs.json`, `tracking.json`, `control_tower_results.json`

---
Ninja Van AI Assignment (Capstone B)  
AI Customer Service - KK (Multi-Agent Control Tower Project)
