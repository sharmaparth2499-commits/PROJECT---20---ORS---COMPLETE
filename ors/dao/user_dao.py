from .base_dao import BaseDAO
from ..models import User
from ..utility.data_validator import DataValidator


class UserDAO(BaseDAO):

    def get_unique_key(self):
        return "login_id"

    def get_model(self):
        return User

    def get_label(self):
        return "Login ID"

    def get_where_clause(self, query, params):
        firstName = params.get("first_name", "")
        lastName = params.get("last_name", "")
        loginId = params.get("login_id", "")
        dob = params.get("dob", "")
        address = params.get("address", "")
        gender = params.get("gender", "")
        role = params.get("role", "")

        if DataValidator.is_not_null(firstName):
            query = query.filter(first_name__istartswith=firstName.strip())

        if DataValidator.is_not_null(lastName):
            query = query.filter(last_name__istartswith=lastName.strip())

        if DataValidator.is_not_null(loginId):
            query = query.filter(login_id__istartswith=loginId.strip())

        if DataValidator.is_not_null(dob):
            query = query.filter(dob__istartswith=dob.strip())

        if DataValidator.is_not_null(address):
            query = query.filter(address__istartswith=address.strip())

        if DataValidator.is_not_null(gender):
            query = query.filter(gender__istartswith=gender.strip())

        if DataValidator.is_not_null(role):
            query = query.filter(role_name__istartswith=role.strip())

        return query