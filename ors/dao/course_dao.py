from .base_dao import BaseDAO
from ..models import Course
from ..utility.data_validator import DataValidator


class CourseDAO(BaseDAO):

    def get_unique_key(self):
        return "name"

    def get_model(self):
        return Course

    def get_label(self):
        return "Course Name"

    def get_where_clause(self, query, params):
        value = params.get("name", "")
        description = params.get("description", "")
        duration = params.get("duration", "")

        if DataValidator.is_not_null(value):
            query = query.filter(name__istartswith=value.strip())

        if DataValidator.is_not_null(description):
            query = query.filter(description__istartswith=description.strip())

        if DataValidator.is_not_null(duration):
            query = query.filter(duration__istartswith=duration.strip())

        return query