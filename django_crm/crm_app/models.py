from django.db import models


# ─────────────────────────────────────────────────────────────────────────────
# CHOICES  (Django TextChoices / IntegerChoices — single source of truth)
# ─────────────────────────────────────────────────────────────────────────────

class Role(models.TextChoices):
    COUNSELOR = "Counselor", "Counselor"
    TRAINER   = "Trainer",   "Trainer"
    HR        = "HR",        "HR"
    BDM       = "BDM",       "BDM"

class StaffStatus(models.IntegerChoices):
    ACTIVE   = 0, "Active"
    INACTIVE = 1, "Inactive"

class BlockStatus(models.IntegerChoices):
    ACTIVE  = 0, "Active"
    BLOCKED = 1, "Blocked"

class LeadLevel(models.TextChoices):
    NEW        = "New Lead",   "New Lead"
    PROSPECT   = "Prospect",   "Prospect"
    WALKIN     = "Walk-in",    "Walk-in"
    REGISTERED = "Registered", "Registered"
    CLOSED     = "Closed",     "Closed"

class LeadSource(models.TextChoices):
    WEBSITE  = "Website",  "Website"
    REFERRAL = "Referral", "Referral"
    WALKIN   = "Walk-in",  "Walk-in"
    SOCIAL   = "Social",   "Social"

class LeadType(models.TextChoices):
    B2C = "B2C", "B2C (Individual)"
    B2B = "B2B", "B2B (Company)"

class CourseType(models.TextChoices):
    SHORT = "Short Term", "Short Term"
    LONG  = "Long Term",  "Long Term"

class BatchStatus(models.TextChoices):
    ACTIVE    = "Active",    "Active"
    UPCOMING  = "Upcoming",  "Upcoming"
    COMPLETED = "Completed", "Completed"

class PaymentMode(models.TextChoices):
    ONLINE = "Online", "Online"
    CASH   = "Cash",   "Cash"
    CHEQUE = "Cheque", "Cheque"

class FollowupType(models.TextChoices):
    CALL   = "Call",    "Call"
    EMAIL  = "Email",   "Email"
    WALKIN = "Walk-in", "Walk-in"

class FollowupStatus(models.TextChoices):
    DONE    = "Done",    "Done"
    PENDING = "Pending", "Pending"

class InstallmentStatus(models.TextChoices):
    PAID    = "Paid",    "Paid"
    PENDING = "Pending", "Pending"

class BranchStatus(models.IntegerChoices):
    ACTIVE   = 1, "Active"
    INACTIVE = 0, "Inactive"

class NotifStatus(models.IntegerChoices):
    READ   = 1, "Read"
    UNREAD = 0, "Unread"


# ─────────────────────────────────────────────────────────────────────────────
# MODELS
# ─────────────────────────────────────────────────────────────────────────────

class Employee(models.Model):
    emp_id       = models.CharField(max_length=10,  primary_key=True,  help_text="Unique employee ID (e.g. EMP001)")
    first_name   = models.CharField(max_length=100,                    help_text="Employee first name")
    last_name    = models.CharField(max_length=100,  blank=True,        help_text="Employee last name")
    email        = models.EmailField(unique=True,                       help_text="Official work email")
    username     = models.CharField(max_length=100,  unique=True,       help_text="CRM login username")
    role         = models.CharField(max_length=20,   choices=Role.choices,        help_text="Role: Counselor | Trainer | HR | BDM")
    staff_status = models.IntegerField(choices=StaffStatus.choices, default=StaffStatus.ACTIVE, help_text="0=Active, 1=Inactive")
    blockstatus  = models.IntegerField(choices=BlockStatus.choices, default=BlockStatus.ACTIVE, help_text="0=Active, 1=Blocked")

    class Meta:
        db_table = "employees"
        verbose_name = "Employee"

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.emp_id})"


class CustomerLead(models.Model):
    lead_id    = models.AutoField(primary_key=True,                           help_text="Unique B2C lead ID")
    name       = models.CharField(max_length=200,                             help_text="Full name of the lead")
    phone      = models.CharField(max_length=20,  blank=True,                 help_text="Contact phone number")
    email      = models.EmailField(blank=True,                                help_text="Lead email address")
    course     = models.CharField(max_length=200, blank=True,                 help_text="Course the lead is interested in")
    source     = models.CharField(max_length=50,  choices=LeadSource.choices, help_text="Lead source: Website | Referral | Walk-in | Social")
    lead_level = models.CharField(max_length=20,  choices=LeadLevel.choices,  default=LeadLevel.NEW, help_text="Pipeline stage")
    counselor  = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, db_column="counselor", help_text="Assigned counselor")
    date       = models.DateField(null=True, blank=True,                      help_text="Date lead was added")

    class Meta:
        db_table = "customer_leads"
        verbose_name = "Customer Lead (B2C)"

    def __str__(self):
        return self.name


class ClientLead(models.Model):
    lead_id    = models.AutoField(primary_key=True,                           help_text="Unique B2B lead ID")
    company    = models.CharField(max_length=200,                             help_text="Company name")
    contact    = models.CharField(max_length=200, blank=True,                 help_text="Contact person name")
    phone      = models.CharField(max_length=20,  blank=True,                 help_text="Company phone")
    service    = models.CharField(max_length=200, blank=True,                 help_text="Service interested in")
    source     = models.CharField(max_length=50,  choices=LeadSource.choices, help_text="Lead source")
    lead_level = models.CharField(max_length=20,  choices=LeadLevel.choices,  default=LeadLevel.NEW, help_text="Pipeline stage")
    bdm        = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, db_column="bdm", help_text="Assigned BDM")
    date       = models.DateField(null=True, blank=True,                      help_text="Date lead was added")

    class Meta:
        db_table = "client_leads"
        verbose_name = "Client Lead (B2B)"

    def __str__(self):
        return self.company


class Course(models.Model):
    course_id      = models.AutoField(primary_key=True,                            help_text="Unique course ID")
    name           = models.CharField(max_length=200,                              help_text="Course name")
    type           = models.CharField(max_length=20, choices=CourseType.choices,   help_text="Short Term | Long Term")
    duration_weeks = models.IntegerField(null=True, blank=True,                    help_text="Duration in weeks")
    fee            = models.DecimalField(max_digits=10, decimal_places=2, null=True, help_text="Total course fee in INR")
    trainer        = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, db_column="trainer", help_text="Assigned trainer")

    class Meta:
        db_table = "courses"
        verbose_name = "Course"

    def __str__(self):
        return self.name


class Invoice(models.Model):
    invoice_id   = models.CharField(max_length=20, primary_key=True,               help_text="Unique invoice ID (e.g. INV001)")
    customer     = models.CharField(max_length=200,                                 help_text="Student / customer name")
    course       = models.CharField(max_length=200, blank=True,                     help_text="Course name")
    amount       = models.DecimalField(max_digits=10, decimal_places=2, default=0,  help_text="Total invoice amount")
    paid         = models.DecimalField(max_digits=10, decimal_places=2, default=0,  help_text="Amount paid so far")
    due          = models.DecimalField(max_digits=10, decimal_places=2, default=0,  help_text="Remaining due")
    payment_mode = models.CharField(max_length=20, choices=PaymentMode.choices, blank=True, help_text="Online | Cash | Cheque")
    date         = models.DateField(null=True, blank=True,                          help_text="Invoice date")

    class Meta:
        db_table = "invoices"
        verbose_name = "Invoice"

    def __str__(self):
        return f"{self.invoice_id} - {self.customer}"


class Followup(models.Model):
    followup_id = models.AutoField(primary_key=True,                                   help_text="Unique follow-up ID")
    lead        = models.CharField(max_length=200,                                     help_text="Lead name")
    counselor   = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, db_column="counselor", help_text="Assigned counselor")
    date        = models.DateField(null=True, blank=True,                              help_text="Follow-up date")
    type        = models.CharField(max_length=20, choices=FollowupType.choices,        help_text="Call | Email | Walk-in")
    status      = models.CharField(max_length=20, choices=FollowupStatus.choices,      help_text="Done | Pending")
    remark      = models.TextField(blank=True,                                         help_text="Follow-up notes")

    class Meta:
        db_table = "followups"
        verbose_name = "Follow-up"

    def __str__(self):
        return f"{self.lead} - {self.date}"


class Batch(models.Model):
    batch_id   = models.CharField(max_length=20, primary_key=True,               help_text="Unique batch ID (e.g. BAT001)")
    course     = models.CharField(max_length=200,                                 help_text="Course name")
    trainer    = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, db_column="trainer", help_text="Assigned trainer")
    start_date = models.DateField(null=True, blank=True,                          help_text="Batch start date")
    end_date   = models.DateField(null=True, blank=True,                          help_text="Expected end date")
    status     = models.CharField(max_length=20, choices=BatchStatus.choices,     help_text="Active | Upcoming | Completed")
    students   = models.IntegerField(default=0,                                   help_text="Number of students enrolled")

    class Meta:
        db_table = "batches"
        verbose_name = "Batch"

    def __str__(self):
        return f"{self.batch_id} - {self.course}"


class LeadLevelRef(models.Model):
    level_id    = models.AutoField(primary_key=True,                  help_text="Unique level ID")
    name        = models.CharField(max_length=50, unique=True,         help_text="Stage name")
    description = models.TextField(blank=True,                         help_text="Stage description")

    class Meta:
        db_table = "lead_levels"
        verbose_name = "Lead Level"

    def __str__(self):
        return self.name


class LeadSourceRef(models.Model):
    source_id   = models.AutoField(primary_key=True,     help_text="Unique source ID")
    name        = models.CharField(max_length=100, unique=True, help_text="Source name")
    leads_count = models.IntegerField(default=0,          help_text="Total leads from this source")
    conversions = models.IntegerField(default=0,          help_text="Leads that converted")

    class Meta:
        db_table = "lead_sources"
        verbose_name = "Lead Source"

    def __str__(self):
        return self.name


class CourseFee(models.Model):
    fee_id             = models.AutoField(primary_key=True,                          help_text="Unique fee ID")
    course             = models.CharField(max_length=200,                            help_text="Course name")
    total_fee          = models.DecimalField(max_digits=10, decimal_places=2,        help_text="Total course fee")
    registration_fee   = models.DecimalField(max_digits=10, decimal_places=2,        help_text="One-time registration fee")
    discount_available = models.DecimalField(max_digits=10, decimal_places=2, default=0, help_text="Max discount available")
    gst_percent        = models.DecimalField(max_digits=5,  decimal_places=2, default=18, help_text="GST %")

    class Meta:
        db_table = "course_fees"
        verbose_name = "Course Fee"

    def __str__(self):
        return self.course


class CourseInstallment(models.Model):
    installment_id = models.AutoField(primary_key=True,                                   help_text="Unique installment ID")
    invoice_id     = models.CharField(max_length=20,                                      help_text="Invoice ID")
    customer       = models.CharField(max_length=200, blank=True,                         help_text="Customer name")
    course         = models.CharField(max_length=200, blank=True,                         help_text="Course name")
    installment_no = models.IntegerField(null=True,                                       help_text="Installment number")
    amount         = models.DecimalField(max_digits=10, decimal_places=2,                 help_text="Installment amount")
    due_date       = models.DateField(null=True, blank=True,                              help_text="Due date")
    paid_date      = models.DateField(null=True, blank=True,                              help_text="Paid date (null if unpaid)")
    status         = models.CharField(max_length=20, choices=InstallmentStatus.choices,   help_text="Paid | Pending")

    class Meta:
        db_table = "course_installments"
        verbose_name = "Course Installment"

    def __str__(self):
        return f"{self.invoice_id} - #{self.installment_no}"


class Receipt(models.Model):
    receipt_id   = models.CharField(max_length=20, primary_key=True,               help_text="Unique receipt ID (e.g. RCP001)")
    invoice_id   = models.CharField(max_length=20,                                 help_text="Invoice ID")
    customer     = models.CharField(max_length=200, blank=True,                    help_text="Customer name")
    amount       = models.DecimalField(max_digits=10, decimal_places=2,            help_text="Amount received")
    payment_mode = models.CharField(max_length=20, choices=PaymentMode.choices,    help_text="Online | Cash | Cheque")
    date         = models.DateField(null=True, blank=True,                         help_text="Receipt date")
    collected_by = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, db_column="collected_by", help_text="Collected by (emp)")

    class Meta:
        db_table = "receipts"
        verbose_name = "Receipt"

    def __str__(self):
        return self.receipt_id


class ClosedLead(models.Model):
    closed_id      = models.AutoField(primary_key=True,                           help_text="Unique closed lead ID")
    lead_name      = models.CharField(max_length=200,                             help_text="Lead name")
    lead_type      = models.CharField(max_length=5,  choices=LeadType.choices,    help_text="B2C | B2B")
    course         = models.CharField(max_length=200, blank=True,                 help_text="Course interested in")
    closure_reason = models.CharField(max_length=200, blank=True,                 help_text="Reason for closure")
    counselor      = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, db_column="counselor", help_text="Counselor who handled")
    closed_date    = models.DateField(null=True, blank=True,                      help_text="Date closed")

    class Meta:
        db_table = "closed_leads"
        verbose_name = "Closed Lead"

    def __str__(self):
        return self.lead_name


class ClosureReason(models.Model):
    reason_id = models.AutoField(primary_key=True, help_text="Unique reason ID")
    reason    = models.CharField(max_length=200, unique=True, help_text="Closure reason text")
    count     = models.IntegerField(default=0,                help_text="Number of leads with this reason")

    class Meta:
        db_table = "closure_reasons"
        verbose_name = "Closure Reason"

    def __str__(self):
        return self.reason


class Designation(models.Model):
    designation_id = models.AutoField(primary_key=True,   help_text="Unique designation ID")
    title          = models.CharField(max_length=200,      help_text="Job title")
    department     = models.CharField(max_length=200, blank=True, help_text="Department")
    emp_count      = models.IntegerField(default=0,        help_text="Employees with this designation")

    class Meta:
        db_table = "designations"
        verbose_name = "Designation"

    def __str__(self):
        return self.title


class Branch(models.Model):
    branch_id = models.AutoField(primary_key=True,                help_text="Unique branch ID")
    name      = models.CharField(max_length=200,                   help_text="Branch name")
    city      = models.CharField(max_length=100, blank=True,       help_text="City")
    state     = models.CharField(max_length=100, blank=True,       help_text="State")
    manager   = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, db_column="manager", help_text="Branch manager")
    active    = models.IntegerField(choices=BranchStatus.choices, default=BranchStatus.ACTIVE, help_text="1=Active, 0=Inactive")

    class Meta:
        db_table = "branches"
        verbose_name = "Branch"

    def __str__(self):
        return self.name


class CounselorTarget(models.Model):
    target_id             = models.AutoField(primary_key=True,    help_text="Unique target ID")
    counselor             = models.ForeignKey(Employee, on_delete=models.CASCADE, db_column="counselor", help_text="Counselor")
    month                 = models.CharField(max_length=20,        help_text="Month label (e.g. May 2025)")
    walkin_target         = models.IntegerField(default=0,         help_text="Walk-in target")
    walkin_achieved       = models.IntegerField(default=0,         help_text="Walk-ins achieved")
    registration_target   = models.IntegerField(default=0,         help_text="Registration target")
    registration_achieved = models.IntegerField(default=0,         help_text="Registrations achieved")
    collection_target     = models.DecimalField(max_digits=12, decimal_places=2, default=0, help_text="Collection target (INR)")
    collection_achieved   = models.DecimalField(max_digits=12, decimal_places=2, default=0, help_text="Collection achieved (INR)")

    class Meta:
        db_table = "counselor_targets"
        verbose_name = "Counselor Target"

    def __str__(self):
        return f"{self.counselor_id} - {self.month}"


class Registration(models.Model):
    reg_id    = models.CharField(max_length=20, primary_key=True,                help_text="Unique registration ID (e.g. REG001)")
    student   = models.CharField(max_length=200,                                 help_text="Student name")
    course    = models.CharField(max_length=200, blank=True,                     help_text="Course name")
    batch     = models.ForeignKey(Batch, on_delete=models.SET_NULL, null=True, blank=True, db_column="batch", help_text="Batch")
    reg_date  = models.DateField(null=True, blank=True,                          help_text="Registration date")
    counselor = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, db_column="counselor", help_text="Counselor")
    total_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True,  help_text="Total fee charged")
    discount  = models.DecimalField(max_digits=10, decimal_places=2, default=0,  help_text="Discount given")

    class Meta:
        db_table = "registrations"
        verbose_name = "Registration"

    def __str__(self):
        return f"{self.reg_id} - {self.student}"


class Notification(models.Model):
    notif_id  = models.AutoField(primary_key=True,                              help_text="Unique notification ID")
    title     = models.CharField(max_length=300,                                help_text="Notification title")
    recipient = models.ForeignKey(Employee, on_delete=models.CASCADE, db_column="recipient", help_text="Recipient employee")
    date      = models.DateField(null=True, blank=True,                         help_text="Notification date")
    read      = models.IntegerField(choices=NotifStatus.choices, default=NotifStatus.UNREAD, help_text="0=Unread, 1=Read")

    class Meta:
        db_table = "notifications"
        verbose_name = "Notification"

    def __str__(self):
        return self.title