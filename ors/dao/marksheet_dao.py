from .base_dao import BaseDAO
from ..models import Marksheet
from ..utility.data_validator import DataValidator


class MarksheetDAO(BaseDAO):

    def get_unique_key(self):
        return "roll_number"

    def get_model(self):
        return Marksheet

    def get_label(self):
        return "Roll Number"

    def get_where_clause(self, query, params):
        value = params.get("roll_number", "")
        student_name = params.get("student_name", "")
        physics = params.get("physics", "")
        chemistry = params.get("chemistry", "")
        maths = params.get("maths", "")

        if DataValidator.is_not_null(value):
            query = query.filter(roll_number__istartswith=value.strip())

        if DataValidator.is_not_null(student_name):
            query = query.filter(student_name__istartswith=student_name.strip())

        if DataValidator.is_not_null(physics):
            query = query.filter(physics__istartswith=physics.strip())

        if DataValidator.is_not_null(chemistry):
            query = query.filter(chemistry__istartswith=chemistry.strip())

        if DataValidator.is_not_null(maths):
            query = query.filter(maths__istartswith=maths.strip())

        return query