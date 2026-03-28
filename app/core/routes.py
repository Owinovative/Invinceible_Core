from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models import Patient, Employee, Department

core_bp = Blueprint("core", __name__)

@core_bp.route("/patients", methods=["POST"])
def create_patient():
    data = request.get_json()

    patient = Patient(
        MRN=data["MRN"],
        FirstName=data["FirstName"],
        MiddleName=data.get("MiddleName"),
        LastName=data["LastName"],
        Gender=data["Gender"],
        DateOfBirth=data.get("DateOfBirth"),
        PhoneNumber=data.get("PhoneNumber"),
        Email=data.get("Email"),
        ResidentialAddress=data.get("ResidentialAddress"),
        NextOfKinName=data.get("NextOfKinName"),
        NextOfKinPhone=data.get("NextOfKinPhone"),
        BloodGroup=data.get("BloodGroup"),
        MaritalStatus=data.get("MaritalStatus"),
        NationalID=data.get("NationalID")
    )

    db.session.add(patient)
    db.session.commit()

    return jsonify({
        "message": "Patient created successfully",
        "PatientID": patient.PatientID
    }), 201


@core_bp.route("/employees", methods=["POST"])
def create_employee():
    data = request.get_json()

    employee = Employee(
        StaffNumber=data["StaffNumber"],
        FirstName=data["FirstName"],
        MiddleName=data.get("MiddleName"),
        LastName=data["LastName"],
        Gender=data["Gender"],
        DateOfBirth=data.get("DateOfBirth"),
        NationalID=data.get("NationalID"),
        ProfessionalLicenseNo=data.get("ProfessionalLicenseNo"),
        PhoneNumber=data.get("PhoneNumber"),
        Email=data.get("Email"),
        JobTitle=data["JobTitle"],
        EmploymentType=data["EmploymentType"],
        EmploymentStatus=data["EmploymentStatus"],
        DepartmentID=data.get("DepartmentID"),
        HireDate=data["HireDate"]
    )

    db.session.add(employee)
    db.session.commit()

    return jsonify({
        "message": "Employee created successfully",
        "EmployeeID": employee.EmployeeID
    }), 201