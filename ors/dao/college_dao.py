from .base_dao import BaseDAO
from ..models import College
from ..utility.data_validator import DataValidator


class CollegeDAO(BaseDAO):

    def get_unique_key(self):
        return "name"

    def get_model(self):
        return College

    def get_label(self):
        return "College Name"

    def get_where_clause(self, query, params):
        value = params.get("name", "")
        address = params.get("address", "")
        state = params.get("state", "")
        city = params.get("city", "")
        phone_number = params.get("phone_number", "")

        if DataValidator.is_not_null(value):
            query = query.filter(name__istartswith=value.strip())

        if DataValidator.is_not_null(address):
            query = query.filter(address__istartswith=address.strip())

        if DataValidator.is_not_null(state):
            query = query.filter(state__istartswith=state.strip())

        if DataValidator.is_not_null(city):
            query = query.filter(city__istartswith=city.strip())

        if DataValidator.is_not_null(phone_number):
            query = query.filter(phone_number__istartswith=phone_number.strip())

        return query