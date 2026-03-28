from datetime import datetime
from .extensions import db

# ---------------------------------------------------------------------
# Security Models
# ---------------------------------------------------------------------

class Role(db.Model):
    __tablename__ = "Roles"
    __table_args__ = {"schema": "security"}

    RoleID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    RoleName = db.Column(db.String(100), nullable=False, unique=True)
    RoleDescription = db.Column(db.String(255))
    IsSystemRole = db.Column(db.Boolean, nullable=False, default=False)
    IsActive = db.Column(db.Boolean, nullable=False, default=True)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    UpdatedAt = db.Column(db.DateTime)
    # RowVersion is usually handled at SQL Server level

class Permission(db.Model):
    __tablename__ = "Permissions"
    __table_args__ = {"schema": "security"}

    PermissionID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    PermissionCode = db.Column(db.String(100), nullable=False, unique=True)
    PermissionName = db.Column(db.String(150), nullable=False)
    PermissionDescription = db.Column(db.String(255))
    IsActive = db.Column(db.Boolean, nullable=False, default=True)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    UpdatedAt = db.Column(db.DateTime)

class User(db.Model):
    __tablename__ = "Users"
    __table_args__ = {"schema": "security"}

    UserID = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    Username = db.Column(db.String(100), nullable=False, unique=True)
    Email = db.Column(db.String(255), unique=True)
    PasswordHash = db.Column(db.LargeBinary, nullable=False)
    PasswordSalt = db.Column(db.LargeBinary, nullable=False)
    MustChangePassword = db.Column(db.Boolean, nullable=False, default=True)
    IsLocked = db.Column(db.Boolean, nullable=False, default=False)
    IsActive = db.Column(db.Boolean, nullable=False, default=True)
    FailedLoginCount = db.Column(db.Integer, nullable=False, default=0)
    LastLoginAt = db.Column(db.DateTime)
    LockedUntilAt = db.Column(db.DateTime)
    EmployeeID = db.Column(db.BigInteger, db.ForeignKey("core.Employees.EmployeeID"), unique=True, nullable=True)
    PatientID = db.Column(db.BigInteger, db.ForeignKey("core.Patients.PatientID"), unique=True, nullable=True)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    UpdatedAt = db.Column(db.DateTime)

class UserRole(db.Model):
    __tablename__ = "UserRoles"
    __table_args__ = {"schema": "security"}

    UserID = db.Column(db.BigInteger, db.ForeignKey("security.Users.UserID"), primary_key=True)
    RoleID = db.Column(db.Integer, db.ForeignKey("security.Roles.RoleID"), primary_key=True)
    AssignedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    AssignedByUserID = db.Column(db.BigInteger)

class RolePermission(db.Model):
    __tablename__ = "RolePermissions"
    __table_args__ = {"schema": "security"}

    RoleID = db.Column(db.Integer, db.ForeignKey("security.Roles.RoleID"), primary_key=True)
    PermissionID = db.Column(db.Integer, db.ForeignKey("security.Permissions.PermissionID"), primary_key=True)
    GrantedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    GrantedByUserID = db.Column(db.BigInteger)

# ---------------------------------------------------------------------
# Core Models
# ---------------------------------------------------------------------

class Department(db.Model):
    __tablename__ = "Departments"
    __table_args__ = {"schema": "core"}

    DepartmentID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    DepartmentCode = db.Column(db.String(30), nullable=False, unique=True)
    DepartmentName = db.Column(db.String(150), nullable=False, unique=True)
    DepartmentType = db.Column(db.String(50))
    IsActive = db.Column(db.Boolean, nullable=False, default=True)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    UpdatedAt = db.Column(db.DateTime)

class Patient(db.Model):
    __tablename__ = "Patients"
    __table_args__ = {"schema": "core"}

    PatientID = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    MRN = db.Column(db.String(30), nullable=False, unique=True)
    FirstName = db.Column(db.String(100), nullable=False)
    MiddleName = db.Column(db.String(100))
    LastName = db.Column(db.String(100), nullable=False)
    Gender = db.Column(db.String(1), nullable=False)
    DateOfBirth = db.Column(db.Date)
    PhoneNumber = db.Column(db.String(20))
    Email = db.Column(db.String(255))
    ResidentialAddress = db.Column(db.String(255))
    NextOfKinName = db.Column(db.String(200))
    NextOfKinPhone = db.Column(db.String(20))
    BloodGroup = db.Column(db.String(5))
    MaritalStatus = db.Column(db.String(20))
    NationalID = db.Column(db.String(50))
    IsDeceased = db.Column(db.Boolean, nullable=False, default=False)
    IsActive = db.Column(db.Boolean, nullable=False, default=True)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    UpdatedAt = db.Column(db.DateTime)

class Employee(db.Model):
    __tablename__ = "Employees"
    __table_args__ = {"schema": "core"}

    EmployeeID = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    StaffNumber = db.Column(db.String(30), nullable=False, unique=True)
    FirstName = db.Column(db.String(100), nullable=False)
    MiddleName = db.Column(db.String(100))
    LastName = db.Column(db.String(100), nullable=False)
    Gender = db.Column(db.String(1), nullable=False)
    DateOfBirth = db.Column(db.Date)
    NationalID = db.Column(db.String(50))
    ProfessionalLicenseNo = db.Column(db.String(100))
    PhoneNumber = db.Column(db.String(20))
    Email = db.Column(db.String(255))
    JobTitle = db.Column(db.String(150), nullable=False)
    EmploymentType = db.Column(db.String(30), nullable=False)
    EmploymentStatus = db.Column(db.String(30), nullable=False)
    DepartmentID = db.Column(db.Integer, db.ForeignKey("core.Departments.DepartmentID"))
    HireDate = db.Column(db.Date, nullable=False)
    TerminationDate = db.Column(db.Date)
    IsActive = db.Column(db.Boolean, nullable=False, default=True)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    UpdatedAt = db.Column(db.DateTime)

# ---------------------------------------------------------------------
# Inventory / Pharmacy Models
# ---------------------------------------------------------------------

class DrugCategory(db.Model):
    __tablename__ = "DrugCategories"
    __table_args__ = {"schema": "inventory"}

    DrugCategoryID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    CategoryName = db.Column(db.String(150), nullable=False, unique=True)
    CategoryDescription = db.Column(db.String(255))
    IsControlledSubstance = db.Column(db.Boolean, nullable=False, default=False)
    IsActive = db.Column(db.Boolean, nullable=False, default=True)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    UpdatedAt = db.Column(db.DateTime)

class Drug(db.Model):
    __tablename__ = "Drugs"
    __table_args__ = {"schema": "inventory"}

    DrugID = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    DrugCode = db.Column(db.String(40), nullable=False, unique=True)
    GenericName = db.Column(db.String(200), nullable=False)
    BrandName = db.Column(db.String(200))
    Strength = db.Column(db.String(100))
    DosageForm = db.Column(db.String(100), nullable=False)
    UnitOfMeasure = db.Column(db.String(50), nullable=False)
    DrugCategoryID = db.Column(db.Integer, db.ForeignKey("inventory.DrugCategories.DrugCategoryID"))
    ControlledSubstance = db.Column(db.Boolean, nullable=False, default=False)
    MinimumStockLevel = db.Column(db.Numeric(18, 2), nullable=False, default=0)
    ReorderLevel = db.Column(db.Numeric(18, 2), nullable=False, default=0)
    IsActive = db.Column(db.Boolean, nullable=False, default=True)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    UpdatedAt = db.Column(db.DateTime)

# ---------------------------------------------------------------------
# Billing Models
# ---------------------------------------------------------------------

class ServiceCatalog(db.Model):
    __tablename__ = "ServiceCatalog"
    __table_args__ = {"schema": "billing"}

    ServiceID = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    ServiceCode = db.Column(db.String(40), nullable=False, unique=True)
    ServiceName = db.Column(db.String(200), nullable=False)
    ServiceDescription = db.Column(db.String(255))
    DepartmentID = db.Column(db.Integer, db.ForeignKey("core.Departments.DepartmentID"))
    DefaultFee = db.Column(db.Numeric(18, 2), nullable=False, default=0)
    IsActive = db.Column(db.Boolean, nullable=False, default=True)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    UpdatedAt = db.Column(db.DateTime)

class Encounter(db.Model):
    __tablename__ = "Encounters"
    __table_args__ = {"schema": "billing"}

    EncounterID = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    EncounterNumber = db.Column(db.String(30), nullable=False, unique=True)
    PatientID = db.Column(db.BigInteger, db.ForeignKey("core.Patients.PatientID"), nullable=False)
    AttendingEmployeeID = db.Column(db.BigInteger, db.ForeignKey("core.Employees.EmployeeID"))
    DepartmentID = db.Column(db.Integer, db.ForeignKey("core.Departments.DepartmentID"), nullable=False)
    EncounterType = db.Column(db.String(30), nullable=False)
    TriageLevel = db.Column(db.String(20))
    ClinicalNotes = db.Column(db.Text)
    EncounterStatus = db.Column(db.String(20), nullable=False, default="Open")
    VisitStartAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    VisitEndAt = db.Column(db.DateTime)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    UpdatedAt = db.Column(db.DateTime)

class Invoice(db.Model):
    __tablename__ = "Invoices"
    __table_args__ = {"schema": "billing"}

    InvoiceID = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    InvoiceNumber = db.Column(db.String(30), nullable=False, unique=True)
    PatientID = db.Column(db.BigInteger, db.ForeignKey("core.Patients.PatientID"), nullable=False)
    EncounterID = db.Column(db.BigInteger, db.ForeignKey("billing.Encounters.EncounterID"))
    InvoiceDate = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    DueDate = db.Column(db.Date)
    Subtotal = db.Column(db.Numeric(18, 2), nullable=False, default=0)
    DiscountAmount = db.Column(db.Numeric(18, 2), nullable=False, default=0)
    TaxAmount = db.Column(db.Numeric(18, 2), nullable=False, default=0)
    TotalAmount = db.Column(db.Numeric(18, 2), nullable=False, default=0)
    AmountPaid = db.Column(db.Numeric(18, 2), nullable=False, default=0)
    BalanceDue = db.Column(db.Numeric(18, 2), nullable=False, default=0)
    InvoiceStatus = db.Column(db.String(20), nullable=False, default="Draft")
    IssuedByUserID = db.Column(db.BigInteger, db.ForeignKey("security.Users.UserID"), nullable=False)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    UpdatedAt = db.Column(db.DateTime)

class Payment(db.Model):
    __tablename__ = "Payments"
    __table_args__ = {"schema": "billing"}

    PaymentID = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    InvoiceID = db.Column(db.BigInteger, db.ForeignKey("billing.Invoices.InvoiceID"), nullable=False)
    ReceiptNumber = db.Column(db.String(50), nullable=False, unique=True)
    PaymentMethod = db.Column(db.String(30), nullable=False)
    AmountPaid = db.Column(db.Numeric(18, 2), nullable=False)
    TransactionReference = db.Column(db.String(100))
    PaymentStatus = db.Column(db.String(20), nullable=False, default="Posted")
    ReceivedByUserID = db.Column(db.BigInteger, db.ForeignKey("security.Users.UserID"), nullable=False)
    ReceivedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

# ---------------------------------------------------------------------
# Audit Model
# ---------------------------------------------------------------------

class AuditLog(db.Model):
    __tablename__ = "AuditLog"
    __table_args__ = {"schema": "audit"}

    AuditLogID = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    UserID = db.Column(db.BigInteger, db.ForeignKey("security.Users.UserID"))
    ActionType = db.Column(db.String(100), nullable=False)
    EntityName = db.Column(db.String(100), nullable=False)
    EntityKey = db.Column(db.String(100))
    OldValue = db.Column(db.Text)
    NewValue = db.Column(db.Text)
    IPAddress = db.Column(db.String(45))
    UserAgent = db.Column(db.String(255))
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)