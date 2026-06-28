from docx import Document
from docx.shared import Pt
import os

def create_report():
    doc = Document()
    
    # Set default font size
    style = doc.styles['Normal']
    font = style.font
    font.size = Pt(11)

    def add_section(title, content):
        doc.add_heading(title, level=2)
        doc.add_paragraph(content)

    doc.add_heading('Capstone B: Ninja Van AI Transformation - Customer Support Module', 0)
    doc.add_paragraph('Author: KK')

    add_section('1. Project Background & Objectives', 
        'In the context of the Ninja Van AI Control Tower project, the Customer Support module serves as the final "Communicate" layer of the Forecast-Plan-Monitor-Communicate business cycle. The objective is to transform traditional reactive customer service into a proactive, AI-driven experience that not only automates repetitive inquiries but also surfaces critical operational insights from other agents (Demand, Route, and Risk) directly to the end user.')

    add_section('2. Problem to Solve', 
        'The module addresses three primary operational challenges: first, the high volume of repetitive shipment inquiries that strain human resources; second, the lack of transparency where customers are unaware of backend logistics optimizations or emerging risks; and third, the need for a seamless escalation path when automated responses are insufficient for sensitive issues like refunds or complex complaints.')

    add_section('3. Data Sources / Dataset', 
        'The module utilizes three distinct data categories: a structured knowledge base of logistics policies and Frequently Asked Questions (FAQs); a real-time shipment database containing status updates, locations, and estimated delivery times; and a unified signal stream from the Control Tower that provides dynamic regional demand trends, routing improvements, and individual shipment risk assessments.')

    add_section('4. Method or Model', 
        'The solution is built on a Retrieval-Augmented Generation (RAG) architecture. It employs an intent recognition engine to distinguish between tracking requests, general policy questions, and escalation needs. For FAQ answering, a semantic retrieval algorithm matches user queries against the knowledge base to ensure grounded and accurate responses. Most importantly, a signal fusion layer integrates technical data from upstream agents into natural language updates, ensuring the chatbot acts as the voice of the entire Control Tower.')

    add_section('5. Results & Findings', 
        'The prototype demonstrates that the AI agent can successfully resolve the majority of standard inquiries while proactively warning customers about potential delays or high-risk situations identified by the system. The multi-agent integration proves that customer satisfaction can be improved by providing transparency into logistics operations, such as explaining that a delay is due to specific regional weather conditions or that a route has been optimized for efficiency.')

    add_section('6. Challenges & Solutions', 
        'A significant challenge was ensuring the accuracy of responses to prevent the AI from providing misleading information. This was solved by implementing a retrieval-first grounding strategy, where the system only answers based on verified knowledge and escalates to a human agent when confidence is low. Another challenge was translating technical operational data into customer-friendly language, which was addressed by designing a translation layer that maps risk scores and impact assessments to clear, actionable service messages.')

    add_section('7. Final Deliverables / Conclusion / Recommendations', 
        'The final deliverable is an interactive AI Customer Support prototype that integrates with the wider Control Tower system. It is concluded that automating the communication layer can significantly reduce manual workload and improve the customer feedback loop. For future scaling, it is recommended to transition to Large Language Models (LLMs) to enhance conversational naturalness while maintaining the established RAG-based grounding for operational accuracy.')

    output_path = r'f:\TRAE\Trae_international\projects_2026\04\liuxindan_450\ed1\ed1_ai\ed1_ai\reports\KK_Customer_Support_Report_Section.docx'
    doc.save(output_path)
    print(f'Report section created at: {output_path}')

if __name__ == "__main__":
    create_report()
