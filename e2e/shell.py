"""Run doc blocks the way a reader types them.

Host blocks run with bash on the host. CLI blocks run inside
splent_cli_container as the `splent` user with a login shell, which is what
`make cli` gives a reader (minus the TTY). Each side keeps its own working
directory from one block to the next, so a `cd` in one block holds for the
next, as in a terminal.
"""

from __future__ import annotations

import os
import subprocess
import threading
import time
from dataclasses import dataclass
from pathlib import Path

CLI_CONTAINER = "splent_cli_container"
CLI_ROOT = "/workspace"  # the workspace as the CLI container sees it

# Same user switch as `make enter` in splent_cli/makefiles/Makefile.setup.
AS_SPLENT = (
    'uid=$(id -u splent); gid=$(id -g splent); '
    'sg=$(stat -c %g /var/run/docker.sock); '
    'exec setpriv --reuid "$uid" --regid "$gid" --groups "$gid,$sg" '
    'env HOME=/home/splent USER=splent LOGNAME=splent bash -lc "$0"'
)


@dataclass
class Result:
    code: int
    output: str
    seconds: float
    timed_out: bool = False


class Shell:
    def __init__(self, root: Path, log):
        self.root = root  # the e2e run directory (holds the workspace)
        self.workspace = root / "splent_workspace"
        self.host_cwd = root
        self.cli_cwd = CLI_ROOT
        self.log = log  # callable(str) writing to the section log
        self.scripts = root / ".e2e" / "scripts"
        self.scripts.mkdir(parents=True, exist_ok=True)
        self._n = 0

    # -- paths ---------------------------------------------------------
    def to_host(self, cli_path: str) -> Path:
        """A path inside the CLI container, seen from the host."""
        rel = os.path.relpath(cli_path, CLI_ROOT)
        return self.workspace / rel

    def _script(self, body: str, cwd: str, cwd_file: str, strict: bool) -> str:
        return (
            f"trap 'pwd > {cwd_file}' EXIT\n"
            f"cd {cwd!s}\n" + ("set -e\n" if strict else "") + body
        )

    # -- running -------------------------------------------------------
    def host(self, body: str, *, stdin: str = "", timeout: int = 1800,
             strict: bool = True) -> Result:
        self._n += 1
        cwd_file = self.scripts / f"{self._n:03d}.cwd"
        script = self.scripts / f"{self._n:03d}.host.sh"
        script.write_text(self._script(body, str(self.host_cwd), str(cwd_file), strict))
        res = self._run(["bash", str(script)], stdin, timeout)
        if cwd_file.exists():
            self.host_cwd = Path(cwd_file.read_text().strip())
        return res

    def cli(self, body: str, *, stdin: str = "", timeout: int = 1800,
            strict: bool = True) -> Result:
        # The script must be visible inside the container, so it goes in the
        # workspace (a hidden directory the CLI never looks at).
        self._n += 1
        sdir = self.workspace / ".e2e"
        sdir.mkdir(parents=True, exist_ok=True)
        name = f"{self._n:03d}"
        in_cli = f"{CLI_ROOT}/.e2e/{name}"
        (sdir / f"{name}.sh").write_text(
            self._script(body, self.cli_cwd, f"{in_cli}.cwd", strict)
        )
        cmd = ["docker", "exec", "-i", CLI_CONTAINER, "bash", "-c", AS_SPLENT,
               f"bash {in_cli}.sh"]
        res = self._run(cmd, stdin, timeout)
        cwd_file = sdir / f"{name}.cwd"
        if cwd_file.exists():
            self.cli_cwd = cwd_file.read_text().strip()
        return res

    def _run(self, cmd: list[str], stdin: str, timeout: int) -> Result:
        """Run, streaming the output into the section log as it comes, so a
        long step can be followed with tail -f."""
        t0 = time.monotonic()
        # stderr goes into the same stream so the order is the terminal's
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True, errors="replace")
        threading.Thread(target=self._feed, args=(p, stdin), daemon=True).start()
        timer = threading.Timer(timeout, p.kill)
        timer.start()
        lines = []
        for line in p.stdout:
            lines.append(line)
            self.log(line.rstrip("\n"))
        p.wait()
        timed_out = not timer.is_alive() and p.returncode < 0
        timer.cancel()
        res = Result(124 if timed_out else p.returncode, "".join(lines),
                     time.monotonic() - t0, timed_out)
        self.log(f"$ exit {res.code} in {res.seconds:.0f}s")
        return res

    @staticmethod
    def _feed(p: subprocess.Popen, stdin: str) -> None:
        try:
            p.stdin.write(stdin)
            p.stdin.close()
        except (BrokenPipeError, OSError):
            pass

    def wait_cli(self, test: str, timeout: int = 900, every: int = 5) -> bool:
        """Poll until a CLI command succeeds (the container finishes
        installing on its first start)."""
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if subprocess.run(
                ["docker", "exec", CLI_CONTAINER, "bash", "-c", AS_SPLENT, test],
                capture_output=True,
            ).returncode == 0:
                return True
            time.sleep(every)
        return False
