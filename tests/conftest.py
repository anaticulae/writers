# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import os

import pytest
import utilo
from utilotest import mp  # pylint:disable=W0611
from utilotest import td  # pylint:disable=W0611

import writers.dev.generator
import writers.web

pytest_plugins = ['pytester', 'xdist']  # pylint: disable=invalid-name


@pytest.mark.usefixtures('session')
def pytest_sessionstart():
    if utilo.exists(writers.html()):
        return
    build = writers.build()
    os.makedirs(build, exist_ok=True)
    returncode = writers.dev.generator.generate(path=build)
    assert returncode == utilo.SUCCESS


MSG = (f'could not locate: {writers.build()}\n'
       'run `baw test skip --generate` to generate')


@pytest.fixture
def app(td):  # pylint:disable=W0621
    """Create and configure a new app instance for each test."""
    assert utilo.exists(writers.build()), MSG
    root = td.tmpdir
    assert writers.dev.generator.generate(path=root) == utilo.SUCCESS
    application = writers.web.create(path=root)
    yield application


@pytest.fixture
def client(app):  # pylint:disable=W0621
    """A test client for the app."""
    return app.test_client()
