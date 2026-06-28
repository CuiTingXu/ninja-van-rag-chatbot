import json
import math
import os
import re
from collections import Counter

class CustomerSupportAgent:
    """
    RAG-based Customer Support Agent for Ninja Van (Olist Project).
    Handles FAQ retrieval, shipment tracking, and linkage with other agents.
    """

    def __init__(self, faq_path, tracking_path, control_tower_path=None):
        self.faq_data = self._load_json(faq_path, default=[])
        if not isinstance(self.faq_data, list):
            self.faq_data = []

        self.tracking_data = self._load_json(tracking_path, default={})
        if not isinstance(self.tracking_data, dict):
            self.tracking_data = {}

        if isinstance(control_tower_path, dict):
            self.control_tower_data = control_tower_path
        else:
            self.control_tower_data = self._load_json(control_tower_path, default={}) if control_tower_path else {}

        if not isinstance(self.control_tower_data, dict):
            self.control_tower_data = {}
        self.agent_name = "NinjaBot-Olist"

    def set_control_tower_data(self, control_tower_data):
        if isinstance(control_tower_data, dict):
            self.control_tower_data = control_tower_data

    def _load_json(self, path, default):
        if path and os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return default

    def _tokenize(self, text):
        text = (text or "").lower()
        tokens = []

        current = []
        for ch in text:
            if ch.isalnum():
                current.append(ch)
                continue

            if current:
                tokens.append("".join(current))
                current = []

            if "\u4e00" <= ch <= "\u9fff":
                tokens.append(ch)

        if current:
            tokens.append("".join(current))

        return tokens

    def _cosine_similarity(self, a, b):
        if not a or not b:
            return 0.0

        dot = 0.0
        for k, v in a.items():
            dot += v * b.get(k, 0)
        na = math.sqrt(sum(v * v for v in a.values()))
        nb = math.sqrt(sum(v * v for v in b.values()))
        if na == 0 or nb == 0:
            return 0.0
        return dot / (na * nb)

    def _best_faq_match(self, query):
        q_tokens = self._tokenize(query)
        q_vec = Counter(q_tokens)

        best = None
        best_score = 0.0

        for faq in self.faq_data:
            question = (faq.get("question") or "").strip()
            answer = (faq.get("answer") or "").strip()
            if not question or not answer:
                continue

            qa_text = f"{question} {answer}"
            qa_vec = Counter(self._tokenize(qa_text))
            score = self._cosine_similarity(q_vec, qa_vec)

            q_low = (query or "").lower()
            if q_low and (q_low in question.lower() or question.lower() in q_low):
                score += 0.35

            keywords = [
                "track",
                "tracking",
                "status",
                "delivery",
                "delivered",
                "delay",
                "delayed",
                "eta",
                "address",
                "change",
                "update",
                "olist",
                "brazil",
                "sao paulo",
                "rio de janeiro",
            ]
            for kw in keywords:
                if kw in q_low and kw in qa_text.lower():
                    score += 0.03

            if score > best_score:
                best_score = score
                best = faq

        return best if best_score > 0 else None

    def search_faq(self, query):
        faq = self._best_faq_match(query)
        return faq.get("answer") if faq else None

    def track_package(self, tracking_id):
        """Retrieve tracking info from database."""
        tracking_id = tracking_id.upper().strip()
        if tracking_id in self.tracking_data:
            info = self.tracking_data[tracking_id]
            response = f"📦 Tracking Result (ID: {tracking_id}):\n"
            response += f"Status: {info['status']}\n"
            response += f"Current Location: {info['location']}\n"
            response += f"ETA: {info['eta']}\n"
            response += f"Latest Update: {info['history'][-1]['event']} ({info['history'][-1]['time']})"
            return response
        return "❌ Tracking ID not found. Please check your input."

    def escalate_to_human(self, message):
        """Escalate complex cases to human agents."""
        return f"⚠️ This request may require a human agent: '{message}'. Connecting you now..."

    def get_agent_linkage(self, tracking_id=None, region=None):
        """
        Link with other agents in the Control Tower.
        """
        linkage_info = ""
        
        # Link with Agent 3: Delivery Risk
        if tracking_id and "agent_3_delivery_risk" in self.control_tower_data:
            risk_info = self.control_tower_data["agent_3_delivery_risk"].get(tracking_id)
            if risk_info:
                linkage_info += f"\n[Risk Agent]: Level: {risk_info['risk_level']} (Score: {risk_info['risk_score']}). Primary threat: {risk_info['primary_threat']}. Recommendation: {risk_info['recommendation']}."

        # Link with Agent 1: Demand Forecast
        if region and "agent_1_demand_forecast" in self.control_tower_data:
            forecast = self.control_tower_data["agent_1_demand_forecast"].get(region.lower())
            if forecast:
                linkage_info += f"\n[Demand Agent]: {forecast['prediction']}. Impact: {forecast['impact']}."

        # Link with Agent 2: Route Optimization
        if region and "agent_2_route_optimization" in self.control_tower_data:
            hub_key = "hub_01_sp" if "sao" in region.lower() or "sp" in region.lower() else "hub_02_rj"
            route_info = self.control_tower_data["agent_2_route_optimization"].get(hub_key)
            if route_info:
                linkage_info += f"\n[Route Agent]: Status: {route_info['status']}. Efficiency gain: {route_info['improvement']}."

        return linkage_info

    def handle_query(self, user_input):
        """Process user input with Multi-Agent linkage."""
        user_input = user_input.strip()

        # 1. Check for tracking ID pattern (e.g., SHP123456)
        tracking_match = re.search(r'SHP\d{6}', user_input.upper())
        if tracking_match:
            tid = tracking_match.group()
            base_info = self.track_package(tid)
            linkage = self.get_agent_linkage(tracking_id=tid)
            return f"{base_info}\n{linkage}"

        # 2. Detect escalation triggers
        escalation_keywords = [
            "human",
            "agent",
            "complaint",
            "complain",
            "refund",
            "compensation",
            "manager",
            "escalate",
            "support",
        ]
        if any(keyword in user_input.lower() for keyword in escalation_keywords):
            return self.escalate_to_human(user_input)

        # 3. Check for region-based queries
        regions = ["sao paulo", "sp", "rio de janeiro", "rj"]
        detected_region = next((r for r in regions if r in user_input.lower()), None)
        if detected_region:
            key_map = {"sp": "sao_paulo", "rj": "rio_de_janeiro"}
            region_key = key_map.get(detected_region, detected_region.replace(" ", "_"))
            
            faq_answer = self.search_faq(user_input)
            linkage = self.get_agent_linkage(region=region_key)
            if faq_answer:
                return f"{faq_answer}\n{linkage}"
            return f"For {detected_region}, here is the latest system update:\n{linkage}"

        # 4. Multi-agent communication mock (Forecast/Risk info) - General delay queries
        if any(kw in user_input.lower() for kw in ["delay", "delayed", "late", "weather", "eta"]):
            linkage = self.get_agent_linkage(region="sao_paulo")
            return f"Based on our Multi-Agent Control Tower monitoring:\n{linkage}\nYou can provide a tracking ID (e.g., SHP789012) for a more specific risk assessment."

        # 5. Check FAQ
        faq_answer = self.search_faq(user_input)
        if faq_answer:
            return faq_answer

        # 6. Default fallback
        return "Sorry, I did not understand. Please enter a tracking ID (e.g., SHP123456) or ask a question about Olist/Ninja Van delivery policies in Brazil."

if __name__ == "__main__":
    # Test cases
    agent = CustomerSupportAgent("../data/faqs.json", "../data/tracking.json", "../data/control_tower_results.json")
    print(agent.handle_query("How do I track my shipment?"))
    print(agent.handle_query("SHP789012")) # High risk one
    print(agent.handle_query("How is the situation in Sao Paulo?"))
    print(agent.handle_query("I want to talk to a human agent"))
