# crm_data.py - Seed data for all CRM tables.
# All field values use constants from crm_models.py — no raw strings.
# Edit this file to add/change records. crm_db.py loads this into SQLite.

from crm_models import (
    Role, StaffStatus, BlockStatus,
    LeadLevel, LeadSource, LeadType,
    CourseType, BatchStatus,
    PaymentMode, FollowupType, FollowupStatus,
    InstallmentStatus, BranchStatus, NotifStatus,
)

SEED_DATA = {

    "employees": [
        {"emp_id": "EMP001", "first_name": "John",    "last_name": "Doe",   "email": "john.doe@crm.com",    "username": "john.doe",    "role": Role.COUNSELOR, "staff_status": StaffStatus.ACTIVE,   "blockstatus": BlockStatus.ACTIVE},
        {"emp_id": "EMP002", "first_name": "Jane",    "last_name": "Smith", "email": "jane.smith@crm.com",  "username": "jane.smith",  "role": Role.COUNSELOR, "staff_status": StaffStatus.ACTIVE,   "blockstatus": BlockStatus.ACTIVE},
        {"emp_id": "EMP003", "first_name": "Ravi",    "last_name": "Kumar", "email": "ravi.kumar@crm.com",  "username": "ravi.kumar",  "role": Role.TRAINER,   "staff_status": StaffStatus.ACTIVE,   "blockstatus": BlockStatus.ACTIVE},
        {"emp_id": "EMP004", "first_name": "Priya",   "last_name": "Nair",  "email": "priya.nair@crm.com",  "username": "priya.nair",  "role": Role.HR,        "staff_status": StaffStatus.ACTIVE,   "blockstatus": BlockStatus.ACTIVE},
        {"emp_id": "EMP005", "first_name": "Amit",    "last_name": "Verma", "email": "amit.verma@crm.com",  "username": "amit.verma",  "role": Role.BDM,       "staff_status": StaffStatus.ACTIVE,   "blockstatus": BlockStatus.ACTIVE},
        {"emp_id": "EMP006", "first_name": "Sara",    "last_name": "Jones", "email": "sara.jones@crm.com",  "username": "sara.jones",  "role": Role.COUNSELOR, "staff_status": StaffStatus.INACTIVE, "blockstatus": BlockStatus.ACTIVE},
        {"emp_id": "EMP007", "first_name": "Michael", "last_name": "Lee",   "email": "michael.lee@crm.com", "username": "michael.lee", "role": Role.TRAINER,   "staff_status": StaffStatus.ACTIVE,   "blockstatus": BlockStatus.ACTIVE},
        {"emp_id": "EMP008", "first_name": "Deepa",   "last_name": "Mehta", "email": "deepa.mehta@crm.com", "username": "deepa.mehta", "role": Role.COUNSELOR, "staff_status": StaffStatus.ACTIVE,   "blockstatus": BlockStatus.BLOCKED},
        {"emp_id": "EMP009", "first_name": "Carlos",  "last_name": "Ruiz",  "email": "carlos.ruiz@crm.com", "username": "carlos.ruiz", "role": Role.BDM,       "staff_status": StaffStatus.ACTIVE,   "blockstatus": BlockStatus.ACTIVE},
        {"emp_id": "EMP010", "first_name": "Lisa",    "last_name": "Wang",  "email": "lisa.wang@crm.com",   "username": "lisa.wang",   "role": Role.HR,        "staff_status": StaffStatus.ACTIVE,   "blockstatus": BlockStatus.ACTIVE},
    ],

    "customer_leads": [
        {"lead_id": 1,  "name": "Alice Brown", "phone": "9876543210", "email": "alice@gmail.com",  "course": "Python",       "source": LeadSource.WEBSITE,  "lead_level": LeadLevel.NEW,        "counselor": "EMP001", "date": "2025-05-01"},
        {"lead_id": 2,  "name": "Bob Martin",  "phone": "9876543211", "email": "bob@gmail.com",    "course": "Data Science", "source": LeadSource.REFERRAL, "lead_level": LeadLevel.PROSPECT,   "counselor": "EMP002", "date": "2025-05-02"},
        {"lead_id": 3,  "name": "Clara White", "phone": "9876543212", "email": "clara@gmail.com",  "course": "Java",         "source": LeadSource.WALKIN,   "lead_level": LeadLevel.WALKIN,     "counselor": "EMP001", "date": "2025-05-03"},
        {"lead_id": 4,  "name": "David Black", "phone": "9876543213", "email": "david@gmail.com",  "course": "Python",       "source": LeadSource.WEBSITE,  "lead_level": LeadLevel.REGISTERED, "counselor": "EMP002", "date": "2025-05-04"},
        {"lead_id": 5,  "name": "Eva Green",   "phone": "9876543214", "email": "eva@gmail.com",    "course": "Full Stack",   "source": LeadSource.SOCIAL,   "lead_level": LeadLevel.NEW,        "counselor": "EMP001", "date": "2025-05-05"},
        {"lead_id": 6,  "name": "Frank Miles", "phone": "9876543215", "email": "frank@gmail.com",  "course": "Data Science", "source": LeadSource.WEBSITE,  "lead_level": LeadLevel.PROSPECT,   "counselor": "EMP002", "date": "2025-05-06"},
        {"lead_id": 7,  "name": "Grace Hill",  "phone": "9876543216", "email": "grace@gmail.com",  "course": "Java",         "source": LeadSource.REFERRAL, "lead_level": LeadLevel.WALKIN,     "counselor": "EMP001", "date": "2025-05-07"},
        {"lead_id": 8,  "name": "Henry Ford",  "phone": "9876543217", "email": "henry@gmail.com",  "course": "Python",       "source": LeadSource.WALKIN,   "lead_level": LeadLevel.REGISTERED, "counselor": "EMP002", "date": "2025-05-08"},
        {"lead_id": 9,  "name": "Irene Stone", "phone": "9876543218", "email": "irene@gmail.com",  "course": "Full Stack",   "source": LeadSource.WEBSITE,  "lead_level": LeadLevel.NEW,        "counselor": "EMP001", "date": "2025-05-09"},
        {"lead_id": 10, "name": "Jake Long",   "phone": "9876543219", "email": "jake@gmail.com",   "course": "Data Science", "source": LeadSource.SOCIAL,   "lead_level": LeadLevel.PROSPECT,   "counselor": "EMP002", "date": "2025-05-10"},
    ],

    "client_leads": [
        {"lead_id": 101, "company": "TechCorp",    "contact": "Mr. Roy",    "phone": "9811000001", "service": "Web Dev",      "source": LeadSource.WEBSITE,  "lead_level": LeadLevel.NEW,        "bdm": "EMP005", "date": "2025-05-01"},
        {"lead_id": 102, "company": "DataInc",     "contact": "Ms. Patel",  "phone": "9811000002", "service": "Data Science", "source": LeadSource.REFERRAL, "lead_level": LeadLevel.PROSPECT,   "bdm": "EMP009", "date": "2025-05-02"},
        {"lead_id": 103, "company": "CloudBase",   "contact": "Mr. Singh",  "phone": "9811000003", "service": "Cloud",        "source": LeadSource.WALKIN,   "lead_level": LeadLevel.WALKIN,     "bdm": "EMP005", "date": "2025-05-03"},
        {"lead_id": 104, "company": "FinTech Ltd", "contact": "Ms. Sharma", "phone": "9811000004", "service": "Full Stack",   "source": LeadSource.SOCIAL,   "lead_level": LeadLevel.REGISTERED, "bdm": "EMP009", "date": "2025-05-04"},
        {"lead_id": 105, "company": "RetailHub",   "contact": "Mr. Khan",   "phone": "9811000005", "service": "Python",       "source": LeadSource.WEBSITE,  "lead_level": LeadLevel.NEW,        "bdm": "EMP005", "date": "2025-05-05"},
    ],

    "courses": [
        {"course_id": 1, "name": "Python Basics",      "type": CourseType.SHORT, "duration_weeks": 8,  "fee": 12000, "trainer": "EMP003"},
        {"course_id": 2, "name": "Data Science",       "type": CourseType.LONG,  "duration_weeks": 24, "fee": 45000, "trainer": "EMP003"},
        {"course_id": 3, "name": "Java Development",   "type": CourseType.SHORT, "duration_weeks": 12, "fee": 18000, "trainer": "EMP007"},
        {"course_id": 4, "name": "Full Stack Web Dev", "type": CourseType.LONG,  "duration_weeks": 32, "fee": 60000, "trainer": "EMP007"},
        {"course_id": 5, "name": "Machine Learning",   "type": CourseType.LONG,  "duration_weeks": 20, "fee": 50000, "trainer": "EMP003"},
        {"course_id": 6, "name": "Cloud Computing",    "type": CourseType.SHORT, "duration_weeks": 10, "fee": 20000, "trainer": "EMP007"},
    ],

    "invoices": [
        {"invoice_id": "INV001", "customer": "David Black", "course": "Python Basics",    "amount": 12000, "paid": 12000, "due": 0,     "payment_mode": PaymentMode.ONLINE,  "date": "2025-05-04"},
        {"invoice_id": "INV002", "customer": "Henry Ford",  "course": "Python Basics",    "amount": 12000, "paid": 6000,  "due": 6000,  "payment_mode": PaymentMode.CASH,    "date": "2025-05-08"},
        {"invoice_id": "INV003", "customer": "Alice Brown", "course": "Data Science",     "amount": 45000, "paid": 20000, "due": 25000, "payment_mode": PaymentMode.CHEQUE,  "date": "2025-05-01"},
        {"invoice_id": "INV004", "customer": "Bob Martin",  "course": "Data Science",     "amount": 45000, "paid": 45000, "due": 0,     "payment_mode": PaymentMode.ONLINE,  "date": "2025-05-02"},
        {"invoice_id": "INV005", "customer": "Clara White", "course": "Java Development", "amount": 18000, "paid": 9000,  "due": 9000,  "payment_mode": PaymentMode.CASH,    "date": "2025-05-03"},
    ],

    "followups": [
        {"followup_id": 1, "lead": "Alice Brown", "counselor": "EMP001", "date": "2025-05-10", "type": FollowupType.CALL,   "status": FollowupStatus.DONE,    "remark": "Interested in Python"},
        {"followup_id": 2, "lead": "Bob Martin",  "counselor": "EMP002", "date": "2025-05-11", "type": FollowupType.EMAIL,  "status": FollowupStatus.DONE,    "remark": "Wants demo class"},
        {"followup_id": 3, "lead": "Clara White", "counselor": "EMP001", "date": "2025-05-12", "type": FollowupType.CALL,   "status": FollowupStatus.PENDING, "remark": "Not reachable"},
        {"followup_id": 4, "lead": "Eva Green",   "counselor": "EMP001", "date": "2025-05-13", "type": FollowupType.WALKIN, "status": FollowupStatus.DONE,    "remark": "Visited office"},
        {"followup_id": 5, "lead": "Frank Miles", "counselor": "EMP002", "date": "2025-05-14", "type": FollowupType.CALL,   "status": FollowupStatus.PENDING, "remark": "Call back tomorrow"},
    ],

    "batches": [
        {"batch_id": "BAT001", "course": "Python Basics",      "trainer": "EMP003", "start_date": "2025-05-10", "end_date": "2025-07-05", "status": BatchStatus.ACTIVE,   "students": 18},
        {"batch_id": "BAT002", "course": "Data Science",       "trainer": "EMP003", "start_date": "2025-04-01", "end_date": "2025-09-27", "status": BatchStatus.ACTIVE,   "students": 22},
        {"batch_id": "BAT003", "course": "Java Development",   "trainer": "EMP007", "start_date": "2025-05-15", "end_date": "2025-08-09", "status": BatchStatus.UPCOMING, "students": 15},
        {"batch_id": "BAT004", "course": "Full Stack Web Dev", "trainer": "EMP007", "start_date": "2025-03-01", "end_date": "2025-10-25", "status": BatchStatus.ACTIVE,   "students": 12},
        {"batch_id": "BAT005", "course": "Machine Learning",   "trainer": "EMP003", "start_date": "2025-06-01", "end_date": "2025-10-25", "status": BatchStatus.UPCOMING, "students": 9},
    ],

    "lead_levels": [
        {"level_id": 1, "name": LeadLevel.NEW,        "description": "Freshly added, not yet contacted"},
        {"level_id": 2, "name": LeadLevel.PROSPECT,   "description": "Contacted and showed interest"},
        {"level_id": 3, "name": LeadLevel.WALKIN,     "description": "Visited the office"},
        {"level_id": 4, "name": LeadLevel.REGISTERED, "description": "Converted and registered"},
        {"level_id": 5, "name": LeadLevel.CLOSED,     "description": "Closed without registration"},
    ],

    "lead_sources": [
        {"source_id": 1, "name": "Website",       "leads_count": 45, "conversions": 12},
        {"source_id": 2, "name": "Referral",       "leads_count": 30, "conversions": 18},
        {"source_id": 3, "name": "Walk-in",        "leads_count": 20, "conversions": 10},
        {"source_id": 4, "name": "Social Media",   "leads_count": 35, "conversions": 8},
        {"source_id": 5, "name": "Email Campaign", "leads_count": 15, "conversions": 4},
        {"source_id": 6, "name": "Cold Call",      "leads_count": 10, "conversions": 2},
    ],

    "course_fees": [
        {"fee_id": 1, "course": "Python Basics",      "total_fee": 12000, "registration_fee": 1000, "discount_available": 500,  "gst_percent": 18},
        {"fee_id": 2, "course": "Data Science",       "total_fee": 45000, "registration_fee": 2000, "discount_available": 3000, "gst_percent": 18},
        {"fee_id": 3, "course": "Java Development",   "total_fee": 18000, "registration_fee": 1500, "discount_available": 1000, "gst_percent": 18},
        {"fee_id": 4, "course": "Full Stack Web Dev", "total_fee": 60000, "registration_fee": 3000, "discount_available": 5000, "gst_percent": 18},
        {"fee_id": 5, "course": "Machine Learning",   "total_fee": 50000, "registration_fee": 2500, "discount_available": 4000, "gst_percent": 18},
        {"fee_id": 6, "course": "Cloud Computing",    "total_fee": 20000, "registration_fee": 1000, "discount_available": 1500, "gst_percent": 18},
    ],

    "course_installments": [
        {"installment_id": 1, "invoice_id": "INV002", "customer": "Henry Ford",  "course": "Python Basics",    "installment_no": 1, "amount": 6000,  "due_date": "2025-05-08", "paid_date": "2025-05-08", "status": InstallmentStatus.PAID},
        {"installment_id": 2, "invoice_id": "INV002", "customer": "Henry Ford",  "course": "Python Basics",    "installment_no": 2, "amount": 6000,  "due_date": "2025-06-08", "paid_date": None,          "status": InstallmentStatus.PENDING},
        {"installment_id": 3, "invoice_id": "INV003", "customer": "Alice Brown", "course": "Data Science",     "installment_no": 1, "amount": 20000, "due_date": "2025-05-01", "paid_date": "2025-05-01", "status": InstallmentStatus.PAID},
        {"installment_id": 4, "invoice_id": "INV003", "customer": "Alice Brown", "course": "Data Science",     "installment_no": 2, "amount": 15000, "due_date": "2025-06-01", "paid_date": None,          "status": InstallmentStatus.PENDING},
        {"installment_id": 5, "invoice_id": "INV003", "customer": "Alice Brown", "course": "Data Science",     "installment_no": 3, "amount": 10000, "due_date": "2025-07-01", "paid_date": None,          "status": InstallmentStatus.PENDING},
        {"installment_id": 6, "invoice_id": "INV005", "customer": "Clara White", "course": "Java Development", "installment_no": 1, "amount": 9000,  "due_date": "2025-05-03", "paid_date": "2025-05-03", "status": InstallmentStatus.PAID},
        {"installment_id": 7, "invoice_id": "INV005", "customer": "Clara White", "course": "Java Development", "installment_no": 2, "amount": 9000,  "due_date": "2025-06-03", "paid_date": None,          "status": InstallmentStatus.PENDING},
    ],

    "receipts": [
        {"receipt_id": "RCP001", "invoice_id": "INV001", "customer": "David Black", "amount": 12000, "payment_mode": PaymentMode.ONLINE,  "date": "2025-05-04", "collected_by": "EMP002"},
        {"receipt_id": "RCP002", "invoice_id": "INV002", "customer": "Henry Ford",  "amount": 6000,  "payment_mode": PaymentMode.CASH,    "date": "2025-05-08", "collected_by": "EMP001"},
        {"receipt_id": "RCP003", "invoice_id": "INV003", "customer": "Alice Brown", "amount": 20000, "payment_mode": PaymentMode.CHEQUE,  "date": "2025-05-01", "collected_by": "EMP002"},
        {"receipt_id": "RCP004", "invoice_id": "INV004", "customer": "Bob Martin",  "amount": 45000, "payment_mode": PaymentMode.ONLINE,  "date": "2025-05-02", "collected_by": "EMP001"},
        {"receipt_id": "RCP005", "invoice_id": "INV005", "customer": "Clara White", "amount": 9000,  "payment_mode": PaymentMode.CASH,    "date": "2025-05-03", "collected_by": "EMP002"},
    ],

    "closed_leads": [
        {"closed_id": 1, "lead_name": "Tom Hardy",   "lead_type": LeadType.B2C, "course": "Python Basics",   "closure_reason": "Not Interested", "counselor": "EMP001", "closed_date": "2025-05-06"},
        {"closed_id": 2, "lead_name": "Nora Quinn",  "lead_type": LeadType.B2C, "course": "Data Science",    "closure_reason": "Budget Issue",   "counselor": "EMP002", "closed_date": "2025-05-07"},
        {"closed_id": 3, "lead_name": "SoftEdge Co", "lead_type": LeadType.B2B, "course": "Full Stack",      "closure_reason": "Went Elsewhere", "counselor": "EMP009", "closed_date": "2025-05-09"},
        {"closed_id": 4, "lead_name": "Paul Reed",   "lead_type": LeadType.B2C, "course": "Java",            "closure_reason": "Not Reachable",  "counselor": "EMP001", "closed_date": "2025-05-10"},
        {"closed_id": 5, "lead_name": "Mia Scott",   "lead_type": LeadType.B2C, "course": "Cloud Computing", "closure_reason": "Not Interested", "counselor": "EMP002", "closed_date": "2025-05-11"},
    ],

    "closure_reasons": [
        {"reason_id": 1, "reason": "Not Interested",   "count": 28},
        {"reason_id": 2, "reason": "Budget Issue",     "count": 15},
        {"reason_id": 3, "reason": "Went Elsewhere",   "count": 10},
        {"reason_id": 4, "reason": "Not Reachable",    "count": 20},
        {"reason_id": 5, "reason": "Course Not Found", "count": 5},
        {"reason_id": 6, "reason": "Timing Issue",     "count": 8},
    ],

    "designations": [
        {"designation_id": 1, "title": "Senior Counselor", "department": "Sales",    "emp_count": 3},
        {"designation_id": 2, "title": "Junior Counselor", "department": "Sales",    "emp_count": 2},
        {"designation_id": 3, "title": "Senior Trainer",   "department": "Training", "emp_count": 2},
        {"designation_id": 4, "title": "HR Manager",       "department": "HR",       "emp_count": 1},
        {"designation_id": 5, "title": "HR Executive",     "department": "HR",       "emp_count": 1},
        {"designation_id": 6, "title": "BDM",              "department": "Business", "emp_count": 2},
    ],

    "branches": [
        {"branch_id": 1, "name": "Kochi Main", "city": "Kochi",     "state": "Kerala",     "manager": "EMP004", "active": BranchStatus.ACTIVE},
        {"branch_id": 2, "name": "Bangalore",  "city": "Bangalore", "state": "Karnataka",  "manager": "EMP010", "active": BranchStatus.ACTIVE},
        {"branch_id": 3, "name": "Chennai",    "city": "Chennai",   "state": "Tamil Nadu", "manager": "EMP004", "active": BranchStatus.ACTIVE},
        {"branch_id": 4, "name": "Hyderabad",  "city": "Hyderabad", "state": "Telangana",  "manager": "EMP010", "active": BranchStatus.INACTIVE},
    ],

    "counselor_targets": [
        {"target_id": 1, "counselor": "EMP001", "month": "May 2025", "walkin_target": 20, "walkin_achieved": 17, "registration_target": 10, "registration_achieved": 8, "collection_target": 150000, "collection_achieved": 132000},
        {"target_id": 2, "counselor": "EMP002", "month": "May 2025", "walkin_target": 20, "walkin_achieved": 15, "registration_target": 10, "registration_achieved": 6, "collection_target": 150000, "collection_achieved": 98000},
        {"target_id": 3, "counselor": "EMP001", "month": "Apr 2025", "walkin_target": 18, "walkin_achieved": 18, "registration_target": 9,  "registration_achieved": 9, "collection_target": 130000, "collection_achieved": 130000},
        {"target_id": 4, "counselor": "EMP002", "month": "Apr 2025", "walkin_target": 18, "walkin_achieved": 12, "registration_target": 9,  "registration_achieved": 7, "collection_target": 130000, "collection_achieved": 95000},
    ],

    "registrations": [
        {"reg_id": "REG001", "student": "David Black", "course": "Python Basics",    "batch": "BAT001", "reg_date": "2025-05-04", "counselor": "EMP002", "total_fee": 12000, "discount": 0},
        {"reg_id": "REG002", "student": "Henry Ford",  "course": "Python Basics",    "batch": "BAT001", "reg_date": "2025-05-08", "counselor": "EMP001", "total_fee": 12000, "discount": 500},
        {"reg_id": "REG003", "student": "Alice Brown", "course": "Data Science",     "batch": "BAT002", "reg_date": "2025-05-01", "counselor": "EMP002", "total_fee": 45000, "discount": 2000},
        {"reg_id": "REG004", "student": "Bob Martin",  "course": "Data Science",     "batch": "BAT002", "reg_date": "2025-05-02", "counselor": "EMP001", "total_fee": 45000, "discount": 0},
        {"reg_id": "REG005", "student": "Clara White", "course": "Java Development", "batch": "BAT003", "reg_date": "2025-05-03", "counselor": "EMP002", "total_fee": 18000, "discount": 1000},
    ],

    "notifications": [
        {"notif_id": 1, "title": "New Lead Assigned",        "recipient": "EMP001", "date": "2025-05-10", "read": NotifStatus.READ},
        {"notif_id": 2, "title": "Follow-up Due Today",      "recipient": "EMP002", "date": "2025-05-11", "read": NotifStatus.UNREAD},
        {"notif_id": 3, "title": "Invoice Payment Received", "recipient": "EMP001", "date": "2025-05-12", "read": NotifStatus.READ},
        {"notif_id": 4, "title": "Batch Starting Tomorrow",  "recipient": "EMP003", "date": "2025-05-14", "read": NotifStatus.UNREAD},
        {"notif_id": 5, "title": "Target Achievement Alert", "recipient": "EMP002", "date": "2025-05-15", "read": NotifStatus.UNREAD},
    ],
}