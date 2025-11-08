"""
Universal Agent Protocols (UAP)
A function-calling standard for LLM agent interoperability
"""

__version__ = "0.1.0"
__author__ = "Michael Bonsignore"
__email__ = "mbonsign@medium.com"

from .router import Router
from .bootloader import Bootloader
from .protocols import Protocol, ProtocolLibrary

__all__ = [
    "Router",
    "Bootloader",
    "Protocol",
    "ProtocolLibrary",
]
