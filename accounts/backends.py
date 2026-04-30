from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model

try:
    # pymongo provides bson; import ObjectId for conversion
    from bson import ObjectId
except Exception:
    ObjectId = None


class DjongoModelBackend(ModelBackend):
    """ModelBackend variant that attempts ObjectId conversion for djongo PKs.

    When Django stores the user PK in session it converts it to a string.
    With Djongo the actual DB PK type is an ObjectId; this backend will
    attempt to convert a 24-character hex string to an ObjectId when the
    usual lookup fails.
    """

    def get_user(self, user_id):
        UserModel = get_user_model()
        try:
            return UserModel._default_manager.get(pk=user_id)
        except UserModel.DoesNotExist:
            # Try converting hex string to ObjectId (djongo stores ObjectId pks)
            if ObjectId and isinstance(user_id, str) and len(user_id) == 24:
                try:
                    return UserModel._default_manager.get(pk=ObjectId(user_id))
                except UserModel.DoesNotExist:
                    return None
            return None
