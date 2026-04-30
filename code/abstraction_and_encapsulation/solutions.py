"""Solutions for the Abstraction and Encapsulation assignment."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Student:
    def __init__(self, name: str):
        self.name = name
        self.__marks = 0

    def set_marks(self, marks: int):
        self.__marks = marks

    def get_marks(self) -> int:
        return self.__marks


class Device(ABC):
    @abstractmethod
    def connect(self):
        raise NotImplementedError


class Phone(Device):
    def connect(self):
        print("Phone connected.")


class Tablet(Device):
    def connect(self):
        print("Tablet connected.")


class Config:
    def __init__(self, version: str):
        self.__version = version

    def get_version(self) -> str:
        return self.__version


class Patient:
    def __init__(self, name: str, disease: str):
        self.__name = name
        self.__disease = disease

    def get_info(self) -> str:
        return f"Patient: {self.__name} | Disease: Confidential"


class FileReader(ABC):
    @abstractmethod
    def read(self):
        raise NotImplementedError

    @abstractmethod
    def parse(self):
        raise NotImplementedError


class TextFileReader(FileReader):
    def read(self):
        print("Reading text file...")

    def parse(self):
        return "Parsed text"


class CSVFileReader(FileReader):
    def read(self):
        print("Reading CSV file...")

    def parse(self):
        return "Parsed CSV"


class Analytics:
    def __init__(self, data):
        self._data = data

    def show_data(self):
        print(f"Data: {self._data}")


class PaymentGateway(ABC):
    @abstractmethod
    def connect(self):
        raise NotImplementedError

    @abstractmethod
    def authorize(self):
        raise NotImplementedError

    @abstractmethod
    def complete_transaction(self):
        raise NotImplementedError


class PayPalGateway(PaymentGateway):
    def connect(self):
        print("Connecting to PayPal...")

    def authorize(self):
        print("Authorizing payment via PayPal...")

    def complete_transaction(self):
        print("Transaction completed using PayPal.")


class StripeGateway(PaymentGateway):
    def connect(self):
        print("Connecting to Stripe...")

    def authorize(self):
        print("Authorizing payment via Stripe...")

    def complete_transaction(self):
        print("Transaction completed using Stripe.")


class User:
    def __init__(self, name: str, password: str):
        self.name = name
        self.__password = password

    def verify_password(self, password: str) -> bool:
        return self.__password == password


class DataProcessor(ABC):
    @abstractmethod
    def load_data(self):
        raise NotImplementedError

    @abstractmethod
    def process_data(self):
        raise NotImplementedError

    @abstractmethod
    def export_data(self):
        raise NotImplementedError


class SalesDataProcessor(DataProcessor):
    def load_data(self):
        print("Loading sales data...")

    def process_data(self):
        print("Processing sales data...")

    def export_data(self):
        print("Exporting processed data to report.csv...")


if __name__ == "__main__":
    d1 = Phone()
    d2 = Tablet()
    d1.connect()
    d2.connect()
