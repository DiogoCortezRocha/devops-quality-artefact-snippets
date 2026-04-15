import subprocess
import shlex


def invoke_copilot(prompt: str, repo_path: str, model: str) -> str:
    """
    Core invocation pattern for GitHub Copilot CLI suggestions.

    :param prompt: The prompt text to pass to GitHub Copilot.
    :param repo_path: Absolute path to the target repository (sets CWD).
    :param model: Copilot model identifier (e.g. 'gpt-4o').
    :returns: stdout from the Copilot CLI response.
    :raises RuntimeError: if the CLI returns a non-zero exit code.
    """
    cmd = f'gh copilot suggest --model {model} "{prompt}"'
    result = subprocess.run(
        shlex.split(cmd),
        cwd=repo_path,
        capture_output=True,
        text=True,
        timeout=300,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr)
    return result.stdout
