# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import webbrowser

import pytest
import utilo
import utilotest

import writers.dev.generator


@utilotest.longrun
@pytest.mark.parametrize('show', [True, False])
def test_generator_generate(show, td, mp):
    root = td.tmpdir

    with mp.context() as context:
        context.setattr(webbrowser, 'open', lambda x: x)
        writers.dev.generator.generate(path=root, show=show)

    index = utilo.join(root, 'index.html')
    assert utilo.exists(index), str(index)
