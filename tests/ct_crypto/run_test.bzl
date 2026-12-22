# Copyright 2026 Anthropic PBC
# SPDX-License-Identifier: Apache-2.0

"""Minimal test rule to execute a compiled binary and assert exit code 0."""

def _run_binary_test_impl(ctx):
    program = ctx.executable.program
    script = ctx.actions.declare_file(ctx.label.name + ".sh")
    ctx.actions.write(
        script,
        "#!/bin/sh\nexec " + program.short_path + "\n",
        is_executable = True,
    )
    return [DefaultInfo(executable = script, runfiles = ctx.runfiles([program]))]

run_binary_test = rule(
    implementation = _run_binary_test_impl,
    attrs = {
        "program": attr.label(executable = True, cfg = "target", mandatory = True),
    },
    test = True,
)
