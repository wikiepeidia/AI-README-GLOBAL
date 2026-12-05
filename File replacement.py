"""Replace global AI instruction files with copies from this repository."""

from configparser import ConfigParser, Error as ConfigError
from dataclasses import dataclass
from datetime import datetime
import os
from pathlib import Path
import re
import shutil
import stat
import tempfile


AGENT_FILES = {
    "Gemini CLI": Path(".gemini/GEMINI.md"),
    "Claude Code": Path(".claude/CLAUDE.md"),
    "Codex": Path(".codex/AGENTS.md"),
    "OpenCode": Path(".config/opencode/AGENTS.md"),
    "GitHub Copilot": Path(".copilot/copilot-instructions.md"),
}
AGENT_SKILLS = {
    "Gemini CLI": Path(".gemini/skills"),
    "Claude Code": Path(".claude/skills"),
    "Codex": Path(".agents/skills"),
    "OpenCode": Path(".config/opencode/skills"),
}
BACKUP_PREFIX = "agent-files-"
BACKUP_LIMIT = 100
BACKUP_TIMESTAMP = re.compile(r"\d{4}-\d{2}-\d{2} \d{2}-\d{2}-\d{2}\.\d{6}-[a-z0-9_]+")


@dataclass(frozen=True)
class Preferences:
    keep_backup: bool = True
    limit_history: bool = False
    include_skills: bool = False

    @classmethod
    def load_or_create(cls, path):
        if not os.path.lexists(path):
            try:
                cls().save(path, create_only=True)
            except FileExistsError:
                pass
        return cls.load(path)

    @classmethod
    def load(cls, path):
        config = ConfigParser(interpolation=None)
        try:
            with path.open(encoding="utf-8-sig") as stream:
                config.read_file(stream)
        except (OSError, UnicodeError, ConfigError):
            return cls()

        def get_boolean(key, default):
            try:
                return config.getboolean("preferences", key, fallback=default)
            except ValueError:
                return default

        return cls(
            keep_backup=get_boolean("keep_backup", True),
            limit_history=config.get("preferences", "backup_history", fallback="unlimited") == str(BACKUP_LIMIT),
            include_skills=get_boolean("include_skills", False),
        )

    def save(self, path, *, create_only=False):
        config = ConfigParser(interpolation=None)
        config["preferences"] = {
            "keep_backup": str(self.keep_backup).lower(),
            "backup_history": str(BACKUP_LIMIT) if self.limit_history else "unlimited",
            "include_skills": str(self.include_skills).lower(),
        }
        descriptor, filename = tempfile.mkstemp(prefix=".config-", dir=path.parent)
        temporary = Path(filename)
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
                config.write(stream)
            if create_only:
                os.link(temporary, path)
            else:
                temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def regular_file(path):
    """Return whether the path exists, rejecting directories and symbolic links."""
    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return False
    if not stat.S_ISREG(mode):
        raise OSError(f"Expected a regular file at {path}")
    return True


def copy_atomically(source, destination):
    destination_exists = regular_file(destination)
    if destination_exists and source.samefile(destination):
        raise OSError(f"Source and destination refer to the same file: {source}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    descriptor, filename = tempfile.mkstemp(prefix=".agent-file-", dir=destination.parent)
    os.close(descriptor)
    temporary = Path(filename)
    try:
        shutil.copyfile(source, temporary)
        if destination_exists and os.name != "nt":
            shutil.copymode(destination, temporary)
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)


def skill_entries(folder, flat_markdown=False):
    for entry in sorted(folder.iterdir()):
        if entry.name.startswith(".") or entry.name == "node_modules" or entry.is_symlink() or entry.resolve() != entry:
            continue
        if entry.is_dir():
            entrypoint = entry / "SKILL.md"
            if entrypoint.is_file() and not entrypoint.is_symlink():
                yield entry
            else:
                yield from skill_entries(entry)
        elif flat_markdown and entry.suffix == ".md" and entry.name != "SKILL.md" and regular_file(entry):
            yield entry


def copy_new_skill(source, destination):
    def check_resources(folder, names):
        for name in names:
            resource = Path(folder) / name
            if resource.resolve() != resource:
                raise OSError(f"Skill resource points to a different location: {resource}")
        return ()

    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".skill-copy-", dir=destination.parent) as temporary:
        staged = Path(temporary) / destination.name
        if source.is_dir():
            shutil.copytree(source, staged, ignore=check_resources)
            if os.path.lexists(destination):
                raise FileExistsError(destination)
            staged.rename(destination)
        else:
            shutil.copy2(source, staged)
            os.link(staged, destination)


class InstructionFiles:
    def __init__(self, repository, home):
        self.repository = Path(repository).resolve()
        self.home = Path(home).resolve()
        self.backup_folder = self.repository / ".backup"
        self.previous_backup_folder = self.home / ".ai-readme-global" / "backups"

    @staticmethod
    def _inside(root, path):
        if not path.resolve().is_relative_to(root):
            raise OSError(f"Path points outside {root}: {path}")
        return path

    @staticmethod
    def _backup_path(path):
        if path.resolve() != path:
            raise OSError(f"Backup path redirects to a different location: {path}")
        return path

    def _repository_backups(self):
        return self._snapshots(self.backup_folder, BACKUP_PREFIX)

    def _snapshots(self, folder, prefix):
        self._backup_path(folder)
        try:
            return [
                snapshot for snapshot in folder.iterdir()
                if snapshot.name.startswith(prefix)
                and BACKUP_TIMESTAMP.fullmatch(snapshot.name.removeprefix(prefix))
                and snapshot.is_dir() and snapshot.resolve() == snapshot
                and any((snapshot / relative).is_file() for relative in AGENT_FILES.values())
            ]
        except FileNotFoundError:
            return []

    def backups(self):
        snapshots = self._repository_backups() + self._snapshots(self.previous_backup_folder, "")
        return sorted(snapshots, key=lambda snapshot: snapshot.name.removeprefix(BACKUP_PREFIX), reverse=True)

    def keep_latest_backups(self):
        """Apply the optional limit to backups created in this repository."""
        snapshots = sorted(self._repository_backups(), reverse=True)
        for snapshot in snapshots[BACKUP_LIMIT:]:
            self._backup_path(snapshot)
            try:
                shutil.rmtree(snapshot)
            except FileNotFoundError:
                if snapshot.exists():
                    raise

    def replace(self, agents, backup=True):
        """Install each selected file and return its error message, if any."""
        snapshot = None
        results = {}
        for agent in dict.fromkeys(agents):
            try:
                relative = AGENT_FILES[agent]
                source = self._inside(self.repository, self.repository / relative)
                if not regular_file(source):
                    raise FileNotFoundError(f"Repository file is missing: {source}")

                destination = self._inside(self.home, self.home / relative)
                if regular_file(destination):
                    if source.samefile(destination):
                        raise OSError(f"Source and destination refer to the same file: {source}")
                    if backup:
                        if snapshot is None:
                            folder = self._backup_path(self.backup_folder)
                            folder.mkdir(mode=0o700, parents=True, exist_ok=True)
                            prefix = BACKUP_PREFIX + datetime.now().strftime("%Y-%m-%d %H-%M-%S.%f-")
                            snapshot = Path(tempfile.mkdtemp(prefix=prefix, dir=folder))
                        copy_atomically(destination, snapshot / relative)
                copy_atomically(source, destination)
            except OSError as error:
                results[agent] = str(error)
            else:
                results[agent] = None
        return results

    def copy_skills(self, agents):
        """Copy new skills and report copied, already installed, and failed entries."""
        copied = existing = 0
        failures = {}
        for agent in dict.fromkeys(agents):
            relative = AGENT_SKILLS.get(agent)
            if relative is None:
                continue
            try:
                source_root = self._inside(self.repository, self.repository / relative)
                if not os.path.lexists(source_root):
                    continue
                source_root = source_root.resolve()
                entries = list(skill_entries(source_root, flat_markdown=agent == "OpenCode"))
            except (OSError, RuntimeError) as error:
                failures[agent] = str(error)
                continue

            for source in entries:
                skill = source.relative_to(source_root)
                try:
                    destination = self.home / relative / skill
                    self._inside(self.home, destination.parent)
                    if os.path.lexists(destination):
                        raise FileExistsError(destination)
                    copy_new_skill(source, destination)
                except FileExistsError:
                    existing += 1
                except (OSError, RuntimeError) as error:
                    failures[f"{agent} / {skill.as_posix()}"] = str(error)
                else:
                    copied += 1
        return copied, existing, failures

    def restore(self, agents, snapshot):
        """Restore selected files from a saved backup and report per-agent errors."""
        if snapshot.parent not in (self.backup_folder, self.previous_backup_folder):
            raise ValueError("Choose a backup created by this application.")
        self._backup_path(snapshot)

        results = {}
        for agent in dict.fromkeys(agents):
            try:
                relative = AGENT_FILES[agent]
                source = self._inside(snapshot.resolve(), snapshot / relative)
                if not regular_file(source):
                    raise FileNotFoundError("This backup does not contain an original file for this agent.")
                destination = self._inside(self.home, self.home / relative)
                copy_atomically(source, destination)
            except OSError as error:
                results[agent] = str(error)
            else:
                results[agent] = None
        return results


class InstructionWindow:
    def __init__(self, root, files):
        import tkinter as tk
        from tkinter import font, messagebox, ttk

        self.root = root
        self.files = files
        self.dialogs = messagebox
        self.snapshots = []
        self.selected = {}
        self.config_path = files.repository / "config.cfg"
        try:
            preferences = Preferences.load_or_create(self.config_path)
        except OSError as error:
            preferences = Preferences()
            self.dialogs.showwarning("Could not create preferences", str(error), parent=root)
        self.keep_backup = tk.BooleanVar(root, value=preferences.keep_backup)
        self.include_skills = tk.BooleanVar(root, value=preferences.include_skills)
        self.status = tk.StringVar(root, value="Select the agents you want to update.")

        root.title("Global AI Instruction Files")
        panel = ttk.Frame(root, padding=24)
        panel.pack(fill="both", expand=True)
        self.title_font = font.nametofont("TkDefaultFont").copy()
        self.title_font.configure(size=17, weight="bold")
        ttk.Label(panel, text="Global AI instruction files", font=self.title_font).pack(anchor="w")
        ttk.Label(panel, text="Copy instruction files from this repository into your home folder.").pack(
            anchor="w", pady=(5, 16)
        )

        agents = ttk.LabelFrame(panel, text="Which agent files do you want to replace?", padding=(12, 8))
        agents.pack(fill="x")
        agents.columnconfigure(1, weight=1)
        for row, (agent, path) in enumerate(AGENT_FILES.items()):
            selected = tk.BooleanVar(root)
            self.selected[agent] = selected
            ttk.Checkbutton(agents, text=agent, variable=selected, command=self.update_actions).grid(
                row=row, column=0, sticky="w", pady=4
            )
            ttk.Label(agents, text=f"~/{path.as_posix()}", font="TkFixedFont").grid(
                row=row, column=1, sticky="w", padx=(16, 0)
            )

        replace_row = ttk.Frame(panel)
        replace_row.pack(fill="x", pady=(12, 16))
        backup_options = ttk.Frame(replace_row)
        backup_options.pack(side="left")
        ttk.Checkbutton(
            backup_options, text="Back up existing files to .backup", variable=self.keep_backup,
            command=self.save_preferences,
        ).grid(row=0, column=0, columnspan=2, sticky="w")
        ttk.Label(backup_options, text="Backup history").grid(row=1, column=0, sticky="w", padx=(0, 8))
        self.history_choice = ttk.Combobox(
            backup_options, values=("Unlimited", f"Keep newest {BACKUP_LIMIT}"), state="readonly", width=17,
        )
        self.history_choice.current(1 if preferences.limit_history else 0)
        self.history_choice.bind("<<ComboboxSelected>>", self.save_preferences)
        self.history_choice.grid(row=1, column=1, sticky="w")
        self.skill_option = ttk.Checkbutton(
            backup_options, text="Also copy skills from this repository", variable=self.include_skills,
            command=self.save_preferences,
        )
        self.skill_option.grid(row=2, column=0, columnspan=2, sticky="w", pady=(5, 0))
        self.replace_button = ttk.Button(replace_row, text="Replace", command=self.replace)
        self.replace_button.pack(side="right", ipadx=8, ipady=3)

        restore = ttk.LabelFrame(panel, text="Restore from backup", padding=12)
        restore.pack(fill="x")
        restore.columnconfigure(0, weight=1)
        ttk.Label(restore, text="Choose a backup and check the agents you want to restore.").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 8)
        )
        self.backup_choice = ttk.Combobox(restore, state="readonly", width=40)
        self.backup_choice.grid(row=1, column=0, sticky="ew", padx=(0, 10))
        self.restore_button = ttk.Button(restore, text="Restore", command=self.restore)
        self.restore_button.grid(row=1, column=1, ipady=3)

        ttk.Separator(panel).pack(fill="x", pady=(16, 10))
        ttk.Label(panel, textvariable=self.status, wraplength=460).pack(anchor="w")
        self.refresh_backups()
        root.update_idletasks()
        root.minsize(root.winfo_reqwidth(), root.winfo_reqheight())

    def selected_agents(self):
        return [agent for agent, selected in self.selected.items() if selected.get()]

    def update_actions(self):
        selected = self.selected_agents()
        self.replace_button.configure(state="normal" if selected else "disabled")
        self.restore_button.configure(state="normal" if selected and self.snapshots else "disabled")
        self.history_choice.configure(state="readonly" if self.keep_backup.get() else "disabled")
        self.skill_option.configure(state="normal" if any(agent in AGENT_SKILLS for agent in selected) else "disabled")

    def save_preferences(self, _event=None):
        self.update_actions()
        preferences = Preferences(
            keep_backup=self.keep_backup.get(),
            limit_history=self.history_choice.current() == 1,
            include_skills=self.include_skills.get(),
        )
        try:
            preferences.save(self.config_path)
        except OSError as error:
            self.dialogs.showwarning("Could not save preferences", str(error), parent=self.root)

    def refresh_backups(self):
        try:
            self.snapshots = self.files.backups()
        except OSError as error:
            self.snapshots = []
            self.dialogs.showerror("Backup history unavailable", str(error), parent=self.root)

        self.backup_choice.configure(values=[
            snapshot.name.removeprefix(BACKUP_PREFIX)
            if snapshot.parent == self.files.backup_folder else f"{snapshot.name} (previous location)"
            for snapshot in self.snapshots
        ])
        if self.snapshots:
            self.backup_choice.configure(state="readonly")
            self.backup_choice.current(0)
        else:
            self.backup_choice.set("No backups available")
            self.backup_choice.configure(state="disabled")
        self.update_actions()

    def replace(self):
        agents = self.selected_agents()
        backup = self.keep_backup.get()
        copy_skills = self.include_skills.get() and any(agent in AGENT_SKILLS for agent in agents)
        limit_history = backup and self.history_choice.current() == 1
        message = "Replace the global instruction files for these agents?\n\n" + "\n".join(agents)
        message += "\n\nExisting files will be backed up." if backup else "\n\nBackup is turned off."
        if limit_history:
            message += f"\nIf a backup is saved, only the newest {BACKUP_LIMIT} repository backups will be kept."
        if copy_skills:
            message += "\nNew repository skills will be copied for the selected agents."
        if agents and self.dialogs.askyesno("Replace agent files", message, default="no", parent=self.root):
            previous = set(self.snapshots)
            results = self.files.replace(agents, backup=backup)
            self.refresh_backups()
            if limit_history and any(
                snapshot.parent == self.files.backup_folder and snapshot not in previous
                for snapshot in self.snapshots
            ):
                try:
                    self.files.keep_latest_backups()
                except OSError as error:
                    self.dialogs.showwarning("Backup history could not be trimmed", str(error), parent=self.root)
                self.refresh_backups()
            if copy_skills:
                copied, existing, failures = self.files.copy_skills(agents)
                label = "skill" if copied == 1 else "skills"
                summary = f" Copied {copied} {label}. Skipped {existing} already installed."
                self.show_results("Replaced", results, summary, failures)
            else:
                self.show_results("Replaced", results)

    def restore(self):
        agents = self.selected_agents()
        index = self.backup_choice.current()
        if not agents or index < 0:
            return
        snapshot = self.snapshots[index]
        message = "Overwrite the current global files using this backup?\n\n" + "\n".join(agents)
        if self.dialogs.askyesno("Restore agent files", message, default="no", parent=self.root):
            try:
                self.show_results("Restored", self.files.restore(agents, snapshot))
            except (OSError, ValueError) as error:
                self.dialogs.showerror("Backup unavailable", str(error), parent=self.root)
                self.refresh_backups()

    def show_results(self, action, results, extra_summary="", skill_failures=None):
        failures = [f"{agent}\n{error}" for agent, error in results.items() if error is not None]
        succeeded = len(results) - len(failures)
        if skill_failures:
            failures.extend(f"{skill}\n{error}" for skill, error in skill_failures.items())
            extra_summary += f" {len(skill_failures)} skill copy errors."
        summary = f"{action} {succeeded} of {len(results)} selected files." + extra_summary
        self.status.set(summary)
        if failures:
            self.dialogs.showwarning(summary, "\n\n".join(failures), parent=self.root)

def main():
    import tkinter as tk

    root = tk.Tk()
    InstructionWindow(root, InstructionFiles(Path(__file__).resolve().parent, Path.home()))
    root.mainloop()


if __name__ == "__main__":
    main()
