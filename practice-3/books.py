"""Задачи 1–4. Книги и электронные издания."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date


class Printable(ABC):
    @abstractmethod
    def print_info(self):
        """Вывести сведения об объекте."""


@dataclass
class Book(Printable):
    title: str
    author: str
    year: int

    def info(self):
        return f"{self.author}. «{self.title}» ({self.year})"

    def __str__(self):
        return self.info()

    def __eq__(self, other):
        if type(self) is not type(other):
            return NotImplemented
        return (self.title, self.author, self.year) == (
            other.title, other.author, other.year
        )

    @property
    def age(self):
        return date.today().year - self.year

    @classmethod
    def from_string(cls, line):
        """Прочитать название, автора, год и при наличии формат через |."""
        title, author, year, *extra = [part.strip() for part in line.split("|")]
        return cls(title, author, int(year), *extra)

    def print_info(self):
        print(self)


@dataclass
class Ebook(Book):
    format: str

    def info(self):
        return f"{super().info()}, {self.format}"


if __name__ == "__main__":
    book = Book.from_string("Каштанка | А. П. Чехов | 1887")
    book.print_info()
    print("Возраст книги:", book.age)
    print("Совпадение:", book == Book("Каштанка", "А. П. Чехов", 1887))
    Ebook.from_string("Каштанка | А. П. Чехов | 1887 | EPUB").print_info()
