##Prepares a var and getter for the A-Number and Nationality
from dataclasses import dataclass

@dataclass
class NonCitizen:
    """Class to represent a non-Citizen person.

    Attributes:
        anumber: Alien Registration Number (A-Number).  A nine digit string.
        nationality: Nationality of the Person, necessary for looking up records on EOIR/ODLS
    """
    anumber: str | int | list[int]
    nationality: str

    def __post_init__(self):
        # Support passing an existing list of ints, a string, or an int
        if isinstance(self.anumber, list):
            raw = "".join(str(d) for d in self.anumber)
        else:
            raw = str(self.anumber)

        # Strip spaces and remove any leading 'A' or 'a'
        cleaned = raw.strip().lstrip("Aa")

        # Validate that only digits remain and length does not exceed 9
        if not cleaned.isdigit() or len(cleaned) > 9:
            raise ValueError(f"Invalid A-Number: '{self.anumber}' must contain up to 9 digits.")

        # Pad with leading zeros to 9 digits, then convert each digit to int
        padded = cleaned.zfill(9)
        self.anumber: list[int] = [int(padded[i]) for i in range(len(padded))]


person = NonCitizen("000000000", "Mexico")
"""Object to represent a non-Citizen person.  \nOnly one object is made to be able to eventually hold info->look up->check for changes->continue if no changes/log changes to case/location...repeat to next alien in a cycle.
    Attributes:
        anumber: Alien Registration Number (A-Number)\n
        nationality: str
"""

print(person.anumber)  # [0, 1, 2, 3, 4, 5, 6, 7, 8]
