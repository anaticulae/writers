# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import importlib.metadata
import os

import utilo

from writers.dev.generator import generate
from writers.verify import FileNotExists
from writers.verify import HashNotExists
from writers.verify import ReferenceException
from writers.verify import replace
from writers.verify import solve
from writers.verify import validate
from writers.verify import validate_template

ROOT = os.path.abspath(utilo.join(os.path.dirname(__file__)))
PROCESS = 'writers'
__version__ = importlib.metadata.version(PROCESS)

PORT = 5555


def root():
    current = os.path.dirname(__file__)
    return current


def source():
    result = utilo.join(root(), '../writers_content')
    result = os.path.normpath(result)
    assert utilo.exists(result), str(result)
    return result


def build():
    result = utilo.join(root(), 'written')
    result = os.path.normpath(result)
    return result


def html():
    result = utilo.join(build(), 'index.html')
    return str(result)
