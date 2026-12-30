from .base_dao import BaseDAO
from ..models import Faculty
from ..utility.data_validator import DataValidator


class FacultyDAO(BaseDAO):

    def get_unique_key(self):
        return "email"

    def get_model(self):
        return Faculty

    def get_label(self):
        return "firstName"

    def get_where_clause(self, query, params):
        value = params.get("first_name", "")
        last_name = params.get("last_name", "")
        email = params.get("email", "")
        address = params.get("address", "")
        gender = params.get("gender", "")
        dob = params.get("dob", "")
        college = params.get("college", "")
        subject = params.get("subject", "")
        course = params.get("course", "")

        if DataValidator.is_not_null(value):
            query = query.filter(first_name__istartswith=value.strip())

        if DataValidator.is_not_null(last_name):
            query = query.filter(last_name__istartswith=last_name.strip())

        if DataValidator.is_not_null(email):
            query = query.filter(email__istartswith=email.strip())

        if DataValidator.is_not_null(address):
            query = query.filter(address__istartswith=address.strip())

        if DataValidator.is_not_null(gender):
            query = query.filter(gender__istartswith=gender.strip())

        if DataValidator.is_not_null(dob):
            query = query.filter(dob__istartswith=dob.strip())

        if DataValidator.is_not_null(college):
            query = query.filter(college_name__istartswith=college.strip())

        if DataValidator.is_not_null(subject):
            query = query.filter(subject_name__istartswith=subject.strip())

        if DataValidator.is_not_null(course):
            query = query.filter(course_name__istartswith=course.strip())

        return query