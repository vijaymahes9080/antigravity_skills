#!/usr/bin/env python3
"""Zero-dependency Java project inspector for java-programming-pro-max.

Inspects a target directory to report:
- Local JDK version (from `java -version`)
- Build files (Maven / Gradle / wrappers)
- Detected Java / Spring Boot / JUnit / Jakarta baselines
- JPMS module-info.java and GraalVM config presence
- Common modernization or runtime risk signals (finalize, SecurityManager,
  raw javax.* vs jakarta.*, hardcoded -Xmx in Dockerfiles, ddl-auto=update)
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

SKIP_DIRS = {".git", "target", "build", ".gradle", "node_modules", ".idea", "out"}


def detect_local_jdk() -> str | None:
    try:
        proc = subprocess.run(
            ["java", "-version"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        output = (proc.stderr or proc.stdout).strip().splitlines()
        return output[0] if output else None
    except (OSError, subprocess.SubprocessError):
        return None


def iter_files(root: Path, suffixes: tuple[str, ...] | None = None):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        if suffixes is None or path.suffix in suffixes or path.name.startswith("Dockerfile"):
            yield path


def read_text_safe(path: Path, max_bytes: int = 262_144) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")[:max_bytes]
    except OSError:
        return ""


def inspect_build(root: Path) -> dict[str, Any]:
    build_info: dict[str, Any] = {
        "maven": (root / "pom.xml").exists(),
        "mvnw": (root / "mvnw").exists() or (root / "mvnw.cmd").exists(),
        "gradle": (root / "build.gradle").exists() or (root / "build.gradle.kts").exists(),
        "gradlew": (root / "gradlew").exists() or (root / "gradlew.bat").exists(),
        "java_target_hints": [],
        "spring_boot_versions": [],
        "junit_versions": [],
        "jakarta_detected": False,
        "javax_persistence_or_servlet": False,
        "graalvm_native_plugin": False,
        "jpms_modules": [],
    }

    for candidate in ("pom.xml", "build.gradle", "build.gradle.kts", "gradle/libs.versions.toml"):
        p = root / candidate
        if not p.exists():
            continue
        text = read_text_safe(p)
        for pat in (
            r"<java\.version>\s*([^<\s]+)\s*</java\.version>",
            r"<maven\.compiler\.release>\s*([^<\s]+)\s*</maven\.compiler\.release>",
            r"JavaLanguageVersion\.of\(\s*(\d+)\s*\)",
            r"sourceCompatibility\s*=\s*['\"]?([^'\"\s]+)",
        ):
            build_info["java_target_hints"].extend(re.findall(pat, text))
        for pat in (
            r"spring-boot-starter-parent.*?<version>\s*([^<\s]+)\s*</version>",
            r"org\.springframework\.boot['\"]\s*version\s*['\"]([^'\"]+)['\"]",
            r"id\(['\"]org\.springframework\.boot['\"]\)\s*version\s*['\"]([^'\"]+)['\"]",
        ):
            build_info["spring_boot_versions"].extend(re.findall(pat, text, flags=re.DOTALL))
        for pat in (
            r"<artifactId>junit-jupiter[^<]*</artifactId>\s*<version>\s*([^<\s]+)\s*</version>",
            r"org\.junit\.jupiter:[^:]+:([0-9][^'\"\s)]+)",
        ):
            build_info["junit_versions"].extend(re.findall(pat, text, flags=re.DOTALL))
        if "native-maven-plugin" in text or "org.graalvm.buildtools.native" in text:
            build_info["graalvm_native_plugin"] = True

    build_info["java_target_hints"] = sorted(set(build_info["java_target_hints"]))
    build_info["spring_boot_versions"] = sorted(set(build_info["spring_boot_versions"]))
    build_info["junit_versions"] = sorted(set(build_info["junit_versions"]))

    java_files = list(iter_files(root, (".java",)))
    build_info["java_file_count"] = len(java_files)
    for jf in java_files:
        if jf.name == "module-info.java":
            build_info["jpms_modules"].append(str(jf.relative_to(root)))

    return build_info


def scan_risks(root: Path, build_info: dict[str, Any]) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    patterns = [
        (r"\bprotected\s+void\s+finalize\s*\(", "Deprecated finalize() (JEP 421) — use try-with-resources or Cleaner"),
        (r"\bSystem\.setSecurityManager\b", "Removed/disabled SecurityManager (JEP 486, JDK 24+)"),
        (r"\bjava\.applet\b|\bJApplet\b", "Removed Applet API (JEP 504, JDK 26+)"),
        (r"\bactivateDefaultTyping\b|\benableDefaultTyping\b", "Jackson polymorphic typing risk — avoid on untrusted JSON"),
        (r"\bRuntime\.getRuntime\(\)\.exec\(", "Runtime.exec() risk — prefer ProcessBuilder with arg list"),
        (r"\bnew\s+FixedThreadPool\b", "Review fixed thread pool if migrating IO to virtual threads"),
        (r"\bExecutors\.newVirtualThreadPerTaskExecutor\b", "Virtual threads detected — ensure Semaphore bounds scarce DB/API pools"),
    ]

    for path in iter_files(root, (".java", ".properties", ".yml", ".yaml")):
        rel = str(path.relative_to(root))
        text = read_text_safe(path)
        if path.suffix == ".java":
            if "import jakarta." in text:
                build_info["jakarta_detected"] = True
            if "import javax.persistence." in text or "import javax.servlet." in text:
                build_info["javax_persistence_or_servlet"] = True
            for pat, msg in patterns:
                if re.search(pat, text):
                    findings.append({"file": rel, "finding": msg})
        else:
            if re.search(r"ddl-auto\s*[:=]\s*update|ddl-auto\s*[:=]\s*create-drop", text):
                findings.append({"file": rel, "finding": "Hibernate ddl-auto update/create-drop — use Flyway/Liquibase + validate in prod"})
            if re.search(r"open-in-view\s*[:=]\s*true", text):
                findings.append({"file": rel, "finding": "open-in-view=true holds DB connections across view/JSON rendering"})
        if path.name.startswith("Dockerfile") and "-Xmx" in text and "MaxRAMPercentage" not in text:
            findings.append({"file": rel, "finding": "Hardcoded -Xmx in Dockerfile — prefer -XX:MaxRAMPercentage=65.0"})

    if build_info["jakarta_detected"] and build_info["javax_persistence_or_servlet"]:
        findings.append({"file": "<project>", "finding": "Mixed jakarta.* and javax.persistence/servlet imports detected"})
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect a Java project for JDK, build tools, and risks.")
    parser.add_argument("path", nargs="?", default=".", help="Path to Java project directory")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    if not root.exists():
        print(f"Error: path does not exist: {root}", file=sys.stderr)
        return 2

    build_info = inspect_build(root)
    findings = scan_risks(root, build_info)
    report = {
        "root": str(root),
        "local_jdk": detect_local_jdk(),
        "build": build_info,
        "findings": findings,
    }

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print(f"Project: {report['root']}")
    print(f"Local JDK: {report['local_jdk'] or 'not detected'}")
    print(
        f"Build: maven={build_info['maven']} (mvnw={build_info['mvnw']}), "
        f"gradle={build_info['gradle']} (gradlew={build_info['gradlew']})"
    )
    print(f"Java files: {build_info['java_file_count']}")
    if build_info["java_target_hints"]:
        print(f"Java target hints: {', '.join(build_info['java_target_hints'])}")
    if build_info["spring_boot_versions"]:
        print(f"Spring Boot hints: {', '.join(build_info['spring_boot_versions'])}")
    if build_info["junit_versions"]:
        print(f"JUnit hints: {', '.join(build_info['junit_versions'])}")
    if build_info["jpms_modules"]:
        print(f"JPMS modules: {', '.join(build_info['jpms_modules'])}")
    if build_info["graalvm_native_plugin"]:
        print("GraalVM Native plugin: detected")
    if findings:
        print(f"\nFindings ({len(findings)}):")
        for item in findings:
            print(f"  - [{item['file']}] {item['finding']}")
    else:
        print("\nFindings: none detected by static scan")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
