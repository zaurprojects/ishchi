from dataclasses import dataclass


@dataclass
class Vacancy:
    title: str
    company: str
    city: str
    url: str