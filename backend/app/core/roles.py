from enum import Enum


class UserRole(str, Enum):
    RECRUITER = "RECRUITER"
    CANDIDATE = "CANDIDATE"
    ADMIN = "ADMIN"
