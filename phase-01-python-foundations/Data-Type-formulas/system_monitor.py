from __future__ import annotations

import argparse
import json
import logging

from dataclasses import asdict,dataclass
from datatime import datatime
from pathlib import Path
from typing import Any

import psutill

from baisc_math import(addition,
    division,
    multiplication,
    subtraction,
    absolute_difference,
    minimum,
    maximum,
)

#1.Applicaiton configuration

APP_NAME = "IT System Resource Montior"
APP_VERSION = "1.0.0"

BASE_DIR = Path(__file__).resolve().parent # __file__
LOG_DIR = BASE_DIR / "logs"

CPU_THRESHOLD = 80.0
RAM_THRESHOLD = 85.0
DISK_THRESHOLD = 90.0
CPU_SAMPLE_SECONDS = 1.0

def configure_loggging() -> None:
  
