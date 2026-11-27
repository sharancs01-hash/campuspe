
import io
import json
import sys
from pathlib import Path

# Make the local src package available to Python
SOURCE_DIR = Path(__file__).resolve().parent / "src"

if SOURCE_DIR.is_dir():
    sys.path.insert(0, str(SOURCE_DIR))

import streamlit as st
from pypdf import PdfReader

from campuspe_matcher import predict
