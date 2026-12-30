"""Local regression tests for JavaScript and TypeScript sweeps."""

from test_copyedit import apply, commit, finding, repo, sh


def test_partition_includes_jsx_and_module_variants_with_comments(repo):
    files = {
        "App.jsx": "const app = <main>{/* Render the menu */}<Menu /></main>;\n",
        "View.tsx": "const view = <div>{/* Placeholder */}</div>;\n",
        "eslint.config.cjs": "// Legacy config\nmodule.exports = {};\n",
        "vite.config.mts": "/** Build options */\nexport default {};\n",
        "lib.cts": "export const n = 1; // One\n",
    }
    commit(repo, {**files, "Plain.tsx": "export const view = <div />;\n"})
    output = sh(repo, "partition", ".").stdout
    assert [line.strip() for line in output.splitlines() if line.startswith("  ")] == sorted(files)


def test_delete_standalone_jsx_comment_preserves_children_and_spacing(repo):
    comment = "  {/* Render the menu */}"
    before = f"const view = <main>\n{comment}\n  Hello{{' '}}<Menu />\n</main>;\n"
    commit(repo, {"View.tsx": before})
    apply(repo, finding(1, "View.tsx", comment))
    assert (repo / "View.tsx").read_text() == "const view = <main>\n  Hello{' '}<Menu />\n</main>;\n"
