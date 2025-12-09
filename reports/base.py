from abc import ABC, abstractmethod


class Report(ABC):

    @abstractmethod
    def generate(self, rows):
        """Return a list of dicts representing report rows."""
        pass
