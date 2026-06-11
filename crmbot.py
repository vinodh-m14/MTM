import streamlit as st  # type: ignore
import streamlit.runtime  # type: ignore
import os
import sys
import re
import subprocess

# ── Bootstrap Django ORM ──────────────────────────────────────────────────────
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_crm.settings")

import django
import django.conf  # must be imported explicitly before accessing django.conf.settings
if not django.conf.settings.configured:
    django.setup()

from django_crm.crm_app.models import (
    Employee, CustomerLead, ClientLead, Course, Invoice, Followup,
    Batch, LeadLevelRef, LeadSourceRef, CourseFee, CourseInstallment,
    Receipt, ClosedLead, ClosureReason, Designation, Branch,
    CounselorTarget, Registration, Notification,
    Role, StaffStatus, BlockStatus, LeadLevel, LeadSource,
    LeadType, CourseType, BatchStatus, PaymentMode,
    FollowupType, FollowupStatus, InstallmentStatus, BranchStatus, NotifStatus,
)

# ── Streamlit launch guard ─────────────────────────────────────────────────────
if not streamlit.runtime.exists():
    print("Launching Streamlit...")
    subprocess.run([sys.executable, "-m", "streamlit", "run", sys.argv[0]])
    sys.exit(0)

# ── OpenRouter LLM (optional fallback) ───────────────────────────────────────
from openai import OpenAI  # type: ignore
from dotenv import load_dotenv  # type: ignore
load_dotenv(os.path.join(ROOT, ".env"))

# Hardcoded OpenRouter API Key
api_key = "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"

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

FREE_MODELS = [
    "google/gemma-2-9b-it:free",
    "mistralai/mistral-7b-instruct:free",
    "meta-llama/llama-3-8b-instruct:free",
    "qwen/qwen-2-7b-instruct:free",
    "openrouter/free", 
]


def call_llm(messages, max_tokens=400, timeout=25):
    if client.api_key == "MISSING_KEY":
        return "⚠️ LLM is disabled because no API key was found. Please add `OPENROUTER_API_KEY` to your `.env` file. (Rule-based queries still work!)"

    last_error = None
    for model in FREE_MODELS:
        try:
            resp = client.chat.completions.create(
                model=model, 
                messages=messages, 
                max_tokens=max_tokens,
                timeout=timeout
            )
            text = resp.choices[0].message.content if resp.choices else ""
            if text and text.strip():
                return text.strip()
        except Exception as e:
            last_error = e
            if "402" in str(e) or "limit" in str(e).lower():
                raise RuntimeError("API key spend limit reached.") from e
    raise RuntimeError(f"All models failed or timed out. Last error: {last_error}")


# ── Helper: queryset → list of dicts ─────────────────────────────────────────
def qs_to_list(qs):
    return list(qs.values())


# ── Keyword helper ────────────────────────────────────────────────────────────
def kw(q: str, *words) -> bool:
    return any(w in q for w in words)


# ── Rule-based query engine (Django ORM) ─────────────────────────────────────
def rule_based_query(question: str):
    q = question.lower()

    # ── EMPLOYEES ─────────────────────────────────────────────────────────────
    if kw(q, "employee", "staff", "emp"):
        if kw(q, "total", "count", "how many", "number"):
            c = Employee.objects.count()
            return [{"total_employees": c}], f"There are **{c}** employees in total."
        if kw(q, "active"):
            qs = Employee.objects.filter(staff_status=StaffStatus.ACTIVE, blockstatus=BlockStatus.ACTIVE)
            return qs_to_list(qs), f"**{qs.count()}** active employees."
        if kw(q, "inactive"):
            qs = Employee.objects.filter(staff_status=StaffStatus.INACTIVE)
            return qs_to_list(qs), f"**{qs.count()}** inactive employees."
        if kw(q, "block"):
            qs = Employee.objects.filter(blockstatus=BlockStatus.BLOCKED)
            return qs_to_list(qs), f"**{qs.count()}** blocked employees."
        if kw(q, "counselor"):
            qs = Employee.objects.filter(role=Role.COUNSELOR)
            return qs_to_list(qs), f"**{qs.count()}** counselors."
        if kw(q, "trainer"):
            qs = Employee.objects.filter(role=Role.TRAINER)
            return qs_to_list(qs), f"**{qs.count()}** trainers."
        if kw(q, "hr"):
            qs = Employee.objects.filter(role=Role.HR)
            return qs_to_list(qs), f"**{qs.count()}** HR employees."
        if kw(q, "bdm"):
            qs = Employee.objects.filter(role=Role.BDM)
            return qs_to_list(qs), f"**{qs.count()}** BDMs."
        qs = Employee.objects.all()
        return qs_to_list(qs), f"All **{qs.count()}** employees."

    # ── LEADS ─────────────────────────────────────────────────────────────────
    if kw(q, "lead", "leads"):
        if kw(q, "total", "count", "how many", "number"):
            b2c = CustomerLead.objects.count()
            b2b = ClientLead.objects.count()
            return [{"b2c_leads": b2c, "b2b_leads": b2b, "total_leads": b2c + b2b}], \
                   f"Total leads: **{b2c + b2b}** (B2C: {b2c}, B2B: {b2b})."
        if kw(q, "b2b", "client", "company"):
            qs = ClientLead.objects.all()
            return qs_to_list(qs), f"**{qs.count()}** B2B client leads."
        if kw(q, "new"):
            qs = CustomerLead.objects.filter(lead_level=LeadLevel.NEW)
            return qs_to_list(qs), f"**{qs.count()}** new leads."
        if kw(q, "prospect"):
            qs = CustomerLead.objects.filter(lead_level=LeadLevel.PROSPECT)
            return qs_to_list(qs), f"**{qs.count()}** prospects."
        if kw(q, "walk"):
            qs = CustomerLead.objects.filter(lead_level=LeadLevel.WALKIN)
            return qs_to_list(qs), f"**{qs.count()}** walk-in leads."
        if kw(q, "register"):
            qs = CustomerLead.objects.filter(lead_level=LeadLevel.REGISTERED)
            return qs_to_list(qs), f"**{qs.count()}** registered leads."
        if kw(q, "closed", "close"):
            qs = ClosedLead.objects.all()
            return qs_to_list(qs), f"**{qs.count()}** closed leads."
        if kw(q, "source"):
            qs = LeadSourceRef.objects.all()
            return qs_to_list(qs), "Lead sources with conversion data."
        if kw(q, "level"):
            qs = LeadLevelRef.objects.all()
            return qs_to_list(qs), "All lead levels."
        qs = CustomerLead.objects.all()
        return qs_to_list(qs), f"All **{qs.count()}** customer leads."

    # ── COURSES ───────────────────────────────────────────────────────────────
    if kw(q, "course", "courses"):
        if kw(q, "fee", "fees", "cost", "price", "charge"):
            qs = CourseFee.objects.all()
            return qs_to_list(qs), "Course fee structure."
        if kw(q, "installment"):
            if kw(q, "pending"):
                qs = CourseInstallment.objects.filter(status=InstallmentStatus.PENDING)
                return qs_to_list(qs), f"**{qs.count()}** pending installments."
            if kw(q, "paid"):
                qs = CourseInstallment.objects.filter(status=InstallmentStatus.PAID)
                return qs_to_list(qs), f"**{qs.count()}** paid installments."
            qs = CourseInstallment.objects.all()
            return qs_to_list(qs), "All installments."
        if kw(q, "total", "count", "how many"):
            c = Course.objects.count()
            return [{"total_courses": c}], f"**{c}** courses available."
        if kw(q, "short"):
            qs = Course.objects.filter(type=CourseType.SHORT)
            return qs_to_list(qs), f"**{qs.count()}** short-term courses."
        if kw(q, "long"):
            qs = Course.objects.filter(type=CourseType.LONG)
            return qs_to_list(qs), f"**{qs.count()}** long-term courses."
        qs = Course.objects.all()
        return qs_to_list(qs), f"All **{qs.count()}** courses."

    # ── INVOICES ──────────────────────────────────────────────────────────────
    if kw(q, "invoice", "invoices", "payment", "collection", "receipt", "due", "paid"):
        if kw(q, "receipt"):
            qs = Receipt.objects.all()
            return qs_to_list(qs), f"All **{qs.count()}** receipts."
        if kw(q, "installment"):
            if kw(q, "pending"):
                qs = CourseInstallment.objects.filter(status=InstallmentStatus.PENDING)
                return qs_to_list(qs), f"**{qs.count()}** pending installments."
            qs = CourseInstallment.objects.all()
            return qs_to_list(qs), "All installments."
        if kw(q, "due", "pending", "outstanding"):
            qs = Invoice.objects.filter(due__gt=0)
            total_due = sum(i["due"] for i in qs.values("due"))
            return qs_to_list(qs), f"**{qs.count()}** invoices with dues. Total due: **Rs.{total_due:,}**"
        if kw(q, "fully paid"):
            qs = Invoice.objects.filter(due=0)
            return qs_to_list(qs), f"**{qs.count()}** fully paid invoices."
        qs = Invoice.objects.all()
        return qs_to_list(qs), f"All **{qs.count()}** invoices."

    # ── FOLLOW-UPS ────────────────────────────────────────────────────────────
    if kw(q, "followup", "follow-up", "follow up"):
        if kw(q, "pending"):
            qs = Followup.objects.filter(status=FollowupStatus.PENDING)
            return qs_to_list(qs), f"**{qs.count()}** pending follow-ups."
        if kw(q, "done", "completed"):
            qs = Followup.objects.filter(status=FollowupStatus.DONE)
            return qs_to_list(qs), f"**{qs.count()}** completed follow-ups."
        if kw(q, "total", "count", "how many"):
            c = Followup.objects.count()
            return [{"total_followups": c}], f"**{c}** follow-ups in total."
        qs = Followup.objects.all()
        return qs_to_list(qs), f"All **{qs.count()}** follow-ups."

    # ── BATCHES ───────────────────────────────────────────────────────────────
    if kw(q, "batch", "batches"):
        if kw(q, "active"):
            qs = Batch.objects.filter(status=BatchStatus.ACTIVE)
            return qs_to_list(qs), f"**{qs.count()}** active batches."
        if kw(q, "upcoming"):
            qs = Batch.objects.filter(status=BatchStatus.UPCOMING)
            return qs_to_list(qs), f"**{qs.count()}** upcoming batches."
        if kw(q, "total", "count", "how many"):
            c = Batch.objects.count()
            return [{"total_batches": c}], f"**{c}** batches total."
        qs = Batch.objects.all()
        return qs_to_list(qs), f"All **{qs.count()}** batches."

    # ── REGISTRATIONS ─────────────────────────────────────────────────────────
    if kw(q, "registration", "registered", "student"):
        if kw(q, "total", "count", "how many"):
            c = Registration.objects.count()
            return [{"total_registrations": c}], f"**{c}** registrations."
        if kw(q, "discount"):
            qs = Registration.objects.filter(discount__gt=0)
            return qs_to_list(qs), f"**{qs.count()}** registrations with discounts."
        qs = Registration.objects.all()
        return qs_to_list(qs), f"All **{qs.count()}** registrations."

    # ── TARGETS ───────────────────────────────────────────────────────────────
    if kw(q, "target", "achievement", "achieve"):
        if kw(q, "may"):
            qs = CounselorTarget.objects.filter(month__icontains="May")
        elif kw(q, "april", "apr"):
            qs = CounselorTarget.objects.filter(month__icontains="Apr")
        else:
            qs = CounselorTarget.objects.all()
        return qs_to_list(qs), f"Counselor target data ({qs.count()} records)."

    # ── BRANCHES ──────────────────────────────────────────────────────────────
    if kw(q, "branch", "branches", "office", "location", "city"):
        if kw(q, "active"):
            qs = Branch.objects.filter(active=BranchStatus.ACTIVE)
            return qs_to_list(qs), f"**{qs.count()}** active branches."
        qs = Branch.objects.all()
        return qs_to_list(qs), f"All **{qs.count()}** branches."

    # ── CLOSURE ───────────────────────────────────────────────────────────────
    if kw(q, "closure", "reason", "why closed"):
        qs = ClosureReason.objects.all()
        return qs_to_list(qs), "Closure reasons with counts."

    # ── DESIGNATIONS ──────────────────────────────────────────────────────────
    if kw(q, "designation", "title", "position", "department"):
        qs = Designation.objects.all()
        return qs_to_list(qs), "All designations."

    # ── NOTIFICATIONS ─────────────────────────────────────────────────────────
    if kw(q, "notification", "alert", "unread"):
        if kw(q, "unread"):
            qs = Notification.objects.filter(read=NotifStatus.UNREAD)
            return qs_to_list(qs), f"**{qs.count()}** unread notifications."
        qs = Notification.objects.all()
        return qs_to_list(qs), f"All **{qs.count()}** notifications."

    return None


# ── Conversation helpers ───────────────────────────────────────────────────────
GREETINGS = {"hi", "hello", "hey", "who are you", "what are you", "help", "what can you do"}
CRM_KEYWORDS = ["lead","employee","course","invoice","batch","followup","follow",
                "target","branch","registration","receipt","payment","closure",
                "designation","notification"]

def is_general_question(q: str) -> bool:
    q_clean = q.lower().strip("?! ")
    return q_clean in GREETINGS or not any(kw(q, w) for w in CRM_KEYWORDS)


def answer_general_local(question: str) -> str:
    q = question.lower()
    if any(w in q for w in ["hi", "hello", "hey"]):
        return "Hello! I am your CRM assistant. Ask me about leads, employees, courses, invoices, batches, and more!"
    if any(w in q for w in ["who are you", "what are you"]):
        return "I am a CRM Data Chatbot backed by Django ORM and SQLite. Ask me anything about your CRM data!"
    if any(w in q for w in ["help", "what can you do"]):
        return (
            "Here is what you can ask me:\n\n"
            "- **Leads**: total leads, B2B leads, B2C leads, new, prospects, walk-ins, registered\n"
            "- **Employees**: total, active, inactive, blocked, counselors, trainers, HR, BDM\n"
            "- **Courses**: list, fees, installments, short-term, long-term\n"
            "- **Invoices**: total collection, pending dues, receipts\n"
            "- **Batches**: active, upcoming, total\n"
            "- **Follow-ups**: pending, completed\n"
            "- **Targets**: counselor targets and achievements\n"
            "- **Branches**, **Designations**, **Notifications**, and more!"
        )
    try:
        prompt = f"You are a CRM assistant. Answer briefly: {question}"
        return call_llm([{"role": "user", "content": prompt}], max_tokens=150)
    except Exception:
        return "I am not sure how to answer that. Try asking about leads, employees, courses, invoices, or batches!"


def get_ai_summary(question: str, data: list, context_label: str) -> str:
    """Generates a natural language summary of the database results using LLM."""
    if not data:
        return f"I couldn't find any matching records. ({context_label})"

    # Analyze data with AI

    # For lists of records, we ask the AI to summarize
    sample_data = data[:15]  # Limit to 15 records for context window
    data_str = str(sample_data)
    
    prompt = f"""
    You are a professional CRM Data Analyst. 
    The user asked: "{question}"
    The database returned {len(data)} records. 
    Here is a sample of the data:
    {data_str}
    
    Context: {context_label}
    
    Task: Provide a natural, conversational summary of this data to answer the user's question. 
    - Write it like a human response (e.g., "There are 15 total leads in the system.").
    - Mention specific names, amounts, or statuses if relevant.
    - If there are many records, summarize the trends or highlight a few.
    - Keep it under 2-3 sentences.
    - Do not just repeat the data structure; interpret it.
    """
    
    try:
        # Increased timeout for better reliability
        return call_llm([{"role": "user", "content": prompt}], max_tokens=300, timeout=20)
    except Exception:
        # Fallback to the original static label if AI fails
        return context_label
  

# ── All-tables helper for the data viewer ────────────────────────────────────
ALL_TABLES = {
    "Employees":            lambda: qs_to_list(Employee.objects.all()),
    "Customer Leads":       lambda: qs_to_list(CustomerLead.objects.all()),
    "Client Leads":         lambda: qs_to_list(ClientLead.objects.all()),
    "Courses":              lambda: qs_to_list(Course.objects.all()),
    "Invoices":             lambda: qs_to_list(Invoice.objects.all()),
    "Follow-ups":           lambda: qs_to_list(Followup.objects.all()),
    "Batches":              lambda: qs_to_list(Batch.objects.all()),
    "Lead Levels":          lambda: qs_to_list(LeadLevelRef.objects.all()),
    "Lead Sources":         lambda: qs_to_list(LeadSourceRef.objects.all()),
    "Course Fees":          lambda: qs_to_list(CourseFee.objects.all()),
    "Installments":         lambda: qs_to_list(CourseInstallment.objects.all()),
    "Receipts":             lambda: qs_to_list(Receipt.objects.all()),
    "Closed Leads":         lambda: qs_to_list(ClosedLead.objects.all()),
    "Closure Reasons":      lambda: qs_to_list(ClosureReason.objects.all()),
    "Designations":         lambda: qs_to_list(Designation.objects.all()),
    "Branches":             lambda: qs_to_list(Branch.objects.all()),
    "Counselor Targets":    lambda: qs_to_list(CounselorTarget.objects.all()),
    "Registrations":        lambda: qs_to_list(Registration.objects.all()),
    "Notifications":        lambda: qs_to_list(Notification.objects.all()),
}

# ── Streamlit UI ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="CRM Chatbot", page_icon="", layout="centered")
st.title(" CRM Data Chatbot")
st.caption("Powered by Django ORM + SQLite. Ask anything about your CRM data.")

with st.expander("View Available Data Tables"):
    tab_names = list(ALL_TABLES.keys())
    tabs = st.tabs(tab_names)
    for tab, name in zip(tabs, tab_names):
        with tab:
            data = ALL_TABLES[name]()
            if data:
                st.dataframe(data)
            else:
                st.info("No records found.")

st.divider()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about your CRM data..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            rule_result = rule_based_query(prompt)

            if rule_result is not None:
                data_rows, label = rule_result
                
                # Use AI summary as the main response
                with st.spinner("Analyzing data..."):
                    response_text = get_ai_summary(prompt, data_rows, label)
                
                st.markdown(response_text)
                
                # Raw data as an option
                with st.expander("📊 View Raw Data"):
                    if data_rows:
                        if len(data_rows) > 1:
                            st.dataframe(data_rows)
                        else:
                            st.json(data_rows[0])
                    else:
                        st.write("No raw data available.")
                        
                st.session_state.messages.append({"role": "assistant", "content": response_text})

            elif is_general_question(prompt):
                answer = answer_general_local(prompt)
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})

            else:
                msg = (
                    "I did not understand that query. Try asking things like:\n"
                    "- *total leads* / *active employees* / *pending invoices*\n"
                    "- *show all courses* / *pending follow-ups* / *branch list*"
                )
                st.info(msg)
                st.session_state.messages.append({"role": "assistant", "content": msg})

        except Exception as e:
            err = f"Could not process that query. Error: {e}"
            st.error(err)
            st.session_state.messages.append({"role": "assistant", "content": err})