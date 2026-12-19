# flake8-in-file-ignores: noqa: F403,F405

# SPDX-FileCopyrightText: 2025 Adam Karpierz
# SPDX-License-Identifier: Zlib

from __future__ import annotations

__all__ = ("nmake",)

from typing import Any
import os
from functools import partial

from ..util import *


def nmake(session: nox.Session,
          *args : Any,
          makefile: Path | str,
          arch: str | list[str] | tuple[str, ...] = ("x86", "x64"),
          **kwargs: Any) -> None:
    archs = (arch,) if isinstance(arch, str) else arch
    vc_dir = Path(os.environ["ProgramFiles"])/"Microsoft Visual Studio/2022"
    vc32 = vc_dir/"Community/VC/Auxiliary/Build/vcvars32.bat"
    vc64 = vc_dir/"Community/VC/Auxiliary/Build/vcvars64.bat"
    if not vc32.exists():
        vc32 = vc_dir/"BuildTools/VC/Auxiliary/Build/vcvars32.bat"
        vc64 = vc_dir/"BuildTools/VC/Auxiliary/Build/vcvars64.bat"
    if not vc32.exists():
        print("VC compiler (2022) should be installed!")
        raise Exception("VC compiler (2022) should be installed!")
    for arch in archs:
        vc = vc32 if arch == "x86" else vc64
        nmake_exe = partial(session.run,
                            "cmd.exe", "/d", "/c", str(vc), "&&", "nmake",
                            external=True)
        nmake_exe("-f", str(makefile),
                  *args, *[f"{key}={val}" for key, val in kwargs.items()])
