import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """
Generate a random id of 15 characters
    """
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """
Class representing a student
    """
    name: str = field(init=True)
    surname: str = field(init=True)
    active: bool = field(default=True)
    login: str = field(init=False)
    id: str = field(default=generate_id(), init=False)

    def __post_init__(self):
        """
Will automatically be executed after the constructor is called
Set the login
        """
        self.login = self.name[0] + self.surname
