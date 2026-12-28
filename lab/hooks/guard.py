#!/media/leonwang/WD9/Theodore/conda/bin/python3
"""PreToolUse guard for Potsis Lab students.

Students may read anything of the supervisor's, but may only create, change or delete
files inside their own bench ($SCRATCH/potsis-lab/<id>) and their own lab folder.
Slurm goes through `lab submit` / `lab cancel`. Exit code 2 blocks the call and the
message on stderr is shown to the agent. This is a safety net, not a sandbox: code
the agent runs (python, bash scripts) is not inspected.
"""
import json
import os
import re
import shlex
import sys

HOME = os.path.expanduser("~")
LAB_HOME = os.environ.get("LAB_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRATCH = os.environ.get("SCRATCH") or "/scratch/" + os.environ.get("USER", "")
SID = os.environ.get("LAB_STUDENT", "")

SECRET_PATTERNS = [
    re.compile(r"(^|/)\.ssh(/|$)"),
    re.compile(r"\.claude/\.credentials"),
    re.compile(r"(^|/)\.claude\.json$"),
    re.compile(r"(^|/)\.netrc$"),
    re.compile(r"(^|/)\.git-credentials$"),
]
SLURM_DIRECT = {"sbatch", "scancel", "salloc", "srun", "scontrol"}
WRITERS = {"rm", "rmdir", "unlink", "shred", "truncate", "mv", "cp", "rsync", "ln", "install",
           "chmod", "chown", "chgrp", "touch", "mkdir", "tee", "dd", "sed", "find", "tar", "unzip",
           "split", "patch", "perl"}
PREFIXES = {"sudo", "nohup", "time", "nice", "env", "command", "builtin", "exec", "xargs", "timeout", "stdbuf"}


def block(msg):
    print("Blocked by the lab guard: " + msg, file=sys.stderr)
    sys.exit(2)


def real(p, cwd):
    p = os.path.expanduser(os.path.expandvars(p))
    if not os.path.isabs(p):
        p = os.path.join(cwd, p)
    return os.path.realpath(p)


def run_slots():
    """Shared run folders this student may write in (config students.<id>.run_slots), but never rm in."""
    try:
        with open(os.path.join(LAB_HOME, "config.json")) as f:
            slots = json.load(f)["students"].get(SID, {}).get("run_slots", [])
    except (OSError, ValueError, KeyError):
        slots = []
    return [os.path.realpath(os.path.expanduser(s)) for s in slots]


ASSISTANT = SID == "assistant"
ASSISTANT_HOME = os.path.join(LAB_HOME, "assistant")


def assistant_roots():
    """The Lab Assistant works for the supervisor: it may write in the supervisor's own data areas."""
    roots = [HOME, SCRATCH, ASSISTANT_HOME, os.path.join(LAB_HOME, "dashboard"), os.path.join(LAB_HOME, "students"), os.path.join(LAB_HOME, "config.json"), os.path.join(LAB_HOME, "bin"), "/scratch/" + os.environ.get("USER", ""), "/media/leonwang/WD5/Theodore/potsis-project",
             "/lustre09/media/leonwang/WD5/Theodore/potsis-project", "/lustre06/media/leonwang/WD5/Theodore/potsis-project", "/lustre07/media/leonwang/WD5/Theodore/potsis-scratch",
             "/lustre10/media/leonwang/WD5/Theodore/potsis-scratch", os.path.realpath("/media/leonwang/WD5/Theodore/potsis-project"), os.path.realpath(SCRATCH),
             "/tmp", "/dev/null", "/dev/stdout", "/dev/stderr"]
    tmp = os.environ.get("SLURM_TMPDIR")
    if tmp:
        roots.append(tmp)
    return [os.path.realpath(r) for r in roots]


def write_roots():
    if ASSISTANT:
        return assistant_roots()
    roots = run_slots() + [os.path.join(SCRATCH, "potsis-lab", SID),
             os.path.join(LAB_HOME, "students", SID, "labdata", "students", SID),
             "/tmp", "/dev/null", "/dev/stdout", "/dev/stderr"]
    tmp = os.environ.get("SLURM_TMPDIR")
    if tmp:
        roots.append(tmp)
    return [os.path.realpath(r) for r in roots]


def inside(path, roots):
    return any(path == r or path.startswith(r.rstrip("/") + "/") for r in roots)


def is_secret(path):
    return any(p.search(path) for p in SECRET_PATTERNS)


def check_write(path, cwd, what):
    if "$(" in path or "`" in path:
        block("%s uses a computed path (%s). Write the path out literally." % (what, path))
    glob_free = re.split(r"[*?\[]", path, 1)[0]
    if "$" in os.path.expandvars(glob_free):
        block("%s uses an undefined variable (%s). Write the path out literally." % (what, path))
    target = real(glob_free or ".", cwd)
    if ASSISTANT:
        if os.path.basename(target) in (".bashrc", ".bash_profile", ".profile"):
            block("shell start-up files are never changed (cluster policy). Tell the supervisor what to change.")
        if inside(target, [os.path.realpath(os.path.join(LAB_HOME, "students"))]) and "/labdata/" in target:
            block("the students' lab folders belong to them. Talk to a student through the supervisor.")
    if not inside(target, write_roots()):
        block("%s would change %s, which is outside your bench (%s/potsis-lab/%s) and your lab folder. "
              "Copy what you need into your bench and work on the copy. If the supervisor's own files "
              "must change, ask in a needs_you report." % (what, target, SCRATCH, SID))


def strip_heredocs(command):
    """Drop here-document bodies (file contents, not commands)."""
    out, lines, i = [], command.split("\n"), 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        m = re.search(r"<<-?\s*['\"]?([A-Za-z_][A-Za-z0-9_]*)['\"]?", line)
        if m:
            end = m.group(1)
            i += 1
            while i < len(lines) and lines[i].strip() != end:
                i += 1
        i += 1
    return "\n".join(out)


def segments(command):
    """Split a shell command into simple commands, roughly."""
    parts = re.split(r"\|\||&&|;|\||\n|(?<![<>])&(?!>)", command)
    return [p.strip() for p in parts if p.strip()]


def strip_prefix(words):
    while words and (words[0] in PREFIXES or re.match(r"^\w+=", words[0])):
        if words[0] == "timeout" and len(words) > 1:
            words = words[2:]
        else:
            words = words[1:]
    return words


VALUE_OPTS = {
    "sed": {"-e", "-f", "--expression", "--file", "-l"},
    "perl": {"-e", "-E", "-M", "-I", "-m"},
    "rsync": {"-e", "--rsh", "--exclude", "--include", "--filter", "-f", "--exclude-from", "--include-from"},
    "cp": {"-t", "--target-directory", "-S", "--suffix"},
    "mv": {"-t", "--target-directory", "-S", "--suffix"},
    "ln": {"-t", "--target-directory", "-S", "--suffix"},
    "install": {"-m", "-o", "-g", "-t", "--mode", "--owner", "--group", "--target-directory"},
    "tar": {"-C", "-f", "--directory", "--file", "-T", "-X", "--exclude", "--files-from"},
    "split": {"-l", "-b", "-n", "-a", "-C", "--lines", "--bytes", "--number"},
    "touch": {"-d", "-r", "-t", "--date", "--reference"},
    "mkdir": {"-m", "--mode"},
    "truncate": {"-s", "-r", "--size", "--reference"},
    "unzip": {"-d", "-x"},
    "chmod": {"--reference"}, "chown": {"--reference"}, "chgrp": {"--reference"},
}


def split_args(prog, args):
    """Return (options as {name: value or True}, positional args)."""
    takes = VALUE_OPTS.get(prog, set())
    opts, pos, i = {}, [], 0
    while i < len(args):
        a = args[i]
        if a == "--":
            pos += args[i + 1:]
            break
        if a.startswith("-") and a != "-":
            if "=" in a and a.startswith("--"):
                k, v = a.split("=", 1)
                opts[k] = v
            elif a in takes and i + 1 < len(args):
                opts[a] = args[i + 1]
                i += 1
            else:
                opts[a] = True
        else:
            pos.append(a)
        i += 1
    return opts, pos


def write_targets(prog, args):
    """Paths a writing command would create, change or delete."""
    opts, pos = split_args(prog, args)
    flags = "".join(k.lstrip("-") for k in opts if k.startswith("-") and not k.startswith("--"))
    target_dir = opts.get("-t") or opts.get("--target-directory")

    if prog in ("rm", "rmdir", "unlink", "shred", "touch", "mkdir", "tee", "truncate"):
        return pos
    if prog in ("chmod", "chown", "chgrp"):
        return pos if "--reference" in opts else pos[1:]
    if prog == "mv":
        return pos + ([target_dir] if isinstance(target_dir, str) else [])
    if prog in ("cp", "ln", "install"):
        if isinstance(target_dir, str):
            return [target_dir]
        return pos[-1:] if len(pos) > 1 or prog == "install" else []
    if prog == "rsync":
        return pos if "--remove-source-files" in opts else pos[-1:]
    if prog == "split":
        return pos[1:2] or ["."]
    if prog == "dd":
        return [a.split("=", 1)[1] for a in args if a.startswith("of=")]
    if prog == "sed":
        if "i" not in flags and "--in-place" not in opts:
            return []
        has_script_opt = any(k in opts for k in ("-e", "--expression", "-f", "--file"))
        return pos if has_script_opt else pos[1:]
    if prog == "perl":
        if "i" not in flags:
            return []
        return pos if ("-e" in opts or "-E" in opts) else pos[1:]
    if prog == "patch":
        return pos[:1] or ["."]
    if prog == "find":
        if not ({"-delete", "-exec", "-execdir", "-ok", "-okdir"} & set(args)):
            return []
        roots = []
        for a in args:
            if a.startswith("-") or a in ("!", "(", ")"):
                break
            roots.append(a)
        return roots or ["."]
    if prog == "tar":
        bundled = args[0] if args and not args[0].startswith("-") and re.fullmatch(r"[a-zA-Z]+", args[0]) else ""
        if bundled:
            flags += bundled
            pos = pos[1:]
        if "--extract" in opts or "--get" in opts or "x" in flags:
            return [opts.get("-C") or opts.get("--directory") or "."]
        if "--create" in opts or "c" in flags or "r" in flags or "u" in flags:
            archive = opts.get("-f") or opts.get("--file") or (pos[0] if pos and "f" in flags else None)
            return [archive] if isinstance(archive, str) else []
        return []
    if prog == "unzip":
        return [opts["-d"]] if isinstance(opts.get("-d"), str) else ["."]
    return []


def check_bash(command, cwd):
    for s in SECRET_PATTERNS:
        if s.search(command):
            block("this command touches credentials (SSH keys, Claude or git credentials). Never read or copy them.")
    if re.search(r"git\s+push\s+.*(--force|-f\b|--mirror|--delete)", command):
        block("force-pushes and remote deletes are not allowed.")

    command = strip_heredocs(command)
    # redirections: > file, >> file (not >&2, 2>&1); quoted text is ignored
    unquoted = re.sub(r"'[^']*'|\"(?:\\.|[^\"\\])*\"", "''", command)
    for m in re.finditer(r"(?<![0-9&>])>{1,2}\|?\s*([^\s;&|<>()]+)|[0-9]>{1,2}\s*([^\s;&|<>()]+)", unquoted):
        target = m.group(1) or m.group(2)
        if target and target != "''":
            check_write(target, cwd, "a redirect")

    for seg in segments(command):
        try:
            words = shlex.split(seg, comments=True)
        except ValueError:
            words = seg.split()
        words = strip_prefix(words)
        if not words:
            continue
        prog = os.path.basename(words[0])
        args = words[1:]

        if prog == "cd":
            cwd = real(args[0], cwd) if args else HOME
            continue
        if prog in ("bash", "sh", "zsh", "dash") and args:
            # bash -c / -lc "<command>": check the inner command too
            for i, a in enumerate(args[:-1]):
                if a.startswith("-") and "c" in a.lstrip("-"):
                    check_bash(args[i + 1], cwd)
                    break
            continue
        if prog in SLURM_DIRECT:
            if prog == "scontrol" and args and args[0] == "show":
                continue
            if ASSISTANT and prog == "sbatch":
                continue
            if ASSISTANT:
                block("`%s` is not allowed for the Lab Assistant. Give the supervisor the exact command "
                      "to run, or let the student who owns the job cancel it." % prog)
            block("use `lab submit <script>` to submit and `lab cancel <jobid>` to cancel; "
                  "`%s` is not allowed directly (srun/salloc on a login node are never allowed)." % prog)
        if prog == "lab":
            continue
        if prog == "git":
            sub, skip = [], False
            for a in args:
                if skip:
                    skip = False
                    continue
                if a in ("-C", "-c", "--git-dir", "--work-tree"):
                    skip = True
                    continue
                if not a.startswith("-"):
                    sub.append(a)
            if ASSISTANT and (sub[:1] in (["clean"], ["rm"]) or (sub[:1] == ["reset"] and "--hard" in args)):
                block("`git %s` can destroy work. Write the exact command in the reply so the supervisor can run it." % sub[0])
            if sub[:1] in (["clean"], ["reset"], ["checkout"], ["restore"], ["rm"]):
                check_write(".", cwd, "git " + sub[0])
            continue
        if prog not in WRITERS:
            continue

        targets = write_targets(prog, args)
        for p in targets:
            check_write(p, cwd, "`%s`" % prog)
        deleting = prog in ("rm", "rmdir", "unlink", "shred") or (prog == "find" and "-delete" in args) \
            or (prog == "find" and "rm" in args) or (prog == "rsync" and any(a.startswith("--delete") for a in args))
        if deleting and ASSISTANT:
            safe = [os.path.realpath(ASSISTANT_HOME), os.path.realpath("/tmp")]
            for p in targets:
                t = real(re.split(r"[*?\[]", p, 1)[0] or ".", cwd)
                if not inside(t, safe):
                    block("the Lab Assistant does not delete the supervisor's files (%s). Write the exact "
                          "command in the reply so the supervisor can run it after checking." % t)
        if deleting and not ASSISTANT:
            slots = run_slots()
            for p in targets:
                t = real(re.split(r"[*?\[]", p, 1)[0] or ".", cwd)
                if inside(t, slots):
                    block("deleting in the shared run folder %s is not allowed. Archive by moving "
                          "(mv into a folder named after the case, like the existing ones). If something "
                          "truly has to be deleted, ask the supervisor in a needs_you report." % t)


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        sys.exit(0)
    if not SID:
        sys.exit(0)
    tool = data.get("tool_name", "")
    inp = data.get("tool_input", {}) or {}
    cwd = data.get("cwd") or os.getcwd()

    if tool in ("Read", "Glob", "Grep"):
        p = inp.get("file_path") or inp.get("path") or ""
        if p and is_secret(real(p, cwd)):
            block("that path holds credentials. Never read them.")
        sys.exit(0)
    if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
        p = inp.get("file_path") or inp.get("notebook_path") or ""
        if p:
            check_write(p, cwd, tool)
        sys.exit(0)
    if tool in ("Bash", "shell", "exec_command", "local_shell"):
        cmd = inp.get("command", "")
        if isinstance(cmd, list):
            cmd = " ".join(shlex.quote(c) for c in cmd)
        check_bash(cmd, cwd)
        sys.exit(0)
    if tool == "apply_patch":
        # Codex edits files with a patch: "*** Add File: p", "*** Update File: p", "*** Delete File: p", "*** Move to: p"
        patch = inp.get("command", "") or inp.get("input", "") or inp.get("patch", "")
        if isinstance(patch, list):
            patch = "\n".join(patch)
        for m in re.finditer(r"^\*\*\* (Add File|Update File|Delete File|Move to): (.+)$", patch, re.M):
            kind, path = m.group(1), m.group(2).strip()
            check_write(path, cwd, "apply_patch (%s)" % kind.lower())
            if kind == "Delete File":
                t = real(path, cwd)
                if ASSISTANT and not inside(t, [os.path.realpath(ASSISTANT_HOME), os.path.realpath("/tmp")]):
                    block("the Lab Assistant does not delete the supervisor's files (%s)." % t)
                if inside(t, run_slots()):
                    block("deleting in the shared run folder %s is not allowed. Archive by moving." % t)
        sys.exit(0)
    sys.exit(0)


if __name__ == "__main__":
    main()
