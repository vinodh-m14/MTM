# django_crm/crm_app/management/commands/seed_data.py
# Run with: python -m django seed_data --settings=django_crm.settings
from django.core.management.base import BaseCommand
from django_crm.crm_app.models import (
    Role, StaffStatus, BlockStatus,
    LeadLevel, LeadSource, LeadType, CourseType,
    BatchStatus, PaymentMode, FollowupType, FollowupStatus,
    InstallmentStatus, BranchStatus, NotifStatus,
    Employee, CustomerLead, ClientLead, Course, Invoice,
    Followup, Batch, LeadLevelRef, LeadSourceRef, CourseFee,
    CourseInstallment, Receipt, ClosedLead, ClosureReason,
    Designation, Branch, CounselorTarget, Registration, Notification,
)


class Command(BaseCommand):
    help = "Seed the CRM database with dummy data"

    def handle(self, *args, **kwargs):
        self.stdout.write("Seeding CRM data...")

        # ── Employees ─────────────────────────────────────────────────────────
        employees = [
            ("EMP001","John",   "Doe",   "john.doe@crm.com",   "john.doe",   Role.COUNSELOR, StaffStatus.ACTIVE,   BlockStatus.ACTIVE),
            ("EMP002","Jane",   "Smith", "jane.smith@crm.com",  "jane.smith",  Role.COUNSELOR, StaffStatus.ACTIVE,   BlockStatus.ACTIVE),
            ("EMP003","Ravi",   "Kumar", "ravi.kumar@crm.com",  "ravi.kumar",  Role.TRAINER,   StaffStatus.ACTIVE,   BlockStatus.ACTIVE),
            ("EMP004","Priya",  "Nair",  "priya.nair@crm.com",  "priya.nair",  Role.HR,        StaffStatus.ACTIVE,   BlockStatus.ACTIVE),
            ("EMP005","Amit",   "Verma", "amit.verma@crm.com",  "amit.verma",  Role.BDM,       StaffStatus.ACTIVE,   BlockStatus.ACTIVE),
            ("EMP006","Sara",   "Jones", "sara.jones@crm.com",  "sara.jones",  Role.COUNSELOR, StaffStatus.INACTIVE, BlockStatus.ACTIVE),
            ("EMP007","Michael","Lee",   "michael.lee@crm.com", "michael.lee", Role.TRAINER,   StaffStatus.ACTIVE,   BlockStatus.ACTIVE),
            ("EMP008","Deepa",  "Mehta", "deepa.mehta@crm.com", "deepa.mehta", Role.COUNSELOR, StaffStatus.ACTIVE,   BlockStatus.BLOCKED),
            ("EMP009","Carlos", "Ruiz",  "carlos.ruiz@crm.com", "carlos.ruiz", Role.BDM,       StaffStatus.ACTIVE,   BlockStatus.ACTIVE),
            ("EMP010","Lisa",   "Wang",  "lisa.wang@crm.com",   "lisa.wang",   Role.HR,        StaffStatus.ACTIVE,   BlockStatus.ACTIVE),
        ]
        for eid, fn, ln, email, uname, role, ss, bs in employees:
            Employee.objects.get_or_create(emp_id=eid, defaults=dict(
                first_name=fn, last_name=ln, email=email,
                username=uname, role=role, staff_status=ss, blockstatus=bs))

        emp = lambda eid: Employee.objects.get(emp_id=eid)

        # ── Batches (needed before Registration FK) ────────────────────────────
        batches = [
            ("BAT001","Python Basics",      "EMP003","2025-05-10","2025-07-05", BatchStatus.ACTIVE,   18),
            ("BAT002","Data Science",       "EMP003","2025-04-01","2025-09-27", BatchStatus.ACTIVE,   22),
            ("BAT003","Java Development",   "EMP007","2025-05-15","2025-08-09", BatchStatus.UPCOMING, 15),
            ("BAT004","Full Stack Web Dev", "EMP007","2025-03-01","2025-10-25", BatchStatus.ACTIVE,   12),
            ("BAT005","Machine Learning",   "EMP003","2025-06-01","2025-10-25", BatchStatus.UPCOMING,  9),
        ]
        for bid, course, tr, sd, ed, status, students in batches:
            Batch.objects.get_or_create(batch_id=bid, defaults=dict(
                course=course, trainer=emp(tr), start_date=sd, end_date=ed,
                status=status, students=students))

        # ── Customer Leads (B2C) ──────────────────────────────────────────────
        b2c = [
            (1, "Alice Brown","9876543210","alice@gmail.com","Python",      LeadSource.WEBSITE,  LeadLevel.NEW,        "EMP001","2025-05-01"),
            (2, "Bob Martin", "9876543211","bob@gmail.com",  "Data Science",LeadSource.REFERRAL, LeadLevel.PROSPECT,   "EMP002","2025-05-02"),
            (3, "Clara White","9876543212","clara@gmail.com","Java",        LeadSource.WALKIN,   LeadLevel.WALKIN,     "EMP001","2025-05-03"),
            (4, "David Black","9876543213","david@gmail.com","Python",      LeadSource.WEBSITE,  LeadLevel.REGISTERED, "EMP002","2025-05-04"),
            (5, "Eva Green",  "9876543214","eva@gmail.com",  "Full Stack",  LeadSource.SOCIAL,   LeadLevel.NEW,        "EMP001","2025-05-05"),
            (6, "Frank Miles","9876543215","frank@gmail.com","Data Science",LeadSource.WEBSITE,  LeadLevel.PROSPECT,   "EMP002","2025-05-06"),
            (7, "Grace Hill", "9876543216","grace@gmail.com","Java",        LeadSource.REFERRAL, LeadLevel.WALKIN,     "EMP001","2025-05-07"),
            (8, "Henry Ford", "9876543217","henry@gmail.com","Python",      LeadSource.WALKIN,   LeadLevel.REGISTERED, "EMP002","2025-05-08"),
            (9, "Irene Stone","9876543218","irene@gmail.com","Full Stack",  LeadSource.WEBSITE,  LeadLevel.NEW,        "EMP001","2025-05-09"),
            (10,"Jake Long",  "9876543219","jake@gmail.com", "Data Science",LeadSource.SOCIAL,   LeadLevel.PROSPECT,   "EMP002","2025-05-10"),
        ]
        for lid, name, phone, email, course, source, level, counselor, date in b2c:
            CustomerLead.objects.get_or_create(lead_id=lid, defaults=dict(
                name=name, phone=phone, email=email, course=course,
                source=source, lead_level=level, counselor=emp(counselor), date=date))

        # ── Client Leads (B2B) ────────────────────────────────────────────────
        b2b = [
            (101,"TechCorp",   "Mr. Roy",   "9811000001","Web Dev",     LeadSource.WEBSITE, LeadLevel.NEW,        "EMP005","2025-05-01"),
            (102,"DataInc",    "Ms. Patel", "9811000002","Data Science",LeadSource.REFERRAL,LeadLevel.PROSPECT,   "EMP009","2025-05-02"),
            (103,"CloudBase",  "Mr. Singh", "9811000003","Cloud",       LeadSource.WALKIN,  LeadLevel.WALKIN,     "EMP005","2025-05-03"),
            (104,"FinTech Ltd","Ms. Sharma","9811000004","Full Stack",  LeadSource.SOCIAL,  LeadLevel.REGISTERED, "EMP009","2025-05-04"),
            (105,"RetailHub",  "Mr. Khan",  "9811000005","Python",      LeadSource.WEBSITE, LeadLevel.NEW,        "EMP005","2025-05-05"),
        ]
        for lid, company, contact, phone, service, source, level, bdm, date in b2b:
            ClientLead.objects.get_or_create(lead_id=lid, defaults=dict(
                company=company, contact=contact, phone=phone, service=service,
                source=source, lead_level=level, bdm=emp(bdm), date=date))

        # ── Courses ───────────────────────────────────────────────────────────
        courses = [
            (1,"Python Basics",     CourseType.SHORT,8, 12000,"EMP003"),
            (2,"Data Science",      CourseType.LONG, 24,45000,"EMP003"),
            (3,"Java Development",  CourseType.SHORT,12,18000,"EMP007"),
            (4,"Full Stack Web Dev",CourseType.LONG, 32,60000,"EMP007"),
            (5,"Machine Learning",  CourseType.LONG, 20,50000,"EMP003"),
            (6,"Cloud Computing",   CourseType.SHORT,10,20000,"EMP007"),
        ]
        for cid, name, ctype, dur, fee, trainer in courses:
            Course.objects.get_or_create(course_id=cid, defaults=dict(
                name=name, type=ctype, duration_weeks=dur, fee=fee, trainer=emp(trainer)))

        # ── Invoices ──────────────────────────────────────────────────────────
        invoices = [
            ("INV001","David Black","Python Basics",   12000,12000,0,    PaymentMode.ONLINE,"2025-05-04"),
            ("INV002","Henry Ford", "Python Basics",   12000,6000, 6000, PaymentMode.CASH,  "2025-05-08"),
            ("INV003","Alice Brown","Data Science",    45000,20000,25000,PaymentMode.CHEQUE,"2025-05-01"),
            ("INV004","Bob Martin", "Data Science",    45000,45000,0,    PaymentMode.ONLINE,"2025-05-02"),
            ("INV005","Clara White","Java Development",18000,9000, 9000, PaymentMode.CASH,  "2025-05-03"),
        ]
        for iid, customer, course, amount, paid, due, mode, date in invoices:
            Invoice.objects.get_or_create(invoice_id=iid, defaults=dict(
                customer=customer, course=course, amount=amount,
                paid=paid, due=due, payment_mode=mode, date=date))

        # ── Follow-ups ────────────────────────────────────────────────────────
        followups = [
            (1,"Alice Brown","EMP001","2025-05-10",FollowupType.CALL,  FollowupStatus.DONE,   "Interested in Python"),
            (2,"Bob Martin", "EMP002","2025-05-11",FollowupType.EMAIL, FollowupStatus.DONE,   "Wants demo class"),
            (3,"Clara White","EMP001","2025-05-12",FollowupType.CALL,  FollowupStatus.PENDING,"Not reachable"),
            (4,"Eva Green",  "EMP001","2025-05-13",FollowupType.WALKIN,FollowupStatus.DONE,   "Visited office"),
            (5,"Frank Miles","EMP002","2025-05-14",FollowupType.CALL,  FollowupStatus.PENDING,"Call back tomorrow"),
        ]
        for fid, lead, counselor, date, ftype, status, remark in followups:
            Followup.objects.get_or_create(followup_id=fid, defaults=dict(
                lead=lead, counselor=emp(counselor), date=date,
                type=ftype, status=status, remark=remark))

        # ── Lead Levels ───────────────────────────────────────────────────────
        levels = [
            (1,LeadLevel.NEW,       "Freshly added, not yet contacted"),
            (2,LeadLevel.PROSPECT,  "Contacted and showed interest"),
            (3,LeadLevel.WALKIN,    "Visited the office"),
            (4,LeadLevel.REGISTERED,"Converted and registered"),
            (5,LeadLevel.CLOSED,    "Closed without registration"),
        ]
        for lid, name, desc in levels:
            LeadLevelRef.objects.get_or_create(level_id=lid, defaults=dict(name=name, description=desc))

        # ── Lead Sources ──────────────────────────────────────────────────────
        sources = [
            (1,"Website",      45,12),(2,"Referral",      30,18),
            (3,"Walk-in",      20,10),(4,"Social Media",  35,8),
            (5,"Email Campaign",15,4),(6,"Cold Call",     10,2),
        ]
        for sid, name, lc, conv in sources:
            LeadSourceRef.objects.get_or_create(source_id=sid, defaults=dict(name=name,leads_count=lc,conversions=conv))

        # ── Course Fees ───────────────────────────────────────────────────────
        fees = [
            (1,"Python Basics",     12000,1000,500, 18),
            (2,"Data Science",      45000,2000,3000,18),
            (3,"Java Development",  18000,1500,1000,18),
            (4,"Full Stack Web Dev",60000,3000,5000,18),
            (5,"Machine Learning",  50000,2500,4000,18),
            (6,"Cloud Computing",   20000,1000,1500,18),
        ]
        for fid, course, total, reg, disc, gst in fees:
            CourseFee.objects.get_or_create(fee_id=fid, defaults=dict(
                course=course,total_fee=total,registration_fee=reg,discount_available=disc,gst_percent=gst))

        # ── Course Installments ───────────────────────────────────────────────
        installments = [
            (1,"INV002","Henry Ford", "Python Basics",   1,6000, "2025-05-08","2025-05-08",InstallmentStatus.PAID),
            (2,"INV002","Henry Ford", "Python Basics",   2,6000, "2025-06-08",None,         InstallmentStatus.PENDING),
            (3,"INV003","Alice Brown","Data Science",    1,20000,"2025-05-01","2025-05-01",InstallmentStatus.PAID),
            (4,"INV003","Alice Brown","Data Science",    2,15000,"2025-06-01",None,         InstallmentStatus.PENDING),
            (5,"INV003","Alice Brown","Data Science",    3,10000,"2025-07-01",None,         InstallmentStatus.PENDING),
            (6,"INV005","Clara White","Java Development",1,9000, "2025-05-03","2025-05-03",InstallmentStatus.PAID),
            (7,"INV005","Clara White","Java Development",2,9000, "2025-06-03",None,         InstallmentStatus.PENDING),
        ]
        for iid, inv_id, cust, course, no, amount, due, paid, status in installments:
            CourseInstallment.objects.get_or_create(installment_id=iid, defaults=dict(
                invoice_id=inv_id, customer=cust, course=course, installment_no=no,
                amount=amount, due_date=due, paid_date=paid, status=status))

        # ── Receipts ──────────────────────────────────────────────────────────
        receipts = [
            ("RCP001","INV001","David Black",12000,PaymentMode.ONLINE,"2025-05-04","EMP002"),
            ("RCP002","INV002","Henry Ford", 6000, PaymentMode.CASH,  "2025-05-08","EMP001"),
            ("RCP003","INV003","Alice Brown",20000,PaymentMode.CHEQUE,"2025-05-01","EMP002"),
            ("RCP004","INV004","Bob Martin", 45000,PaymentMode.ONLINE,"2025-05-02","EMP001"),
            ("RCP005","INV005","Clara White",9000, PaymentMode.CASH,  "2025-05-03","EMP002"),
        ]
        for rid, inv_id, cust, amount, mode, date, col_by in receipts:
            Receipt.objects.get_or_create(receipt_id=rid, defaults=dict(
                invoice_id=inv_id, customer=cust, amount=amount,
                payment_mode=mode, date=date, collected_by=emp(col_by)))

        # ── Closed Leads ──────────────────────────────────────────────────────
        closed = [
            (1,"Tom Hardy",  LeadType.B2C,"Python Basics",  "Not Interested","EMP001","2025-05-06"),
            (2,"Nora Quinn", LeadType.B2C,"Data Science",   "Budget Issue",  "EMP002","2025-05-07"),
            (3,"SoftEdge Co",LeadType.B2B,"Full Stack",     "Went Elsewhere","EMP009","2025-05-09"),
            (4,"Paul Reed",  LeadType.B2C,"Java",           "Not Reachable", "EMP001","2025-05-10"),
            (5,"Mia Scott",  LeadType.B2C,"Cloud Computing","Not Interested","EMP002","2025-05-11"),
        ]
        for cid, name, ltype, course, reason, counselor, date in closed:
            ClosedLead.objects.get_or_create(closed_id=cid, defaults=dict(
                lead_name=name, lead_type=ltype, course=course,
                closure_reason=reason, counselor=emp(counselor), closed_date=date))

        # ── Closure Reasons ───────────────────────────────────────────────────
        reasons = [(1,"Not Interested",28),(2,"Budget Issue",15),(3,"Went Elsewhere",10),
                   (4,"Not Reachable",20),(5,"Course Not Found",5),(6,"Timing Issue",8)]
        for rid, reason, count in reasons:
            ClosureReason.objects.get_or_create(reason_id=rid, defaults=dict(reason=reason,count=count))

        # ── Designations ──────────────────────────────────────────────────────
        desigs = [(1,"Senior Counselor","Sales",3),(2,"Junior Counselor","Sales",2),
                  (3,"Senior Trainer","Training",2),(4,"HR Manager","HR",1),
                  (5,"HR Executive","HR",1),(6,"BDM","Business",2)]
        for did, title, dept, count in desigs:
            Designation.objects.get_or_create(designation_id=did, defaults=dict(title=title,department=dept,emp_count=count))

        # ── Branches ──────────────────────────────────────────────────────────
        branches = [
            (1,"Kochi Main","Kochi",    "Kerala",    "EMP004",BranchStatus.ACTIVE),
            (2,"Bangalore", "Bangalore","Karnataka", "EMP010",BranchStatus.ACTIVE),
            (3,"Chennai",   "Chennai",  "Tamil Nadu","EMP004",BranchStatus.ACTIVE),
            (4,"Hyderabad", "Hyderabad","Telangana", "EMP010",BranchStatus.INACTIVE),
        ]
        for bid, name, city, state, mgr, active in branches:
            Branch.objects.get_or_create(branch_id=bid, defaults=dict(
                name=name, city=city, state=state, manager=emp(mgr), active=active))

        # ── Counselor Targets ─────────────────────────────────────────────────
        targets = [
            (1,"EMP001","May 2025",20,17,10,8, 150000,132000),
            (2,"EMP002","May 2025",20,15,10,6, 150000,98000),
            (3,"EMP001","Apr 2025",18,18,9, 9, 130000,130000),
            (4,"EMP002","Apr 2025",18,12,9, 7, 130000,95000),
        ]
        for tid, counselor, month, wt, wa, rt, ra, ct, ca in targets:
            CounselorTarget.objects.get_or_create(target_id=tid, defaults=dict(
                counselor=emp(counselor), month=month, walkin_target=wt,
                walkin_achieved=wa, registration_target=rt, registration_achieved=ra,
                collection_target=ct, collection_achieved=ca))

        # ── Registrations ─────────────────────────────────────────────────────
        batch = lambda bid: Batch.objects.get(batch_id=bid)
        regs = [
            ("REG001","David Black","Python Basics",   "BAT001","2025-05-04","EMP002",12000,0),
            ("REG002","Henry Ford", "Python Basics",   "BAT001","2025-05-08","EMP001",12000,500),
            ("REG003","Alice Brown","Data Science",    "BAT002","2025-05-01","EMP002",45000,2000),
            ("REG004","Bob Martin", "Data Science",    "BAT002","2025-05-02","EMP001",45000,0),
            ("REG005","Clara White","Java Development","BAT003","2025-05-03","EMP002",18000,1000),
        ]
        for rid, student, course, bat, reg_date, counselor, fee, disc in regs:
            Registration.objects.get_or_create(reg_id=rid, defaults=dict(
                student=student, course=course, batch=batch(bat), reg_date=reg_date,
                counselor=emp(counselor), total_fee=fee, discount=disc))

        # ── Notifications ─────────────────────────────────────────────────────
        notifs = [
            (1,"New Lead Assigned",       "EMP001","2025-05-10",NotifStatus.READ),
            (2,"Follow-up Due Today",     "EMP002","2025-05-11",NotifStatus.UNREAD),
            (3,"Invoice Payment Received","EMP001","2025-05-12",NotifStatus.READ),
            (4,"Batch Starting Tomorrow", "EMP003","2025-05-14",NotifStatus.UNREAD),
            (5,"Target Achievement Alert","EMP002","2025-05-15",NotifStatus.UNREAD),
        ]
        for nid, title, recip, date, read in notifs:
            Notification.objects.get_or_create(notif_id=nid, defaults=dict(
                title=title, recipient=emp(recip), date=date, read=read))

        self.stdout.write(self.style.SUCCESS("Done! All CRM tables seeded."))