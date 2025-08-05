"""Collaboration protocols for COMPASS framework."""

from .debate_protocol import DebateProtocol, DebateRound
from .role_protocol import RoleProtocol

__all__ = [
    "DebateProtocol",
    "DebateRound", 
    "RoleProtocol",
]