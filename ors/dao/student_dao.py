from .base_dao import BaseDAO
from ..models import Student
from ..utility.data_validator import DataValidator


class StudentDAO(BaseDAO):

    def get_unique_key(self):
        return "email"

    def get_model(self):
        return Student

    def get_label(self):
        return "Student Name"

    def get_where_clause(self, query, params):
        value = params.get("first_name", "")
        last_name = params.get("last_name", "")
        dob = params.get("dob", "")
        mobile_number = params.get("mobile_number", "")
        email = params.get("email", "")
        gender = params.get("gender", "")
        college = params.get("college", "")

        if DataValidator.is_not_null(value):
            query = query.filter(first_name__istartswith=value.strip())

        if DataValidator.is_not_null(last_name):
            query = query.filter(last_name__istartswith=last_name.strip())

        if DataValidator.is_not_null(dob):
            query = query.filter(dob__istartswith=dob.strip())

        if DataValidator.is_not_null(mobile_number):
            query = query.filter(mobile_number__istartswith=mobile_number.strip())

        if DataValidator.is_not_null(email):
            query = query.filter(email__istartswith=email.strip())

        if DataValidator.is_not_null(gender):
            query = query.filter(gender__istartswith=gender.strip())

        if DataValidator.is_not_null(college):
            query = query.filter(college_name__istartswith=college.strip())

        return query