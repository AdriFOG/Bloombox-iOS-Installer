#!/usr/bin/env python3
"""Agrega la fuente oficial a siboot 2.1.0; no modifica el programa."""
import argparse
import hashlib
import importlib
import json
import os
from pathlib import Path
import runpy
import sys
from tempfile import mkstemp
from urllib.parse import urlsplit, urlunsplit
from zipfile import ZipFile

ZIP_SHA256 = "6f696923727d3318984f2ee0fa9cc7e740f0f5f236e7f9ae34a75fd1739b7abe"
BOOTSTRAP_SHA256 = "5a9a4d0d73ec42f75bc6c70bf4f53c1ec0bc002b4b338ecd74ae6074e39405a3"
SOURCE = {
    "name": "BloomInstall",
    "url": "https://raw.githubusercontent.com/AdriFOG/Bloombox-iOS-Installer/"
           "1b574549cbd354fa9cbdd94802b46c6d0adf4ee5/prototypes/bloominstall/source.json",
}


def read_regular(path, limit, missing_ok=False):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f"Archivo inesperado: {path.name}.")
    try:
        with path.open("rb") as stream:
            data = stream.read(limit + 1)
    except FileNotFoundError:
        if missing_ok:
            return None
        raise
    if len(data) > limit:
        raise ValueError(f"Archivo demasiado grande: {path.name}.")
    return data


def check_siboot(documents):
    base = documents / ".siboot"
    app = base / "app"
    launcher = documents / "bin" / "siboot"
    if any(p.is_symlink() for p in (base, app, launcher.parent)):
        raise ValueError("Ruta de siboot inesperada.")
    expected = "siboot-" + ZIP_SHA256[:16] + ".zip"
    pointer = read_regular(app / "current", 128, missing_ok=True)
    if pointer is None or pointer.strip() != expected.encode("ascii"):
        raise ValueError("No encontré la edición 2.1.0 de siboot probada por este script.")
    archive = app / expected
    blob = read_regular(archive, 2_000_000)
    if hashlib.sha256(blob).hexdigest() != ZIP_SHA256:
        raise ValueError("El paquete local de siboot no coincide con la edición probada.")
    from io import BytesIO
    with ZipFile(BytesIO(blob)) as package:
        if read_regular(launcher, 64_000) != package.read("siboot/command.py"):
            raise ValueError("El comando siboot local no coincide con el paquete original.")
    return base, launcher


def write_temp(parent, prefix, data):
    fd, name = mkstemp(dir=parent, prefix=prefix)
    path = Path(name)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
    except BaseException:
        path.unlink()
        raise
    return path


def add_source(base, dry_run=False):
    target = base / "sources.json"
    previous = read_regular(target, 1_000_000, missing_ok=True)
    sources = [] if previous is None else json.loads(previous)
    if not isinstance(sources, list) or any(
        not isinstance(row, dict) or not isinstance(row.get("url"), str)
        or not isinstance(row.get("name"), str) for row in sources
    ):
        raise ValueError("El formato de las fuentes no coincide; no se hizo ningún cambio.")
    if any(row["url"] == SOURCE["url"] for row in sources):
        return False, None
    if dry_run:
        return True, None

    updated = json.dumps([*sources, SOURCE], ensure_ascii=False, indent=2) + "\n"
    temporary = write_temp(base, ".bloominstall-sources-", updated.encode("utf-8"))
    backup = None
    try:
        if read_regular(target, 1_000_000, missing_ok=True) != previous:
            raise ValueError("Las fuentes cambiaron durante la prueba. Cierra siboot y vuelve a intentarlo.")
        if previous is not None:
            backup = write_temp(base, "sources.json.bloominstall-backup-", previous)
        os.replace(temporary, target)
    finally:
        if temporary.exists():
            temporary.unlink()
    return True, backup


def detail_url(url):
    """Change navigation only, preserving siboot's original address and session."""
    parts = urlsplit(url)
    if (parts.scheme == "http" and parts.hostname == "127.0.0.1"
            and parts.username is None and parts.password is None
            and parts.path.endswith("/") and not parts.query and not parts.fragment):
        return urlunsplit(parts._replace(fragment="tools/sources/com.kdt.livecontainer"))
    return url


def open_detail(base):
    # check_siboot already validated the hash. Do not modify or repackage it.
    archive = base / "app" / ("siboot-" + ZIP_SHA256[:16] + ".zip")
    previous_path = sys.path[:]
    previous_modules = {name: sys.modules.pop(name) for name in list(sys.modules)
                        if name == "siboot" or name.startswith("siboot.")}
    sys.path.insert(0, str(archive))
    module = None
    original = None
    try:
        module = importlib.import_module("siboot.main")
        original = module.show_page
        used = False

        def show_first_page(url):
            nonlocal used
            target = detail_url(url) if not used else url
            if target != url:
                used = True
            return original(target)

        module.show_page = show_first_page
        result = module.main([])
        if result == getattr(module, "UPDATED", -999):
            print("siboot se actualizó. Ábrelo normalmente con siboot.")
            return 0
        return result
    finally:
        if module is not None and original is not None:
            module.show_page = original
        sys.path[:] = previous_path
        for name in list(sys.modules):
            if name == "siboot" or name.startswith("siboot."):
                del sys.modules[name]
        sys.modules.update(previous_modules)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--simular", action="store_true", help="revisa sin escribir ni abrir siboot")
    mode.add_argument("--abrir", action="store_true", help="agrega la fuente y abre el siboot original")
    mode.add_argument("--ficha", action="store_true", help="abre la ficha de BloomBox sin instalar")
    mode.add_argument("--verificar-bootstrap", type=Path, metavar="ARCHIVO",
                      help="comprueba el instalador oficial de siboot sin ejecutarlo")
    options = parser.parse_args()
    if options.verificar_bootstrap is not None:
        try:
            data = read_regular(options.verificar_bootstrap, 65_536)
            if hashlib.sha256(data).hexdigest() != BOOTSTRAP_SHA256:
                raise ValueError("El instalador no coincide con la copia oficial esperada.")
        except (OSError, ValueError) as error:
            parser.exit(1, f"No se ejecutó el instalador: {error}\n")
        return 0
    if (options.abrir or options.ficha) and os.environ.get("TERM_PROGRAM") != "a-Shell":
        parser.exit(1, "Este modo solo abre siboot dentro de a-Shell mini.\n")
    if os.environ.get("SIBOOT_HOME"):
        parser.exit(1, "La prueba no admite una ubicación personalizada de siboot.\n")
    try:
        base, launcher = check_siboot(Path.home() / "Documents")
        changed, backup = add_source(base, dry_run=options.simular)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"No se agregó la fuente: {error}\n")

    if not changed:
        print("La fuente de BloomBox ya existe. No se duplicó.", flush=True)
    elif options.simular:
        print("Se puede agregar la fuente de BloomBox. No se hicieron cambios.", flush=True)
    else:
        print("Agregué la fuente de BloomBox.", flush=True)
        if backup is not None:
            print("Respaldo:", backup.name, flush=True)
    if options.ficha:
        print("Abriendo la ficha de BloomBox en siboot. No se instalará nada.", flush=True)
        try:
            return open_detail(base)
        except (ImportError, OSError) as error:
            parser.exit(1, f"No abrió la ficha. Usa siboot para volver al menú normal: {error}\n")
    if options.abrir:
        sys.argv = [str(launcher)]
        runpy.run_path(str(launcher), run_name="__main__")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
