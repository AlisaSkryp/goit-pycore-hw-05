import re
from typing import Callable, Generator

def generator_numbers(text: str) -> Generator[float, None, None]:
    pattern = r'\b\d+\.\d+\b'
    
    found_numbers = re.findall(pattern, text)
    
    for number_string in found_numbers:
        yield float(number_string)


def sum_profit(text: str, func: Callable) -> float:
    return sum(func(text))
